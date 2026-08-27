"""Call routes — make calls, receive webhooks, structured results."""

import json
import logging
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from app.models.schemas import MakeCallRequest, CallResponse
from app.services import database
from app.services.telephony.bland import bland_provider
from app.services.ai.brain import chat, parse_json_response
from app.services.ai.prompts import build_system_prompt
from app.services.ai.knowledge import build_knowledge_block
from app.services.ai.conversation import CallState, TOOL_DEFINITIONS
from app.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/api/calls", response_model=CallResponse)
async def make_call(req: MakeCallRequest):
    today_cost = await database.get_today_cost()
    if today_cost >= settings.DAILY_BUDGET_LIMIT:
        raise HTTPException(429, f"Daily budget limit reached (${today_cost:.2f})")

    agent = await database.get_agent_config(req.agent_config_id)
    if not agent:
        raise HTTPException(404, "Agent config not found")

    knowledge = await build_knowledge_block(req.agent_config_id)
    task_prompt = await build_system_prompt(agent, knowledge, req.lead_name)

    lead = await database.get_lead(req.phone_number)
    if not lead:
        lead_id = await database.insert_lead(
            name=req.lead_name, phone_number=req.phone_number,
            source="api", language=req.language,
        )
    else:
        lead_id = lead["id"]
        await database.update_lead(req.phone_number, call_count=lead.get("call_count", 0) + 1)

    try:
        result = await bland_provider.make_call(
            phone_number=req.phone_number,
            task=task_prompt,
            voice=agent.get("bland_voice", "maya"),
            language=req.language,
            metadata={"agent_config_id": req.agent_config_id, "lead_id": lead_id,
                       "campaign_id": req.campaign_id},
            transfer_to=settings.COMPANY_PHONE,
        )
    except Exception as e:
        raise HTTPException(502, f"Bland.ai error: {str(e)}")

    call_id = result.get("call_id", "unknown")

    await database.insert_call(
        call_id=call_id, lead_id=lead_id,
        agent_config_id=req.agent_config_id,
        campaign_id=req.campaign_id,
        direction="outbound",
    )

    logger.info(f"Call: {call_id} → {req.phone_number} (agent: {agent['name']})")
    return CallResponse(call_id=call_id, status="queued",
                        message=f"Call to {req.phone_number} initiated.")


@router.post("/webhooks/bland")
async def handle_bland_webhook(request: Request):
    payload = await request.json()

    call_id = payload.get("call_id", "unknown")
    status = payload.get("status", "unknown")
    transcript = payload.get("concatenated_transcript", "")
    summary = payload.get("summary", "")
    duration = payload.get("duration", 0)
    price = payload.get("price", 0)
    recording_url = payload.get("recording_url", "")
    to_number = payload.get("to", "")

    logger.info(f"Webhook: {call_id} status={status} duration={duration}s price=${price}")

    update = {"status": status}
    if duration:
        update["duration_seconds"] = int(duration)
    if price:
        update["bland_cost"] = float(price)
    if recording_url:
        update["recording_url"] = recording_url
        rec_path = await bland_provider.download_recording(recording_url, call_id)
        if rec_path:
            update["recording_local_path"] = rec_path
    await database.update_call(call_id, **update)

    if status == "completed" and transcript:
        dur = int(duration) if duration else 0
        if dur < settings.MIN_VOICEMAIL_DURATION:
            await database.update_call(call_id, status="voicemail")
            return {"status": "received", "call_id": call_id, "skipped": "voicemail"}

        call = await database.get_call(call_id)
        if call and call.get("agent_config_id"):
            agent = await database.get_agent_config(call["agent_config_id"])
            if agent:
                knowledge = await build_knowledge_block(call["agent_config_id"])
                system = await build_system_prompt(agent, knowledge)

                analysis_result = await chat(
                    system_prompt=system + "\n\nThe call has ended. Analyze the transcript and produce a structured result.",
                    messages=[
                        {"role": "user", "content": f"Call transcript:\n{transcript}\n\nSummary:\n{summary}\n\nProduce a JSON call analysis with: lead_status, interest_level, sentiment, pain_points, current_solution, budget, decision_maker, demo_requested, callback_required, lead_score, summary, key_points."},
                    ],
                    temperature=0.3,
                    max_tokens=600,
                )

                result = parse_json_response(analysis_result["content"])
                if result:
                    await database.insert_call_result(
                        call_id=call_id,
                        lead_status=result.get("lead_status", "contacted"),
                        interest_level=result.get("interest_level", "low"),
                        sentiment=result.get("sentiment", "neutral"),
                        pain_points=result.get("pain_points", []),
                        current_solution=result.get("current_solution"),
                        budget=result.get("budget"),
                        decision_maker=result.get("decision_maker", False),
                        demo_requested=result.get("demo_requested", False),
                        callback_required=result.get("callback_required", False),
                        lead_score=result.get("lead_score", 50),
                        summary=result.get("summary", summary),
                        key_points=result.get("key_points", []),
                    )

                    if to_number:
                        lead_status_map = {
                            "demo_booked": "demo_booked",
                            "interested": "interested",
                            "not_interested": "not_interested",
                            "callback_requested": "contacted",
                            "dnd": "not_interested",
                        }
                        new_status = lead_status_map.get(result.get("lead_status", ""), "contacted")
                        await database.update_lead(to_number, status=new_status,
                                                   lead_score=result.get("lead_score", 50),
                                                   last_call_id=call_id)

                        if result.get("demo_requested"):
                            await database.update_lead(to_number, status="demo_booked")

                await database.insert_transcript(call_id, transcript)

    return {"status": "received", "call_id": call_id}


@router.get("/api/calls")
async def list_calls(limit: int = 50, offset: int = 0):
    calls = await database.get_calls(limit=limit, offset=offset)
    return {"calls": calls, "count": len(calls)}


@router.get("/api/calls/{call_id}")
async def get_call(call_id: str):
    call = await database.get_call(call_id)
    if not call:
        raise HTTPException(404, "Call not found")
    result = await database.get_call_result(call_id)
    return {"call": call, "result": result}


@router.get("/api/recordings/{call_id}")
async def serve_recording(call_id: str):
    call = await database.get_call(call_id)
    if not call:
        raise HTTPException(404, "Call not found")
    local = call.get("recording_local_path")
    if local and Path(local).exists():
        return FileResponse(local, media_type="audio/mpeg", filename=f"{call_id}.mp3")
    if call.get("recording_url"):
        path = await bland_provider.download_recording(call["recording_url"], call_id)
        if path:
            return FileResponse(path, media_type="audio/mpeg", filename=f"{call_id}.mp3")
    raise HTTPException(404, "Recording not available")


@router.get("/api/health")
async def health():
    bland_ok = await bland_provider.verify_connection() if settings.BLAND_API_KEY else False
    return {"status": "ok", "database": "mysql", "bland": bland_ok, "openai": bool(settings.OPENAI_API_KEY)}
