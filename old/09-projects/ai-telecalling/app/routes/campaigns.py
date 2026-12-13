"""Campaign routes — manage outbound batch calling campaigns."""

import asyncio
import logging
from datetime import datetime
from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.models.schemas import CreateCampaignRequest
from app.services import database
from app.services.telephony.bland import bland_provider
from app.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()
_active: dict[int, bool] = {}


@router.post("/api/campaigns")
async def create_campaign(req: CreateCampaignRequest):
    if not req.phone_list:
        raise HTTPException(400, "phone_list cannot be empty")
    agent = await database.get_agent_config(req.agent_config_id)
    if not agent:
        raise HTTPException(404, "Agent config not found")

    cid = await database.insert_campaign(
        name=req.name, agent_config_id=req.agent_config_id,
        phone_list=req.phone_list, description=req.description,
        schedule_start=req.schedule_start, schedule_end=req.schedule_end,
        calling_days=req.calling_days, calling_hours_start=req.calling_hours_start,
        calling_hours_end=req.calling_hours_end, max_calls_per_day=req.max_calls_per_day,
        max_attempts_per_lead=req.max_attempts_per_lead, retry_delay_hours=req.retry_delay_hours,
        delay_between_calls=req.delay_between_calls, language=req.language,
    )
    return {"id": cid, "status": "draft", "total": len(req.phone_list)}


@router.get("/api/campaigns")
async def list_campaigns():
    return {"campaigns": await database.get_campaigns()}


@router.get("/api/campaigns/{cid}")
async def get_campaign(cid: int):
    c = await database.get_campaign(cid)
    if not c:
        raise HTTPException(404, "Campaign not found")
    return c


@router.post("/api/campaigns/{cid}/start")
async def start_campaign(cid: int, bg: BackgroundTasks):
    c = await database.get_campaign(cid)
    if not c:
        raise HTTPException(404, "Campaign not found")
    if c["status"] == "running":
        raise HTTPException(400, "Already running")
    _active[cid] = True
    await database.update_campaign(cid, status="running")
    bg.add_task(_run_campaign, cid)
    return {"status": "started"}


@router.post("/api/campaigns/{cid}/pause")
async def pause_campaign(cid: int):
    _active[cid] = False
    await database.update_campaign(cid, status="paused")
    return {"status": "paused"}


@router.post("/api/campaigns/{cid}/resume")
async def resume_campaign(cid: int, bg: BackgroundTasks):
    _active[cid] = True
    await database.update_campaign(cid, status="running")
    bg.add_task(_run_campaign, cid)
    return {"status": "resumed"}


def _is_within_calling_hours(campaign: dict) -> bool:
    now = datetime.now()
    day_abbr = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"][now.weekday()]
    calling_days = campaign.get("calling_days", ["mon", "tue", "wed", "thu", "fri", "sat"])
    if isinstance(calling_days, str):
        import json
        calling_days = json.loads(calling_days)
    if day_abbr not in calling_days:
        return False
    start = campaign.get("calling_hours_start", "10:00")
    end = campaign.get("calling_hours_end", "18:00")
    current = now.strftime("%H:%M")
    return start <= current <= end


def _should_skip_lead(lead: dict, campaign: dict) -> bool:
    if lead.get("dnd"):
        return True
    if lead.get("call_count", 0) >= campaign.get("max_attempts_per_lead", 3):
        return True
    return False


async def _run_campaign(cid: int):
    c = await database.get_campaign(cid)
    if not c:
        return

    phone_list = c["phone_list"]
    agent = await database.get_agent_config(c["agent_config_id"])
    if not agent:
        await database.update_campaign(cid, status="failed")
        return

    completed = c.get("completed_count", 0)
    failed = c.get("failed_count", 0)
    delay = c.get("delay_between_calls", 5)

    for i, entry in enumerate(phone_list):
        if not _active.get(cid, False):
            break

        today_cost = await database.get_today_cost()
        if today_cost >= settings.DAILY_BUDGET_LIMIT:
            _active[cid] = False
            await database.update_campaign(cid, status="paused")
            break

        if completed >= c.get("max_calls_per_day", 1000):
            break

        if not _is_within_calling_hours(c):
            logger.info(f"Campaign {cid}: outside calling hours, pausing")
            _active[cid] = False
            await database.update_campaign(cid, status="paused")
            break

        phone = entry.get("phone", "")
        name = entry.get("name", "the customer")
        if not phone:
            failed += 1
            await database.update_campaign(cid, failed_count=failed)
            continue

        lead = await database.get_lead(phone)
        if lead and _should_skip_lead(lead, c):
            logger.info(f"Campaign {cid}: skipping {phone} (DND or max attempts)")
            continue

        try:
            if not lead:
                lead_id = await database.insert_lead(name, phone, source=f"campaign_{cid}",
                                                      language=c.get("language", "en"))
            else:
                lead_id = lead["id"]

            task_prompt = (
                f"You are {agent['name']}, calling {name} from {settings.COMPANY_NAME}.\n"
                f"Follow the agent configuration. Be professional and concise."
            )

            result = await bland_provider.make_call(
                phone_number=phone, task=task_prompt,
                voice=agent.get("bland_voice", "maya"),
                language=c.get("language", "en"),
                metadata={"campaign_id": cid, "agent_config_id": c["agent_config_id"],
                           "lead_id": lead_id, "entry_index": i},
                transfer_to=settings.COMPANY_PHONE,
            )

            call_id = result.get("call_id", "unknown")
            await database.insert_call(call_id, lead_id, c["agent_config_id"],
                                        "outbound", campaign_id=cid)

            completed += 1
            await database.update_campaign(cid, completed_count=completed)
            logger.info(f"Campaign {cid}: called {phone} ({completed}/{len(phone_list)})")

        except Exception as e:
            logger.error(f"Campaign {cid}: failed {phone}: {e}")
            failed += 1
            await database.update_campaign(cid, failed_count=failed)

        await asyncio.sleep(delay)

    if _active.get(cid, False):
        _active[cid] = False
        await database.update_campaign(cid, status="completed")
