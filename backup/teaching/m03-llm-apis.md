# Module 3 — LLM APIs: the four calls you actually need

Under all SDKs there are four operations. Learn them once, transfer everywhere
(OpenAI, Gemini, Claude, Ollama — your rag-service already has two of these
wired as fallbacks).

---

## 3.1 Chat completions: messages are the whole interface

```python
messages = [
    {"role": "system",    "content": "Answer only from the provided context. Cite pages."},
    {"role": "user",      "content": f"Context:\n{context}\n\nQuestion: {q}"},
    {"role": "assistant", "content": "...previous turn..."},   # for multi-turn
    {"role": "user",      "content": "follow-up"},
]
```

Stateless. "Memory" is you replaying history. Temperature 0 for RAG/factual,
0.7+ for generation. Every turn costs tokens for the WHOLE history — that is
the cost model, not per-message.

## 3.2 Streaming: it's an iterator

```python
for chunk in client.chat(..., stream=True):
    print(chunk.delta, end="")
```

User-perceived latency is first token, not total. For a support assistant,
stream. For an agent's tool-calling turns, don't (you need the complete tool
call before acting).

## 3.3 Tool calling: the loop is the product

The model never executes anything. It emits a *request* to call a function;
your code executes it and posts the result back. Then the loop:

```python
while True:
    resp = chat(messages, tools=TOOLS)
    if not resp.tool_calls:
        return resp.content          # final answer
    for call in resp.tool_calls:
        result = execute(call.name, call.arguments)   # YOUR code, sandboxed
        messages.append({"role": "tool", "name": call.name, "content": result})
```

That loop IS your tool-loop repo. Everything else (LangGraph, AutoGen) is
ergonomics on top of this while-loop. The consequences:

- `execute()` is a trust boundary — validate args, check permissions, cap it.
- tools' names + docstrings are the model's only API docs; write them like you
  write OpenAPI descriptions.
- the loop needs a termination rule (Module 4).

## 3.4 Structured output: prompts are not contracts

"Return JSON only" is a wish. A schema is a contract:

```python
resp = client.chat(
    response_format={"type": "json_schema",
                     "json_schema": {"name": "verdict", "schema": {...}}}
)
Verdict.model_validate_json(resp.content)   # pydantic validates or raises
```

Use for extraction, routing, verdicts. Validate with pydantic; on failure,
retry once with the validation error in the prompt; then fail loudly. Never
`json.loads` and hope.

## 3.5 Tokens and money: the arithmetic you do out loud in interviews

```
cost = (prompt_tokens × in_rate + completion_tokens × out_rate) / 1_000_000
```

- prompt tokens include system + history + retrieved context every call —
  retrieval makes each turn *bigger*, so top-k is a cost decision, not just a
  quality one.
- cached prompt tokens are billed at a fraction; put stable content (system
  prompt, policy) FIRST so it caches.
- route: small model first, escalate on failure/complexity. Your 6.75 vs 0.18
  per-call comparison is the right instinct — instrument it per request.
- `max_tokens` caps completion cost; set it deliberately, not at 4096 forever.

## 3.6 Resilience: the API is a remote dependency

Timeouts (set one), retries with exponential backoff for 429/5xx **only**
(never retry a 400 — same result, same bill), and a fallback (your Ollama
path). Rate limits are per-minute windows: a queue with spacing beats an
exception storm.

## Exercises

1. Add cost accounting to tool-loop: accumulate tokens per run, print a
   per-run bill. (Your code.)
2. Add structured output to one endpoint of rag-service with pydantic
   validation + one retry.
