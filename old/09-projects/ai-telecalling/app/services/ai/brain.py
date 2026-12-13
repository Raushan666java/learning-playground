"""OpenAI brain — LLM integration with cost tracking."""

import json
import logging
from openai import AsyncOpenAI
from app.config import settings
from app.services import database

logger = logging.getLogger(__name__)

_has_real_key = settings.OPENAI_API_KEY and not settings.OPENAI_API_KEY.startswith("sk-xxx")
client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY) if _has_real_key else None


_MOCK_REPLIES = [
    {"keywords": ["hello", "hi", "hey"], "reply": "Hello! Thank you for reaching out. I'm calling from AI Academy. Do you have a moment to chat about upskilling your team with AI?", "tool": {"function": "transition_state", "arguments": {"new_state": "INTRODUCTION"}}},
    {"keywords": ["course", "what", "tell", "about"], "reply": "Great question! Our AI Engineering course covers RAG, Agents, MLOps, and LangChain. It's a 3-month program with hands-on projects. Our graduates typically see a 40% salary increase. What's your current role?", "tool": {"function": "transition_state", "arguments": {"new_state": "DISCOVER_NEED"}}},
    {"keywords": ["price", "cost", "fee", "expensive", "how much"], "reply": "The course is Rs 15,000, and we offer flexible EMI options. Most of our students recover the investment within 2 months of placement. Would you like to know about our EMI plans?", "tool": {"function": "update_lead_score", "arguments": {"score": 70}}},
    {"keywords": ["placement", "job", "hiring"], "reply": "We have an 85% placement rate with our partner companies including startups and mid-size firms. Our career support includes resume building, mock interviews, and direct introductions. Would you like to book a free demo this Saturday?", "tool": {"function": "update_lead_score", "arguments": {"score": 85}}},
    {"keywords": ["demo", "book", "schedule", "interested"], "reply": "Excellent! Let me book you for our free demo session this Saturday at 11 AM. I'll need your email and phone number to confirm. Shall I go ahead?", "tool": {"function": "book_demo", "arguments": {"demo_date": "Saturday 11 AM"}}},
    {"keywords": ["no", "not interested", "busy", "later"], "reply": "No problem at all! I'll send you the course brochure via email so you can review it at your convenience. When would be a good time to follow up?", "tool": {"function": "update_lead_score", "arguments": {"score": 30}}},
    {"keywords": ["who", "your name", "speaking"], "reply": "I'm the AI assistant from AI Academy. I help people like you explore how our AI Engineering course can boost your career. What brings you here today?", "tool": {"function": "transition_state", "arguments": {"new_state": "IDENTIFY_CUSTOMER"}}},
]

def _mock_chat(messages: list[dict]) -> dict:
    last_msg = messages[-1]["content"].lower() if messages else ""
    for entry in _MOCK_REPLIES:
        if any(kw in last_msg for kw in entry["keywords"]):
            return {"content": entry["reply"], "tool_calls": [entry["tool"]], "usage": None}
    return {
        "content": "Thanks for sharing! Based on what you've told me, our AI Engineering course could be a great fit. It covers everything from fundamentals to advanced AI systems. Would you like to schedule a free demo?",
        "tool_calls": [{"function": "transition_state", "arguments": {"new_state": "QUALIFY"}}],
        "usage": None,
    }


def _estimate_cost(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    if model == "gpt-4o-mini":
        return (prompt_tokens * 0.000125 + completion_tokens * 0.0005) / 1000
    return (prompt_tokens * 0.0025 + completion_tokens * 0.01) / 1000


def _get_model(use_cheap: bool = False) -> str:
    if use_cheap and settings.USE_CHEAP_MODEL_FOR_SIMPLE_AGENTS:
        return "gpt-4o-mini"
    return settings.OPENAI_MODEL


async def chat(system_prompt: str, messages: list[dict], model: str = None,
               temperature: float = 0.7, max_tokens: int = 800,
               tools: list = None, call_id: str = None) -> dict:
    if not client:
        logger.warning("OpenAI API key not configured — using mock responses")
        return _mock_chat(messages)

    if not model:
        model = settings.OPENAI_MODEL

    kwargs = {
        "model": model,
        "messages": [{"role": "system", "content": system_prompt}] + messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if tools:
        kwargs["tools"] = tools

    response = await client.chat.completions.create(**kwargs)

    choice = response.choices[0]
    usage = response.usage

    if usage:
        cost = _estimate_cost(model, usage.prompt_tokens, usage.completion_tokens)
        await database.insert_openai_usage(
            model, usage.prompt_tokens, usage.completion_tokens, cost, call_id
        )
        logger.info(f"OpenAI: {model}, {usage.prompt_tokens}+{usage.completion_tokens} tokens, ${cost:.4f}")

    result = {
        "content": choice.message.content or "",
        "tool_calls": [],
        "usage": usage,
    }

    if choice.message.tool_calls:
        for tc in choice.message.tool_calls:
            result["tool_calls"].append({
                "id": tc.id,
                "function": tc.function.name,
                "arguments": json.loads(tc.function.arguments) if tc.function.arguments else {},
            })

    return result


def parse_json_response(text: str) -> dict:
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1])
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {}
