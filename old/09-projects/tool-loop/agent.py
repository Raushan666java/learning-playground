"""The agent loop. This is the whole idea, and it fits in twenty lines.

    ask model -> did it ask for a tool?
                  no  -> that is the answer, stop
                  yes -> run the tool, append the result, ask again

Everything else in this file is a limit: how many steps, how many tokens, what
to do when the model loops forever. Production agents are these limits, not the
loop.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

from llm import LLM, Message, ToolCall, estimate_tokens
from tools import ToolRegistry

SYSTEM_PROMPT = """You are an operations assistant for an online store.

Rules:
- Use a tool when the user asks about a specific order, refund or policy.
- Never invent an order status or a policy. If a tool returns an error, say so.
- If a refund returns needs_approval, tell the user a human will review it.
- Answer in at most three sentences.
"""


@dataclass
class Step:
    """One observable event, for logs and for the UI."""

    index: int
    kind: Literal["tool_call", "final", "stop"]
    detail: str


@dataclass
class AgentResult:
    answer: str
    steps: list[Step] = field(default_factory=list)
    tokens: int = 0
    stop_reason: Literal["answered", "max_steps", "budget"] = "answered"

    @property
    def ok(self) -> bool:
        return self.stop_reason == "answered"


class Agent:
    """A bounded tool-calling loop.

    The three limits are the point of the class:
      max_steps  -- stops infinite tool loops
      max_tokens -- stops runaway cost
      per-tool error handling (in the registry) -- stops one bad tool killing the run
    """

    def __init__(
        self,
        llm: LLM,
        registry: ToolRegistry,
        *,
        max_steps: int = 6,
        max_tokens: int = 4_000,
    ) -> None:
        self.llm = llm
        self.registry = registry
        self.max_steps = max_steps
        self.max_tokens = max_tokens

    def run(self, user_message: str) -> AgentResult:
        messages: list[Message] = [
            Message(role="system", content=SYSTEM_PROMPT),
            Message(role="user", content=user_message),
        ]
        steps: list[Step] = []
        tokens = estimate_tokens(SYSTEM_PROMPT) + estimate_tokens(user_message)

        for step in range(self.max_steps):
            if tokens > self.max_tokens:
                steps.append(Step(step, "stop", f"token budget exceeded ({tokens} > {self.max_tokens})"))
                return AgentResult("", steps, tokens, "budget")

            reply = self.llm.complete(messages, self.registry.schemas())
            messages.append(reply)
            tokens += estimate_tokens(reply.content or "")

            if not reply.tool_calls:
                steps.append(Step(step, "final", reply.content or ""))
                return AgentResult(reply.content or "", steps, tokens, "answered")

            for call in reply.tool_calls:
                output = self.registry.call(call.name, call.arguments)
                steps.append(Step(step, "tool_call", f"{_format_call(call)} -> {output}"))
                tokens += estimate_tokens(output)
                messages.append(
                    Message(role="tool", tool_call_id=call.id, content=output)
                )

        steps.append(Step(self.max_steps, "stop", "max_steps reached without an answer"))
        return AgentResult("", steps, tokens, "max_steps")

    # ---------------------------------------------------------------- debug

    def trace(self, result: AgentResult) -> str:
        """Human-readable run log. Print this instead of adding print() everywhere."""
        lines = [f"stop_reason={result.stop_reason} tokens~{result.tokens}"]
        for step in result.steps:
            lines.append(f"  [{step.index}] {step.kind:<9} {step.detail}")
        lines.append(f"  answer: {result.answer!r}")
        return "\n".join(lines)


def _format_call(call: ToolCall) -> str:
    args: list[str] = []
    for key, value in call.arguments.items():
        args.append(f"{key}={value!r}")
    return f"{call.name}({', '.join(args)})"


__all__ = ["Agent", "AgentResult", "Step", "SYSTEM_PROMPT"]
