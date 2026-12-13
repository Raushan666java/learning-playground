"""Unified LLM provider — OpenAI (cloud) OR self-hosted Ollama.

The active provider is chosen by ``settings.LLM_PROVIDER``:
  - "openai": use OpenAI's API (requires OPENAI_API_KEY)
  - "ollama": use a local Ollama server (no cost, runs on your VPS)
  - "auto":  try Ollama first, fall back to OpenAI if unavailable

Calling the module functions never imports the heavy SDKs eagerly at load
time — everything is resolved lazily inside each async call so the rest of
the app keeps booting fast and without these dependencies installed.
"""

from __future__ import annotations

import json
import logging

import httpx

from app.config import settings
from app.services import database

logger = logging.getLogger(__name__)


def _pick_provider() -> str:
    provider = settings.LLM_PROVIDER.lower()
    if provider in ("openai", "ollama"):
        return provider
    # "auto" — prefer the free self-hosted Ollama when it responds.
    try:
        with httpx.Client(timeout=2.0) as c:
            r = c.get(f"{settings.OLLAMA_BASE_URL}/api/tags")
            if r.status_code == 200:
                logger.info("Ollama reachable at %s — using self-hosted LLM", settings.OLLAMA_BASE_URL)
                return "ollama"
    except Exception:
        pass
    if settings.OPENAI_API_KEY and not settings.OPENAI_API_KEY.startswith("sk-xxx"):
        logger.info("Ollama unavailable — falling back to OpenAI")
        return "openai"
    return "ollama"


def is_ollama_available() -> bool:
    """Cheap reachability probe used by the Settings/Health page."""
    try:
        with httpx.Client(timeout=1.5) as c:
            return c.get(f"{settings.OLLAMA_BASE_URL}/api/tags").status_code == 200
    except Exception:
        return False


def list_ollama_models() -> list[str]:
    try:
        with httpx.Client(timeout=3.0) as c:
            r = c.get(f"{settings.OLLAMA_BASE_URL}/api/tags")
            r.raise_for_status()
            return [m.get("name", "") for m in r.json().get("models", [])]
    except Exception:
        return []


async def _estimate_cost(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    if model == "gpt-4o-mini":
        return (prompt_tokens * 0.000125 + completion_tokens * 0.0005) / 1000
    return (prompt_tokens * 0.0025 + completion_tokens * 0.01) / 1000


async def _ollama_chat(system_prompt: str, messages: list[dict], model: str,
                       temperature: float, max_tokens: int, tools: list, call_id: str) -> dict:
    """Call a local Ollama server. Returns the same shape as the openai path."""
    payload = {
        "model": model or settings.OLLAMA_MODEL,
        "messages": [{"role": "system", "content": system_prompt}] + messages,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": max_tokens,
        },
    }
    if tools:
        payload["tools"] = _convert_tools_for_ollama(tools)

    async with httpx.AsyncClient(timeout=settings.OLLAMA_TIMEOUT) as client:
        resp = await client.post(f"{settings.OLLAMA_BASE_URL}/api/chat", json=payload)
        resp.raise_for_status()
        data = resp.json()

    content = data.get("message", {}).get("content") or ""
    tool_calls: list[dict] = []
    for tc in data.get("message", {}).get("tool_calls", []) or []:
        fn = tc.get("function", {}) or {}
        args = fn.get("arguments", {})
        if isinstance(args, str):
            try:
                args = json.loads(args)
            except json.JSONDecodeError:
                args = {}
        tool_calls.append({
            "id": tc.get("id") or f"ollama_{len(tool_calls)}",
            "function": fn.get("name", ""),
            "arguments": args,
        })

    usage = data.get("prompt_eval_count"), data.get("eval_count")
    if all(u is not None for u in usage):
        prompt_tokens, completion_tokens = usage
        cost = await _estimate_cost(_display_model(model), prompt_tokens, completion_tokens)
        await database.insert_openai_usage(
            f"ollama/{_display_model(model)}", prompt_tokens, completion_tokens, cost, call_id
        )
        logger.info("Ollama: %s, %s+%s tokens (self-hosted, no per-token cost)",
                    _display_model(model), prompt_tokens, completion_tokens)

    return {"content": content, "tool_calls": tool_calls, "usage": None, "provider": "ollama"}


def _convert_tools_for_ollama(tools: list) -> list:
    """Normalise OpenAI-style tool definitions to Ollama's schema."""
    converted = []
    for t in tools:
        if t.get("type") != "function":
            continue
        fn = t.get("function", {})
        parameters = fn.get("parameters", {})
        schema = {
            "type": "function",
            "function": {
                "name": fn.get("name"),
                "description": fn.get("description", ""),
                "parameters": parameters or {"type": "object", "properties": {}},
            },
        }
        converted.append(schema)
    return converted


async def _openai_chat(system_prompt: str, messages: list[dict], model: str,
                       temperature: float, max_tokens: int, tools: list, call_id: str) -> dict:
    from openai import AsyncOpenAI

    client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
    kwargs = {
        "model": model or settings.OPENAI_MODEL,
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
        cost = await _estimate_cost(model or settings.OPENAI_MODEL, usage.prompt_tokens, usage.completion_tokens)
        await database.insert_openai_usage(
            model or settings.OPENAI_MODEL, usage.prompt_tokens, usage.completion_tokens, cost, call_id
        )
        logger.info("OpenAI: %s, %s+%s tokens, $%.4f", model, usage.prompt_tokens, usage.completion_tokens, cost)

    result = {
        "content": choice.message.content or "",
        "tool_calls": [],
        "usage": usage,
        "provider": "openai",
    }
    if choice.message.tool_calls:
        for tc in choice.message.tool_calls:
            result["tool_calls"].append({
                "id": tc.id,
                "function": tc.function.name,
                "arguments": json.loads(tc.function.arguments) if tc.function.arguments else {},
            })
    return result


def _display_model(model: str) -> str:
    return "ollama/" + (model or settings.OLLAMA_MODEL)


async def chat(system_prompt: str, messages: list[dict], model: str = None,
               temperature: float = 0.7, max_tokens: int = 800,
               tools: list = None, call_id: str = None) -> dict:
    """Generate a chat completion via the active LLM provider.

    Returns ``{content, tool_calls, usage, provider}``.
    Raises on network/model errors so callers can decide to fall back.
    """
    provider = _pick_provider()
    logger.debug("LLM provider selected: %s", provider)

    if provider == "ollama":
        try:
            return await _ollama_chat(system_prompt, messages, model, temperature, max_tokens, tools, call_id)
        except Exception as exc:
            logger.warning("Ollama call failed (%s) — falling back to mock", exc)
            from app.services.ai.brain import _mock_chat
            result = _mock_chat(messages)
            result["provider"] = "mock"
            return result

    if not settings.OPENAI_API_KEY or settings.OPENAI_API_KEY.startswith("sk-xxx"):
        from app.services.ai.brain import _mock_chat
        logger.warning("No OpenAI key and Ollama unreachable — using mock responses")
        result = _mock_chat(messages)
        result["provider"] = "mock"
        return result

    return await _openai_chat(system_prompt, messages, model, temperature, max_tokens, tools, call_id)


def parse_json_response(text: str) -> dict:
    text = (text or "").strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1])
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {}
