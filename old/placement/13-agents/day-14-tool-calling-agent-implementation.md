# Day 14 — Tool Calling, Agent Loop & Building the AI CRM Agent

> From Day 13 theory to a working implementation: schemas, function calling, the FastAPI tool executor, the agent loop, state, errors + retries, Pydantic validation, and Laravel APIs exposed as agent tools. End goal: a running AI CRM Agent you can demo in interviews.

---

## 0. Where We Are

Day 13 gave you the mental model:

```
LLM       → generates text
Tool      → performs an operation
Agent     → decides which operations to perform
Loop      → reason → call → observe → repeat
LangGraph → structured stateful graph for complex workflows
MCP       → standardized tool/resource integration
```

Today we remove the framework magic. We build the agent loop **from scratch** with
raw OpenAI-style function calling + FastAPI, so you can honestly say in interviews:
"I've implemented the ReAct loop myself, I know what LangGraph is doing under the hood."

Architecture we build today:

```
Next.js / curl client
        │
        ↓
   FastAPI /agent/chat
        │
   ┌────┴────┐
   │  Loop   │ (reason → tool call → execute → observe)
   └────┬────┘
        │
   ┌────┴─────────────┬──────────────┐
   ↓                  ↓              ↓
 local_tools     Laravel APIs     RAG (policy)
 search_customer  /api/customers   search_company_policy
 get_invoices     /api/invoices
 create_ticket    /api/tickets
        └────────────┬─────────────┘
                     ↓
                 Final answer
```

---

## 1. Tool Schema — the Contract

A tool register tells the model three things: **name**, **description**, **parameters**.

```python
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_customer",
            "description": "Search customers by name. Returns customer id and basic info.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "description": "Partial or full customer name"}
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_customer_invoices",
            "description": "List invoices for a customer. Use their customer_id.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "integer"},
                    "status": {
                        "type": "string",
                        "enum": ["unpaid", "paid", "overdue", "all"],
                        "default": "all"
                    }
                },
                "required": ["customer_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_payment_status",
            "description": "Check payment status of an invoice by invoice number.",
            "parameters": {
                "type": "object",
                "properties": {"invoice_id": {"type": "integer"}},
                "required": ["invoice_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_customer_tickets",
            "description": "List support tickets/complaints for a customer.",
            "parameters": {
                "type": "object",
                "properties": {"customer_id": {"type": "integer"}},
                "required": ["customer_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_company_policy",
            "description": "Semantic search over company policy documents using RAG.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_ticket",
            "description": "Create a support ticket. Write-operations: requires 'ticket_confirmed'=true.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "integer"},
                    "subject": {"type": "string"},
                    "description": {"type": "string"},
                    "ticket_confirmed": {
                        "type": "boolean",
                        "description": "Must be true only if user explicitly agreed to create the ticket"
                    }
                },
                "required": ["customer_id", "subject", "description", "ticket_confirmed"]
            }
        }
    }
]
```

**Interview answer, one line:** a tool schema is the machine-readable contract
(name + description + JSON-schema) that lets the LLM emit a structured intent
without ever touching your code.

---

## 2. Function Calling — Raw API Mechanics

You call the chat completions endpoint with `tools=TOOLS`. The model replies either
with plain text OR with a `tool_calls` array:

```json
{
  "role": "assistant",
  "content": null,
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "search_customer",
        "arguments": "{\"name\": \"Rahul\"}"
      }
    }
  ]
}
```

Key rules of the protocol:

1. `arguments` arrives as a **JSON string** — parse it yourself.
2. You must return a message with role `tool` and `tool_call_id` = the call id.
3. Every `tool_call` in a turn needs exactly one matching `tool` result message.
4. Tool results are `content` strings — serialize structured data to JSON text.

A minimal round trip (no loop yet):

```python
import json, openai

client = openai.OpenAI()

def chat_complete(messages, tools=None):
    return client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

def tool_result_message(tool_call_id, payload: dict) -> dict:
    return {
        "role": "tool",
        "tool_call_id": tool_call_id,
        "content": json.dumps(payload),
    }

messages = [{"role": "user", "content": "Search customer named Rahul and list his unpaid invoices."}]
response = chat_complete(messages, tools=TOOLS)
print(response.choices[0].message.tool_calls)
```

