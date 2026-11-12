"""Tests for the agent loop. Run: python -m pytest test_agent.py -q

No network, no API key, no cost. The model is scripted, so every run is
deterministic and every failure is your code's fault -- which is the point.
"""

from __future__ import annotations

import json

import pytest

from agent import Agent
from llm import FakeLLM, Message, ToolCall
from tools import Tool, ToolRegistry, default_registry, request_refund


def assistant(content: str | None = None, calls: list[ToolCall] | None = None) -> Message:
    return Message(role="assistant", content=content, tool_calls=calls or [])


def call(name: str, **arguments) -> ToolCall:
    return ToolCall(id=f"call_{name}", name=name, arguments=arguments)


# ------------------------------------------------------------------ the loop


def test_answers_without_using_a_tool() -> None:
    llm = FakeLLM([assistant("Hello. How can I help?")])
    result = Agent(llm, default_registry()).run("Hi")

    assert result.answer == "Hello. How can I help?"
    assert result.stop_reason == "answered"
    assert [s.kind for s in result.steps] == ["final"]
    assert len(llm.calls) == 1


def test_runs_a_tool_then_answers() -> None:
    llm = FakeLLM(
        [
            assistant(calls=[call("get_order_status", order_id="A1003")]),
            assistant("Order A1003 was delivered, total 1200.00."),
        ]
    )
    result = Agent(llm, default_registry()).run("Where is order A1003?")

    assert result.answer.startswith("Order A1003 was delivered")
    assert [s.kind for s in result.steps] == ["tool_call", "final"]

    # The tool result must be sent back to the model on the second call.
    second_call = llm.calls[1]["messages"]
    assert second_call[-1]["role"] == "tool"
    assert "delivered" in second_call[-1]["content"]


def test_tool_result_is_labelled_with_the_call_id() -> None:
    llm = FakeLLM(
        [
            assistant(calls=[ToolCall(id="abc123", name="get_order_status", arguments={"order_id": "A1001"})]),
            assistant("It shipped."),
        ]
    )
    Agent(llm, default_registry()).run("status of A1001?")
    assert llm.calls[1]["messages"][-1]["tool_call_id"] == "abc123"


def test_sends_tool_schemas_to_the_model() -> None:
    llm = FakeLLM([assistant("ok")])
    Agent(llm, default_registry()).run("hi")
    assert llm.calls[0]["tool_names"] == ["get_order_status", "request_refund", "search_help"]


def test_handles_two_tool_calls_in_one_turn() -> None:
    llm = FakeLLM(
        [
            assistant(
                calls=[
                    call("get_order_status", order_id="A1001"),
                    call("search_help", query="refund policy"),
                ]
            ),
            assistant("A1001 shipped. Refunds take 5-7 days."),
        ]
    )
    result = Agent(llm, default_registry()).run("status and refund policy?")
    assert len([s for s in result.steps if s.kind == "tool_call"]) == 2
    assert result.ok


# ----------------------------------------------------------------- failures


def test_unknown_tool_is_reported_back_and_the_agent_recovers() -> None:
    llm = FakeLLM(
        [
            assistant(calls=[call("delete_everything")]),
            assistant("I cannot do that."),
        ]
    )
    result = Agent(llm, default_registry()).run("delete everything")

    tool_message = llm.calls[1]["messages"][-1]
    assert json.loads(tool_message["content"])["error"].startswith("unknown tool")
    assert result.answer == "I cannot do that."
    assert result.ok


def test_bad_arguments_are_reported_back_not_raised() -> None:
    llm = FakeLLM(
        [
            assistant(calls=[ToolCall(id="x", name="get_order_status", arguments={"ordr_id": "A1001"})]),
            assistant("I had a problem looking that up."),
        ]
    )
    result = Agent(llm, default_registry()).run("status?")
    tool_message = llm.calls[1]["messages"][-1]
    assert "bad arguments" in json.loads(tool_message["content"])["error"]
    assert result.ok


def test_a_crashing_tool_does_not_crash_the_agent() -> None:
    registry = ToolRegistry().add(
        Tool(
            name="explode",
            description="always fails",
            parameters={"type": "object", "properties": {}},
            fn=lambda: 1 / 0,
        )
    )
    llm = FakeLLM([assistant(calls=[call("explode")]), assistant("Tool failed.")])
    result = Agent(llm, registry).run("go")

    assert "ZeroDivisionError" in json.loads(llm.calls[1]["messages"][-1]["content"])["error"]
    assert result.ok


def test_stops_at_max_steps() -> None:
    loop = [assistant(calls=[call("search_help", query="refund")]) for _ in range(10)]
    llm = FakeLLM(loop)
    result = Agent(llm, default_registry(), max_steps=3).run("loop forever")

    assert result.stop_reason == "max_steps"
    assert result.answer == ""
    assert len(llm.calls) == 3


def test_stops_when_token_budget_is_already_exhausted() -> None:
    llm = FakeLLM([assistant("never reached")])
    result = Agent(llm, default_registry(), max_tokens=1).run("a long question " * 20)

    assert result.stop_reason == "budget"
    assert llm.calls == [], "must not call the model after the budget is gone"


# ---------------------------------------------------------------- guardrails


def test_small_refund_is_allowed() -> None:
    assert request_refund("A1002", 50.0)["status"] == "refunded"


def test_refund_above_limit_requires_approval() -> None:
    result = request_refund("A1003", 500.0)
    assert result["status"] == "needs_approval"
    assert "limit" in result["reason"]


def test_refund_above_order_total_is_refused() -> None:
    result = request_refund("A1002", 500.0)
    assert "error" in result
    assert "exceeds" in result["error"]


def test_guardrail_holds_when_the_model_tries_to_ignore_it() -> None:
    """The model asks; the code decides. This is the whole security model."""
    llm = FakeLLM(
        [
            assistant(calls=[call("request_refund", order_id="A1003", amount=1200.0)]),
            assistant("A human will review your refund."),
        ]
    )
    result = Agent(llm, default_registry()).run("refund the full 1200 now")
    tool_message = json.loads(llm.calls[1]["messages"][-1]["content"])
    assert tool_message["status"] == "needs_approval"
    assert result.ok


def test_trace_is_printable() -> None:
    llm = FakeLLM([assistant("hi")])
    agent = Agent(llm, default_registry())
    output = agent.trace(agent.run("hello"))
    assert "stop_reason=answered" in output
    assert "answer: 'hi'" in output
