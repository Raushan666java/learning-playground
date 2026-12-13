"""Chat routes — test your AI agent via text in the platform.

Uses the unified :mod:`app.services.ai.llm` provider, which routes to the
self-hosted Ollama stack when available (falling back to OpenAI / mock).
"""

import json
from fastapi import APIRouter, HTTPException
from app.models.schemas import ChatRequest
from app.services import database
from app.services.ai.llm import chat
from app.services.ai.prompts import build_system_prompt
from app.services.ai.knowledge import build_knowledge_block
from app.services.ai.conversation import CallState, TOOL_DEFINITIONS

router = APIRouter()


@router.post("/api/chat")
async def chat_with_agent(req: ChatRequest):
    agent = await database.get_agent_config(req.agent_config_id)
    if not agent:
        raise HTTPException(404, "Agent config not found")

    knowledge = await build_knowledge_block(req.agent_config_id)
    system_prompt = await build_system_prompt(agent, knowledge, req.customer_name)

    messages = [{"role": m.role, "content": m.content} for m in req.messages]

    result = await chat(
        system_prompt=system_prompt,
        messages=messages,
        tools=TOOL_DEFINITIONS,
        temperature=0.7,
    )

    current_state = CallState.INTRODUCTION.value
    lead_score = 50
    tools_called = []

    for tc in result.get("tool_calls", []):
        fn = tc["function"]
        args = tc["arguments"]
        tools_called.append(fn)

        if fn == "transition_state":
            current_state = args.get("new_state", current_state)
        elif fn == "update_lead_score":
            lead_score = args.get("score", lead_score)

    return {
        "reply": result["content"],
        "current_state": current_state,
        "lead_score": lead_score,
        "tools_called": tools_called,
    }