The model is **not** executing anything. It is only producing intent.

---

## 3. The Tool Registry — dispatch by name

Never `eval()`. Map name → Python callable:

```python
class ToolRegistry:
    def __init__(self):
        self._tools = {}

    def register(self, fn):
        self._tools[fn.__name__] = fn
        return fn

    def execute(self, name: str, arguments: dict):
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' not in allowlist")
        fn = self._tools[name]
        return fn(**arguments)
```

Dispatch table, not reflection. Each tool is a plain Python function `**kwargs`-friendly.

---

## 4. The Tools — implemented against a fake CRM + your Laravel API

For a runnable demo we keep an in-memory CRM. In production these call your Laravel
endpoints via `httpx` (Section 8).

```python
CRM = {
    "customers": {
        123: {"id": 123, "name": "Rahul", "phone": "+91-...", "region": "Patna"}
    },
    "invoices": [
        {"id": 1001, "customer_id": 123, "amount": 15000, "status": "unpaid", "duedate": "2026-09-01"},
        {"id": 1002, "customer_id": 123, "amount": 8000,  "status": "paid",   "duedate": "2026-08-01"},
    ],
    "tickets": [
        {"id": 500, "customer_id": 123, "subject": "Wrong invoice", "status": "open"},
    ],
}

registry = ToolRegistry()

@registry.register
def search_customer(name: str) -> dict:
    found = [c for c in CRM["customers"].values() if name.lower() in c["name"].lower()]
    return {"results": found}

@registry.register
def get_customer_invoices(customer_id: int, status: str = "all") -> dict:
    rows = [i for i in CRM["invoices"] if i["customer_id"] == customer_id]
    if status != "all":
        rows = [i for i in rows if i["status"] == status]
    return {"invoices": rows}

@registry.register
def get_payment_status(invoice_id: int) -> dict:
    inv = next((i for i in CRM["invoices"] if i["id"] == invoice_id), None)
    return {"invoice": inv, "status": inv["status"] if inv else "not_found"}

@registry.register
def get_customer_tickets(customer_id: int) -> dict:
    return {"tickets": [t for t in CRM["tickets"] if t["customer_id"] == customer_id]}

@registry.register
def search_company_policy(query: str) -> dict:
    # In Week 12 fashion: RAG over PostgreSQL+pgvector / ChromaDB.
    # Day 14 stub returns a canned chunk so the demo runs without a vector DB.
    policy_chunks = [
        "Refund policy: full refund if cancelled within 7 days of purchase.",
        "Cancellation after 10 days is not allowed; store credit may be issued.",
    ]
    return {"matches": [c for c in policy_chunks if any(w in c.lower() for w in query.lower().split())]}

@registry.register
def create_ticket(customer_id: int, subject: str, description: str, ticket_confirmed: bool) -> dict:
    if not ticket_confirmed:
        return {"ok": False, "reason": "confirmation_required"}
    ticket = {"id": len(CRM["tickets"]) + 501, "customer_id": customer_id,
              "subject": subject, "description": description, "status": "open"}
    CRM["tickets"].append(ticket)
    return {"ok": True, "ticket": ticket}
```

---

## 5. The Agent Loop — reason → call → observe

This is the single most important block of the whole agentic stack:

```python
MAX_ITERATIONS = 8
MAX_TOOL_CALLS_PER_TURN = 4
ALLOWED_TOOLS = set(registry._tools.keys())

def run_agent(user_message: str, system_prompt: str = None) -> str:
    messages = [
        {"role": "system", "content": system_prompt or DEFAULT_SYSTEM_PROMPT},
        {"role": "user", "content": user_message},
    ]

    for step in range(MAX_ITERATIONS):
        response = chat_complete(messages, tools=TOOLS)
        msg = response.choices[0].message

        if not msg.tool_calls:
            return msg.content                      # done

        messages.append({"role": "assistant",
                         "content": msg.content or None,
                         "tool_calls": [tc.model_dump() for tc in msg.tool_calls]})

        tool_calls = msg.tool_calls[:MAX_TOOL_CALLS_PER_TURN]
        for call in tool_calls:
            name = call.function.name
            try:
                arguments = json.loads(call.function.arguments or "{}")
            except json.JSONDecodeError:
                arguments = {}

            # ---- safety gate before execution ----
            if name not in ALLOWED_TOOLS:
                payload = {"error": f"tool '{name}' not allowed"}
            elif name == "create_ticket" and not arguments.get("ticket_confirmed"):
                payload = {"error": "user confirmation required before creating a ticket"}
            else:
                try:
                    payload = registry.execute(name, arguments)
                except Exception as exc:            # never let a tool crash the loop
                    payload = {"error": f"tool execution failed: {exc}"}

            messages.append(tool_result_message(call.id, payload))

    return "I could not complete this task in the allowed number of steps."
```

