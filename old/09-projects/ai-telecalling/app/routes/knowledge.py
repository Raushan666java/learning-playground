"""Knowledge routes — manage FAQ, objection handling, scripts per agent."""

from fastapi import APIRouter, HTTPException
from app.models.schemas import CreateKnowledgeRequest
from app.services import database

router = APIRouter()


@router.get("/api/knowledge")
async def list_knowledge(agent_config_id: int, category: str = None):
    entries = await database.get_knowledge(agent_config_id, category)
    return {"entries": entries, "count": len(entries)}


@router.post("/api/knowledge")
async def create_knowledge(req: CreateKnowledgeRequest):
    eid = await database.insert_knowledge(
        req.agent_config_id, req.category, req.question, req.answer, req.priority,
    )
    return {"id": eid, "status": "created"}


@router.delete("/api/knowledge/{entry_id}")
async def delete_knowledge(entry_id: int):
    await database.delete_knowledge(entry_id)
    return {"status": "deleted"}
