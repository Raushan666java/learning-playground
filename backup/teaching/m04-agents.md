# Module 4 — Agent engineering: where demos become production

You have the pieces: tool-loop (15 tests) and the telecalling agent's 9-state
machine. This module turns them into the interview answers that separate you
from the prompt-only crowd. The headline: **an agent is a while-loop with
guardrails, and the guardrails live in code.**

---

## 4.1 State machine vs vibes

Why the 9-state machine instead of "prompt the model to behave"?

- A prompt is a *request*. A state machine is a *type system for behaviour*:
  illegal transitions are unrepresentable.
- Testability: 9 states, enumerated transitions — every edge is a unit test.
- Auditability: a log line per transition is a call transcript a regulator or
  a client can read.
- Prompt-only agents fail nondeterministically; you cannot demo a client a
  thing that fails 3% of the time.

Rule of thumb: states for the *conversation lifecycle*, prompts for the
*wording inside a state*.

## 4.2 Guardrails in code, not prompts

A prompt can say "never refund more than 100". It will be violated. Instead:

```python
def refund(amount: int) -> None:
    if amount > policy.max_refund:          # 100
        raise RefundLimitError(amount)      # returned to the model as data
    payment_refund(amount)
```

Prompt tells the model the policy; code enforces it. The model is an
untrusted caller with a nice interface — exactly how you already treat user
input. Validate tool args like request bodies (pydantic), authorise like
endpoints, and log like money movement (because it is).

## 4.3 The duplicate-refund problem (the senior-candidate question)

The model calls the refund tool twice because of a retry. Two refunds = real
money lost, and almost no 3-year candidate has thought about it.

Fix: **idempotency keys on every write action**, exactly like payment APIs:

```python
def refund(order_id: str, amount: int, idempotency_key: str) -> Result:
    existing = store.get(key=f"refund:{idempotency_key}")
    if existing:
        return existing                      # replay, don't re-execute
    result = do_refund(order_id, amount)
    store.put(f"refund:{idempotency_key}", result)
    return result
```

Key = (action, order_id, amount, attempt) hashed. Same rule as your Laravel
queue job dedupe or Stripe's Idempotency-Key header. The retry replays the
stored result instead of charging twice. This one answer is worth a level.

## 4.4 Termination: two budgets, always

A loop that can call tools forever will. Enforce BOTH:

```python
for step in range(max_steps):                       # wall-clock steps
    if token_budget.spent > token_budget.limit:     # cost ceiling
        break
    ...
else:
    return fallback()   # "I need to hand this to a human" — a designed state
```

The fallback is not failure; it is a product decision (escalate to human).
Agents that end are deployable; agents that don't are demos.

## 4.5 Tool errors are data, not exceptions to the user

```python
try:
    result = tool.run(args)
except ToolError as e:
    messages.append({"role": "tool", "content": f"ERROR: {e}"})   # model can adapt
```

Kill the request only for bugs (your code is wrong). Return *operational*
errors as data so the model can retry differently, re-ask the user, or route
to a human. Crashing on a 500 from a tool is throwing away the agent's one
advantage: it can react.

## 4.6 Multi-agent: one pattern is enough

Supervisor + worker: a router agent classifies/delegates, worker agents do
scoped work with their own tools, supervisor merges. That satisfies "multi-agent
orchestration" honestly. Do NOT build swarms; add the 2-agent pattern on top of
your existing loop (2 days, roadmap-approved).

## 4.7 MCP in one paragraph

Model Context Protocol: a standard way to expose tools/resources to any
client. If tool-loop's `TOOLS` list were a service speaking MCP, any editor or
agent could use your tools without importing your code. Practically: wrap one
existing tool as an MCP server (1 day) so you can say it truthfully; the
concepts are exactly function-calling you already have.

## Exercise (assigned, yours)

Add idempotency keys to the refund/write path of the telecalling agent, with a
test that fires the same call twice and asserts one charge. **Your code.**