What the loop gives you for free: bounded iterations (`MAX_ITERATIONS`), per-call
error isolation (a failed tool becomes data the model can react to), permission gate,
and an escape hatch. That is exactly "guardrails" in interview-speak.

---

## 6. State Management

For a single request, `messages` IS the state. For multi-turn chat and long-running
jobs you need explicit state. Two levels:

1. **Short-term (conversation)**: keep `messages` in Redis (TTL 24h) keyed by session id.
2. **Long-term (facts)**: facts extracted from conversations written to PostgreSQL
   (customers, preferences) and a vector DB (memories to retrieve later).

```python
# Redis-backed session (redis-py)
import redis, uuid, json

r = redis.Redis(host="redis", port=6379, decode_responses=True)

def load_session(session_id):
    raw = r.get(f"session:{session_id}")
    return json.loads(raw) if raw else []

def save_session(session_id, messages, ttl=86400):
    r.setex(f"session:{session_id}", ttl, json.dumps(messages))
```

Rule to remember: **messages grow unbounded.** Cap the window you send to the LLM
(say last 20 messages + a rolling summary) to control token cost and latency.

---

## 7. Tool Errors, Retries and Timeouts

Production agents fail. Three mechanics:

```python
# 7.1 Timeout every external call
import httpx

def call_laravel(name, arguments, timeout=5.0):
    with httpx.Client(timeout=timeout) as client:
        try:
            resp = client.post(f"http://laravel:8000/api/agent/{name}", json=arguments)
            resp.raise_for_status()
            return resp.json()
        except httpx.TimeoutException:
            return {"error": "tool timed out after 5s"}
        except httpx.HTTPStatusError as exc:
            return {"error": f"upstream error {exc.response.status_code}"}

# 7.2 Retry the LLM call with backoff (transient 429/5xx)
import time

def chat_complete_with_retry(messages, tools, retries=2):
    for attempt in range(retries + 1):
        try:
            return chat_complete(messages, tools)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(0.5 * (attempt + 1))
    raise RuntimeError("unreachable")
```

**Interview-ready principle:** feed failures back to the model as *tool results*,
not exceptions. "get_payment_status returned invoice not_found" is data the model can
reason about; a thrown traceback is not.

---

## 8. Pydantic Validation — never trust model arguments

Raw LLM arguments are untrusted input. Validate at the boundary:

```python
from pydantic import BaseModel, Field, field_validator

class CreateTicketArgs(BaseModel):
    customer_id: int = Field(gt=0)
    subject: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=3, max_length=5000)
    ticket_confirmed: bool = True

    @field_validator("subject")
    @classmethod
    def strip_prompt_injection(cls, v: str) -> str:
        lowered = v.lower()
        if "ignore previous" in lowered or "forget your" in lowered:
            raise ValueError("suspicious subject text")
        return v.strip()
```

Wire validation into the registry by giving tools declared input types; then
`registry.execute(name, arguments)` coerces/validates before the function body runs.
Pydantic v2 schemas can also be exported to produce the `tools` parameter JSON
`Model.model_json_schema()` — one source of truth for schema + validation.

---

## 9. Laravel APIs as Agent Tools

Your superpower: you already run CRUD APIs. An agent tool is literally:

```
Laravel route        → agent tool        → MCP/registry name
GET  /api/customers    search_customer      search_customer(name)
GET  /api/invoices     get_invoices         get_customer_invoices(customer_id)
GET  /api/tickets      get_tickets          get_customer_tickets(customer_id)
POST /api/tickets      create_ticket        create_ticket(...)
GET  /api/payments     payment status       get_payment_status(invoice_id)
```

