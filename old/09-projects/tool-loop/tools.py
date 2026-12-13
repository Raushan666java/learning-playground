"""Tools the model is allowed to call, and the registry that makes that safe.

A tool is three things: a name, a JSON schema the model can read, and a Python
function you trust. The registry is the only place allowed to execute anything.

The rule that matters: the model never runs code. It returns a *request* to run
a tool, and your registry decides whether that request is valid, allowed, and
within limits. Every security property of an agent lives in this file.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

# --------------------------------------------------------------------- data

ORDERS: dict[str, dict[str, Any]] = {
    "A1001": {"status": "shipped", "total": 250.0, "customer": "Aarav Sharma"},
    "A1002": {"status": "pending", "total": 90.0, "customer": "Fatima Al Mansoori"},
    "A1003": {"status": "delivered", "total": 1200.0, "customer": "Rohan Mehta"},
}

HELP_ARTICLES = [
    {"id": "h1", "title": "How refunds work", "body": "Refunds return to the original payment method in 5-7 days."},
    {"id": "h2", "title": "Cancelling an order", "body": "Orders can be cancelled until they ship."},
    {"id": "h3", "title": "Damaged item", "body": "Report within 48 hours with a photo."},
]

# A hard business limit. Not a prompt instruction -- a code check.
AUTO_REFUND_LIMIT = 100.0


# -------------------------------------------------------------------- tools


def get_order_status(order_id: str) -> dict[str, Any]:
    """Read-only lookup. Safe to call freely."""
    order = ORDERS.get(order_id.upper())
    if order is None:
        return {"error": f"order {order_id} not found"}
    return {"order_id": order_id.upper(), **order}


def request_refund(order_id: str, amount: float) -> dict[str, Any]:
    """Write action with a guardrail.

    The model can ask for any amount. Code decides. Anything above the limit is
    refused and must go to a human -- that refusal is the product working.
    """
    order = ORDERS.get(order_id.upper())
    if order is None:
        return {"error": f"order {order_id} not found"}
    if amount <= 0:
        return {"error": "amount must be positive"}
    if amount > order["total"]:
        return {"error": f"refund exceeds order total ({order['total']:.2f})"}
    if amount > AUTO_REFUND_LIMIT:
        return {
            "status": "needs_approval",
            "reason": f"amount above auto-refund limit of {AUTO_REFUND_LIMIT:.2f}",
            "next_step": "create a ticket for a human agent",
        }
    return {"status": "refunded", "order_id": order_id.upper(), "amount": amount}


def search_help(query: str) -> dict[str, Any]:
    """Naive keyword search. Deliberately dumb, so retrieval quality is visible."""
    words = {w for w in query.lower().split() if len(w) > 2}
    scored = []
    for article in HELP_ARTICLES:
        haystack = f"{article['title']} {article['body']}".lower()
        score = sum(1 for w in words if w in haystack)
        if score:
            scored.append({"score": score, **article})
    scored.sort(key=lambda item: item["score"], reverse=True)
    return {"query": query, "results": scored[:3]}


# ----------------------------------------------------------------- registry


@dataclass
class Tool:
    name: str
    description: str
    parameters: dict[str, Any]
    fn: Callable[..., Any]

    def schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


class ToolRegistry:
    """Holds tools, publishes schemas, executes calls. Never trusts arguments."""

    def __init__(self) -> None:
        self._tools: dict[str, Tool] = {}

    def add(self, tool: Tool) -> "ToolRegistry":
        if tool.name in self._tools:
            raise ValueError(f"duplicate tool name: {tool.name}")
        self._tools[tool.name] = tool
        return self

    def schemas(self) -> list[dict[str, Any]]:
        return [tool.schema() for tool in self._tools.values()]

    def names(self) -> list[str]:
        return sorted(self._tools)

    def call(self, name: str, arguments: dict[str, Any]) -> str:
        """Execute one tool call. Always returns a JSON string, never raises.

        Errors are returned to the model as data so it can recover. A crashed
        agent is a worse outcome than a model that reads an error and retries.
        """
        tool = self._tools.get(name)
        if tool is None:
            return json.dumps({"error": f"unknown tool {name!r}", "available": self.names()})
        if not isinstance(arguments, dict):
            return json.dumps({"error": "arguments must be an object"})
        try:
            result = tool.fn(**arguments)
        except TypeError as exc:
            return json.dumps({"error": f"bad arguments for {name}: {exc}"})
        except Exception as exc:  # noqa: BLE001 - tool bugs must not kill the loop
            return json.dumps({"error": f"{type(exc).__name__}: {exc}"})
        return json.dumps(result, ensure_ascii=False)


def default_registry() -> ToolRegistry:
    """The three tools this lesson ships with."""
    registry = ToolRegistry()
    registry.add(
        Tool(
            name="get_order_status",
            description="Look up status, total and customer for an order id.",
            parameters={
                "type": "object",
                "properties": {"order_id": {"type": "string", "description": "e.g. A1003"}},
                "required": ["order_id"],
                "additionalProperties": False,
            },
            fn=get_order_status,
        )
    )
    registry.add(
        Tool(
            name="request_refund",
            description=(
                "Refund an order. Amounts above 100.00 are not allowed automatically "
                "and return needs_approval."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "order_id": {"type": "string"},
                    "amount": {"type": "number", "description": "amount in account currency"},
                },
                "required": ["order_id", "amount"],
                "additionalProperties": False,
            },
            fn=request_refund,
        )
    )
    registry.add(
        Tool(
            name="search_help",
            description="Search the help centre for refund, cancellation or damage policy.",
            parameters={
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
                "additionalProperties": False,
            },
            fn=search_help,
        )
    )
    return registry
