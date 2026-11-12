# The Agent Loop — built without a framework

**Goal:** understand exactly what an "AI agent" is, by writing one in ~200 lines.
**Time:** 2 evenings.
**Prerequisite:** Python. Nothing else. No API key, no framework, no account.

---

## 1. Run it first

```powershell
cd 09-projects/tool-loop
python demo.py
python -m pytest test_agent.py -q
```

You should get four scenarios printed and `15 passed`.

The demo uses a **scripted model**, so it runs offline and costs nothing. Every
step you see is real: the same loop you would run against GPT or Claude, with the
model replaced by a list of canned replies.

---

## 2. What an "agent" actually is

An agent is a **loop around a model that can ask for tools**.

```
messages = [system, user]

repeat up to N times:
    reply = model(messages, tool_schemas)

    if reply has no tool_calls:
        return reply.content          <-- done

    for each tool_call:
        result = run_tool(call)
        messages.append(tool result)  <-- feed the answer back
```

That is it. Everything marketed as an "agent framework" — LangChain, LlamaIndex,
CrewAI, AutoGen — is this loop plus prompts, retries, and plumbing. Learn the loop
and the frameworks become readable. Learn the framework first and the loop stays
magic.

```python
# agent.py, the essential four lines
reply = self.llm.complete(messages, self.registry.schemas())
if not reply.tool_calls:
    return reply.content
messages.append(...)  # tool result
```

---

## 3. The four files

| File | Responsibility | The rule it enforces |
|---|---|---|
| `llm.py` | Talk to a model | The model is **stateless**. You resend the whole conversation every call |
| `tools.py` | Define and execute tools | The model **requests**; code **decides** |
| `agent.py` | The loop and its limits | Every loop needs a stop condition |
| `test_agent.py` | Prove it works | Scripted model, deterministic tests, zero cost |

Notice there is no "memory" file. Memory is the `messages` list. There is no
"planner" file. Planning is the model choosing which tool to call next.

---

## 4. The five failure modes, and where each is handled

| Failure | What it looks like | Where it is handled |
|---|---|---|
| Model hallucinates a tool | calls `delete_customer` | `ToolRegistry.call` returns `unknown tool` + the valid list |
| Model sends bad arguments | `ordr_id` instead of `order_id` | `TypeError` caught, returned as an error message |
| A tool crashes | `ZeroDivisionError` | Caught, returned as data; the loop survives |
| Model loops forever | same tool 40 times | `max_steps` |
| Cost runs away | long context, many calls | `max_tokens` budget, checked before each call |
| Model bypasses a business rule | "refund 1,200" | **Code**, not the prompt: `AUTO_REFUND_LIMIT` |

The last row is the one people get wrong. Put the rule in the prompt and a
clever prompt can talk it out of the rule. Put it in `request_refund` and the
model cannot reach the money. **Guardrails are code. Prompts are suggestions.**

---

## 5. Why tools return JSON strings

Every tool result is serialised before it goes back to the model. Three reasons:

1. The model reads **text**, so the result must be text.
2. An error must look like data (`{"error": ...}`) rather than an exception, so the
   model can react: apologise, try another tool, or ask the user.
3. It forces you to keep tool outputs small. A tool that dumps 10,000 rows will
   blow the context window and the budget.

---

## 6. Swapping in a real model

```python
from llm import OpenAILLM
from agent import Agent
from tools import default_registry

agent = Agent(llm=OpenAILLM(model="gpt-4.1-mini"), registry=default_registry())
result = agent.run("Where is order A1003?")
print(agent.trace(result))
```

```powershell
pip install openai
$env:OPENAI_API_KEY = "sk-..."
python -c "from demo import scenario_1_status; scenario_1_status()"
```

Nothing else changes. That is the test of a good abstraction: one object swapped,
zero changes to the loop.

---

## 7. What this teaches that a tutorial does not

- **The model is not the system.** The system is the loop, the tools, and the limits.
- **Tools are an attack surface.** Every tool you expose is a capability you grant
  to something that cannot be trusted. Name them narrowly, validate arguments,
  and never expose "run SQL" or "call this URL".
- **Errors are conversation.** Returning an error to the model is usually better
  than raising, because the model can recover.
- **Observability is not optional.** `agent.trace()` exists because when an agent
  gives a wrong answer you need the exact tool calls, not a guess.

---

## 8. Exercises

1. **Add a `create_ticket` tool.** It must reject empty descriptions and return a
   ticket id. Add tests for the happy path and the rejection.
2. **Add per-tool timeouts.** A slow tool should return
   `{"error": "timeout after 2s"}` instead of hanging the loop. Test it with a tool
   that sleeps.
3. **Add an idempotency key.** If the model calls `request_refund` twice with the
   same order, the second call must return the first result rather than refunding
   twice. This is the bug that costs real money in production.

Exercise 3 is the one that separates a demo from a system.

---

## 9. Interview mapping

| Question you will be asked | Answer lives in |
|---|---|
| "How does tool calling work?" | `agent.py`, the loop |
| "How do you stop an agent running away?" | `max_steps`, `max_tokens` |
| "How do you keep an agent from doing something dangerous?" | `request_refund`, the code guardrail |
| "How do you test an agent without spending money?" | `FakeLLM` |
| "How do you debug a wrong answer?" | `agent.trace()` |

---

**Next:** once this is boring, add retrieval. That is `12-rag` — and it is the
same loop with one extra tool called `search_documents`.