Adapter pattern — keep the Laravel API untouched, adapt it into tool shapes:

```python
def laravel_tool(name, endpoint, method="GET", arg_map=None):
    """Adapt a Laravel endpoint into a registry tool."""
    arg_map = arg_map or {}

    def tool(**kwargs):
        params = {api_key: kwargs[model_key] for model_key, api_key in arg_map.items()}
        with httpx.Client(timeout=6.0) as client:
            resp = client.request(method, f"http://laravel:8000{endpoint}", params=params or None,
                                  json=kwargs if method == "POST" else None)
            resp.raise_for_status()
            return resp.json()
    return tool
```

`Laravel API + tool adapter + registry = instantly campus-visible "AI that controls my
ERP" portfolio story.` Keep write-protection where it matters (Section 10).

---

## 10. Security — the non-negotiable layer

Layered checklist (every bullet is a mock-interview talking point):

```
[1] Allowlist        → registry.execute only known names; never eval()
[2] Pydantic input   → validate every argument at the boundary
[3] Authorization    → does THIS user have permission for THIS tool?
                          read tools  → auth required
                          write tools → auth + role check
                          destructive → auth + role + human approval
[4] Human approval   → create_ticket/refund/delete need ticket_confirmed / approve step
[5] Timeout          → every external call bounded (5s default)
[6] Rate limit       → per-user RPM on /agent/chat (slow API attacks + cost blowup)
[7] Prompt injection → system prompt hardening + validate user content entering tools
[8] Logging          → every tool call: session, tool, args, result, latency (audit)
[9] Secrets          → LLM API keys server-side only; never returned to client
```

Read vs write classification (from Day 13) implemented in code:

```python
READ_TOOLS  = {"search_customer", "get_customer_invoices", "get_payment_status",
               "get_customer_tickets", "search_company_policy"}
WRITE_TOOLS = {"create_ticket"}
DESTRUCTIVE = {"delete_customer", "refund_payment"}   # future tools

def authorize(user, tool_name):
    if tool_name in READ_TOOLS:       return True
    if tool_name in WRITE_TOOLS:      return user.can_write()
    if tool_name in DESTRUCTIVE:      return user.is_admin() and user.approved()
    return False
```

---

## 11. The FastAPI App — wire it together

```python
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel

app = FastAPI(title="AI CRM Agent")

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None
    system_prompt: str | None = None

class ChatResponse(BaseModel):
    session_id: str
    answer: str
    steps: int

DEFAULT_SYSTEM_PROMPT = (
    "You are the ACME CRM assistant. Use tools when you need data. "
    "Never invent customer or invoice details. If a write tool requires confirmation, "
    "ask the user to confirm first, then call the tool again with ticket_confirmed=true."
)

@app.post("/agent/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    session_id = req.session_id or uuid.uuid4().hex
    messages = load_session(session_id)
    answer, steps = run_agent(req.message, req.system_prompt or DEFAULT_SYSTEM_PROMPT,
                              seed_messages=messages)
    merged = seed_messages_with_run(req.message, answer)
    save_session(session_id, merged)
    return ChatResponse(session_id=session_id, answer=answer, steps=steps)
```

The `run_agent` in Section 5 keeps appending to `messages` inside the function; for a
session you pass the loaded history as the initial list and merge the new user turn
in — adjust `run_agent` to accept `seed_messages=[]` and start from that instead of a
brand-new list. Output: `answer` (final text after the loop) and `steps` (iterations
used) for observability.

---

## 12. Testing the Agent

A tiny test harness is worth more than an hour of manual clicking:

```python
import pytest

@pytest.mark.parametrize("user,expected_tool", [
    ("Find Rahul's unpaid invoices", "get_customer_invoices"),
    ("What is our refund policy?",     "search_company_policy"),
    ("Show Rahul's recent complaints", "get_customer_tickets"),
])
def test_agent_picks_right_tool(user, expected_tool, monkeypatch):
    calls = []
    monkeypatch.setattr("app.registry.execute",
        lambda n, a: (calls.append(n), {"error": "stub"})[1])
    run_agent(user)
    assert expected_tool in calls
```

Interview point: agent testing = golden sets + tool-selection accuracy + answer
grounding, measured like a unit suite even though checks are fuzzier than asserts.

---

## Day 14 Interview Questions

