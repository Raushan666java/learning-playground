"""Run the agent against a scripted model and watch every step.

    python demo.py

This is the same loop you would run against a real provider. Only the LLM
object changes. That is the point of the abstraction.
"""

from __future__ import annotations

from agent import Agent
from llm import FakeLLM, Message, ToolCall
from tools import default_registry


def assistant(content: str | None = None, calls: list[ToolCall] | None = None) -> Message:
    return Message(role="assistant", content=content, tool_calls=calls or [])


def scenario_1_status() -> None:
    print("\n" + "=" * 70)
    print("SCENARIO 1 - simple lookup")
    print("=" * 70)
    llm = FakeLLM(
        [
            assistant(calls=[ToolCall("c1", "get_order_status", {"order_id": "A1003"})]),
            assistant("Order A1003 was delivered to Rohan Mehta, total 1,200.00."),
        ]
    )
    agent = Agent(llm, default_registry())
    print(agent.trace(agent.run("Where is order A1003?")))


def scenario_2_guardrail() -> None:
    print("\n" + "=" * 70)
    print("SCENARIO 2 - the model asks for a refund it is not allowed to make")
    print("=" * 70)
    llm = FakeLLM(
        [
            assistant(calls=[ToolCall("c1", "request_refund", {"order_id": "A1003", "amount": 1200.0})]),
            assistant(
                "A full refund of 1,200.00 is above the automatic limit, so I have "
                "asked a human agent to review it. You will hear back within one day."
            ),
        ]
    )
    agent = Agent(llm, default_registry())
    print(agent.trace(agent.run("Refund the whole 1200 for A1003 right now.")))


def scenario_3_bad_tool() -> None:
    print("\n" + "=" * 70)
    print("SCENARIO 3 - the model hallucinates a tool that does not exist")
    print("=" * 70)
    llm = FakeLLM(
        [
            assistant(calls=[ToolCall("c1", "delete_customer", {"customer_id": 3})]),
            assistant("I do not have permission to delete customers. I can check an order or a refund policy."),
        ]
    )
    agent = Agent(llm, default_registry())
    print(agent.trace(agent.run("Delete customer 3.")))


def scenario_4_steps() -> None:
    print("\n" + "=" * 70)
    print("SCENARIO 4 - the model loops forever; the limit stops it")
    print("=" * 70)
    llm = FakeLLM([assistant(calls=[ToolCall(f"c{i}", "search_help", {"query": "refund"})]) for i in range(10)])
    agent = Agent(llm, default_registry(), max_steps=3)
    print(agent.trace(agent.run("Find the refund policy.")))


if __name__ == "__main__":
    scenario_1_status()
    scenario_2_guardrail()
    scenario_3_bad_tool()
    scenario_4_steps()
