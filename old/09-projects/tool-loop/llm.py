"""The model interface, deliberately tiny.

An LLM API is not magic and it is not stateful. You send a list of messages, you
get back one message. Everything else -- memory, tools, retries -- is code you
write. This file is the boundary between "the model" and "your system", so tests
never touch the network.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Protocol, runtime_checkable


def estimate_tokens(text: str) -> int:
    """Cheap token estimate: ~4 characters per token for English.

    Good enough for budgeting. Never good enough for billing.
    """
    return max(1, len(text) // 4)


@dataclass
class ToolCall:
    """A request from the model: 'run this tool with these arguments'."""

    id: str
    name: str
    arguments: dict[str, Any]


@dataclass
class Message:
    """One turn. The same shape the OpenAI chat API uses, on purpose."""

    role: str  # system | user | assistant | tool
    content: str | None = None
    tool_calls: list[ToolCall] = field(default_factory=list)
    tool_call_id: str | None = None

    def to_wire(self) -> dict[str, Any]:
        """Convert to the JSON shape an HTTP API expects."""
        payload: dict[str, Any] = {"role": self.role}
        if self.content is not None:
            payload["content"] = self.content
        if self.tool_calls:
            payload["tool_calls"] = [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.name,
                        "arguments": json.dumps(call.arguments),
                    },
                }
                for call in self.tool_calls
            ]
        if self.tool_call_id is not None:
            payload["tool_call_id"] = self.tool_call_id
        return payload


@runtime_checkable
class LLM(Protocol):
    """Anything that can take messages and return the next message.

    Implement this once for each provider. The agent never knows which one it has.
    """

    def complete(
        self,
        messages: list[Message],
        tools: list[dict[str, Any]],
    ) -> Message: ...


class FakeLLM:
    """A scripted model. Returns the messages you queued, in order.

    This is how you test agent logic without spending money or hitting a network.
    Every real agent test suite has something like this.
    """

    def __init__(self, script: list[Message]) -> None:
        self._script = list(script)
        self.calls: list[dict[str, Any]] = []

    def complete(
        self,
        messages: list[Message],
        tools: list[dict[str, Any]],
    ) -> Message:
        self.calls.append(
            {
                "messages": [m.to_wire() for m in messages],
                "tool_names": [t["function"]["name"] for t in tools],
            }
        )
        if not self._script:
            raise RuntimeError("FakeLLM script exhausted: the agent made more calls than scripted")
        return self._script.pop(0)


class OpenAILLM:
    """Real provider. Imported lazily so tests do not need the package or a key.

    Usage:
        llm = OpenAILLM(model="gpt-4.1-mini")
        Agent(llm=llm, registry=registry).run("Where is order A1003?")

    Requires: pip install openai, and OPENAI_API_KEY in the environment.
    """

    def __init__(self, model: str = "gpt-4.1-mini") -> None:
        import os

        try:
            from openai import OpenAI
        except ImportError as exc:  # pragma: no cover - depends on install
            raise SystemExit("pip install openai") from exc

        key = os.environ.get("OPENAI_API_KEY")
        if not key:  # pragma: no cover - depends on environment
            raise SystemExit("set OPENAI_API_KEY, or use FakeLLM for offline work")
        self._client = OpenAI(api_key=key)
        self._model = model

    def complete(
        self,
        messages: list[Message],
        tools: list[dict[str, Any]],
    ) -> Message:  # pragma: no cover - network path
        response = self._client.chat.completions.create(
            model=self._model,
            messages=[m.to_wire() for m in messages],
            tools=tools,
            temperature=0,
        )
        choice = response.choices[0].message
        calls = [
            ToolCall(
                id=call.id,
                name=call.function.name,
                arguments=json.loads(call.function.arguments or "{}"),
            )
            for call in (choice.tool_calls or [])
        ]
        return Message(
            role="assistant",
            content=choice.content,
            tool_calls=calls,
        )