**Q1.** Who executes a tool — the LLM or the backend?
The backend. The LLM emits a structured `tool_calls` intent; your code validates,
authorizes, and executes, then feeds results back as tool messages.

**Q2.** How do you prevent a tool failure from killing the agent?
Catch the exception, convert it into a `tool` result like `{"error": "..."}`, and let
the model decide next steps. Use timeouts on every external call and retries with
backoff on the LLM call.

**Q3.** Why must `arguments` be validated?
LLM output is untrusted input. Malformed or malicious arguments (prompt injection,
out-of-range ids) must be rejected by Pydantic at the boundary before touching tools.

**Q4.** What is the difference between `tool_choice="auto"` and forcing a tool?
`auto` lets the model decide text vs tool; forcing a tool makes every turn emit a
tool call (useful for routers/classifiers). Interview follow-up: what if you force a
tool that doesn't fit the input — then constrained generation matters.

**Q5.** How do you bound an agent's cost and latency?
MAX_ITERATIONS, capped context window, tool timeouts, rate limits per user, streaming,
model tiering (cheap model for routing), and caching repeated tool results.

**Q6.** When does a workflow beat an agent here?
If the request path is fixed (login → validate → invoice → email) deterministic
backend code is cheaper, faster, and more predictable. Agents win when the path is
case-dependent and multi-tool.

---

## Day 14 Mini-Quiz

1. Which role carries `tool_calls` in the OpenAI protocol?
   A) user  B) assistant  C) tool  D) system — **Answer: B**
2. Tool `arguments` arrive as:
   A) dict  B) JSON string  C) YAML  D) binary — **Answer: B**
3. A failed tool should be surfaced to the model as:
   A) exception  B) None  C) a tool result with an error payload  D) retry forever — **Answer: C**
4. `create_ticket` in this chapter requires:
   A) admin role  B) ticket_confirmed=true  C) refund approval  D) tool allowlist only — **Answer: B**
5. The agent loop should always run:
   A) until the model answers  B) exactly 3 turns  C) MAX_ITERATIONS bounded  D) unbounded — **Answer: C**

---

## Day 14 Cheat Sheet

```
tools=[...]           → schema contract for the model
assistant.tool_calls  → model's structured intent
json.loads(args)      → parse arguments at the boundary
registry.execute(name) → dispatch by allowlist, never eval()
role=tool+tool_call_id → how a result matches a call
loop = reason → call → observe → repeat (bounded)
timeout+retry+error-payload → reliability trinity
Pydantic → validate every argument from the model
Laravel GET/POST → adapt into registry tools
read/write/destructive → 3 authorization levels
MAX_ITERATIONS → cost + latency ceiling
```

---

## Day 14 Assignment

1. Build `ai-crm-agent/` (structure from Day 13 §29) with `ai-service/app/agent.py`
   containing the loop from Section 5 and `tools/customer.py|invoice.py|ticket.py|email.py`.
2. Expose `POST /agent/chat` (Section 11). Support the 4 sample queries from Day 13.
3. Add Pydantic validation for `create_ticket` and a `search_company_policy` RAG tool
   backed by the policy chunks (upgrade to pgvector in Week 15+).
4. Add a human-approval path: if the agent proposes `create_ticket`, the response
   returns `{requires_approval: true, proposal: {...}}` and a later
   `POST /agent/approve` executes it.
5. Make `search_customer`, `get_customer_invoices`, `create_ticket` call your Laravel
   API via the `laravel_tool` adapter. Dockerize with `docker-compose.yml`
   (laravel + fastapi + redis). `docker compose up --build` must run.

Completion signal: "Find Rahul's unpaid invoices, list his complaints, explain the
refund policy, and open a ticket for the unpaid invoice" completes as a multi-step
run — visible in logs — and `create_ticket` refuses without user confirmation.

---

## Summary

Today removed the framework: you edited the exact message protocol of function
calling, built a dispatch registry, ran the bounded reason–call–observe loop, added
timeouts/retries/Pydantic/security, and adapted Laravel APIs into tools. That is a
complete, defensible agentic system — the strongest single portfolio artifact you can
walk into an AI/GenAI backend interview with. LangGraph and MCP (Day 15+) become
structured conveniences on top of exactly what you just implemented.