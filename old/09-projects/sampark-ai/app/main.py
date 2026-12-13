"""Sampark AI - the AI receptionist that never misses an enquiry.

    uvicorn app.main:app --reload

Endpoints:
    GET  /health
    POST /chat                  {business_id, message, phone?}
    GET  /leads/{business_id}   the owner's follow-up list
    GET  /stats/{business_id}
"""

from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .engine import LLMReplier
from .knowledge import BusinessProfile, load_business
from .leads import LeadStore

app = FastAPI(title="Sampark AI", version="0.1.0")
# CORS for the demo page (static/demo.html) — tighten per-client in production
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

BUSINESSES_DIR = Path(os.environ.get("SAMPARK_BUSINESSES_DIR", "businesses"))
DB_PATH = Path(os.environ.get("SAMPARK_DB", "sampark.db"))

replier = LLMReplier()
leads = LeadStore(DB_PATH)

_profiles: dict[str, BusinessProfile] = {}


def get_profile(business_id: str) -> BusinessProfile:
    if business_id not in _profiles:
        path = BUSINESSES_DIR / f"{business_id}.json"
        if not path.exists():
            raise HTTPException(status_code=404, detail=f"unknown business: {business_id}")
        _profiles[business_id] = load_business(path)
    return _profiles[business_id]


class ChatRequest(BaseModel):
    business_id: str
    message: str = Field(min_length=1, max_length=2000)
    phone: str | None = None


class ChatResponse(BaseModel):
    reply: str
    intent: str
    lead_captured: bool


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    profile = get_profile(request.business_id)
    reply = replier.reply(request.message, profile)

    lead_captured = False
    if reply.lead_required and request.phone:
        leads.add(request.business_id, request.phone, request.message, reply.intent)
        lead_captured = True

    return ChatResponse(reply=reply.text, intent=reply.intent, lead_captured=lead_captured)


@app.get("/leads/{business_id}")
def get_leads(business_id: str) -> list[dict[str, object]]:
    get_profile(business_id)
    return [lead.__dict__ for lead in leads.list_for(business_id)]


@app.get("/stats/{business_id}")
def stats(business_id: str) -> dict[str, int]:
    get_profile(business_id)
    return {"leads": leads.count(business_id)}
