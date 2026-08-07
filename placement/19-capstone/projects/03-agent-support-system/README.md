# Capstone 03 - Multi-Agent Support System (ReAct)

A support-system style multi-agent orchestration built with **zero third-party dependencies** (Python stdlib only). It implements the ReAct loop (thought -> action -> observation) with a tool registry, in-memory working memory, guardrails (iteration budget, unknown-tool handling), and full step-by-step trace output.

**Placement value**: agentic AI is the hottest interview topic in AI engineering rounds (OpenAI, Anthropic, AI startups, and increasingly FAANG). This project shows you understand the ReAct loop, tool calling, memory, and safety guardrails from first principles, and that you can implement an agent without LangChain or LangGraph.

---

## Requirements (feature list)

- Tool abstraction: `Tool` (name, description, callable) and `ToolRegistry` (register, lookup, list)
- Three working tools:
  - `calculator` - safe arithmetic evaluation via an AST whitelist (no `eval`)
  - `document_search` - keyword-overlap search over an in-memory document store
  - `weather` - deterministic mock weather lookup for known cities
- ReAct orchestrator `ReactAgent`:
  - Full loop: thought -> action -> observation, with per-step trace printing
  - Working memory: readings, calculator results, and search results persist across steps
  - Guardrails: max iteration budget (default 5) with graceful "Incomplete" termination
  - Graceful failure when a tool is missing from the registry
- CLI demo: four scenarios (multi-step weather + math, document search, direct calculation, unknown tool)
- Unit tests (stdlib `unittest`)

---

## Architecture

```mermaid
flowchart TD
    A["User query"] --> B["ReactAgent orchestrator"]
    B --> C["Plan: decide next action (thought)"]
    C --> D["Tool registry lookup"]
    D --> E["calculator tool"]
    D --> F["document_search tool"]
    D --> G["weather mock tool"]
    E --> H["Observation returned to agent"]
    F --> H
    G --> H
    H --> C
    C --> I["Guardrails: max iterations, unknown tool handling"]
    I --> J["Synthesize final answer"]
    C --> K["Working memory: readings, results"]
    K --> C
    B --> L["Step trace printed to stdout"]
```

The orchestrator owns the loop. Tools are stateless and registered by name; the registry is the single gate every action must pass through, which is exactly where guardrails plug in.

---

## Agent design

| Component | Role in production agents | Stdlib implementation here |
|---|---|---|
| Orchestrator | Decides what to do next, owns the loop | `ReactAgent._plan` (rule-based intent routing) |
| Tool registry | Maps tool names to executable functions | `ToolRegistry` with `get`/`names` |
| Calculator | Deterministic math tool | AST-whitelist evaluator, no `eval` |
| Document search | Retrieval over knowledge base | Keyword overlap over `DOC_STORE` |
| Weather mock | Simulated external API call | Dict lookup with error on unknown city |
| Memory | Persist observations across steps | `state` dict: readings, last result, search result |
| Guardrails | Safety and termination policies | Max iterations, unknown-tool detection |
| Trace | Observability for debugging | Per-step thought/action/observation printout |

---

## The ReAct loop

ReAct (Reasoning + Acting) alternates between two phases until the answer is ready:

```
1. Thought   - decide what to do next based on the query and memory
2. Action    - call a tool through the registry (or finish)
3. Observation - read the tool result into memory
4. Repeat    - until a finish action or the iteration budget runs out
```

Demo trace (first scenario):

```
Query: What is the weather in Paris and Tokyo, and what is the sum of both temperatures?
  Step 1 [tool]
    Thought: The query asks for weather; fetch it for Paris.
    Action:  weather(city='paris')
    Observation: 21.5
  Step 2 [tool]
    Thought: The query asks for weather; fetch it for Tokyo.
    Action:  weather(city='tokyo')
    Observation: 28.3
  Step 3 [tool]
    Thought: All readings collected; compute the result with the calculator.
    Action:  calculator(expression='21.5 + 28.3')
    Observation: 49.8
  Step 4 [finish]
    Observation: Final answer: the computed result is 49.8.
```

This is the same shape as a production LLM agent; here the planner is a deterministic rule set so the loop is fully reproducible and testable.

---

## How to run

Requirements: Python 3.9+ only. No `pip install` needed.

```bash
# Run the CLI demo (4 scenarios, prints full traces)
python code/react_agent.py

# Solve your own problem
python code/react_agent.py --query "What is the weather in Delhi and Sydney, and what is the difference?"

# Change the iteration budget
python code/react_agent.py --query "Calculate 7 * 9" --max-iterations 3
```

---

## How to test

```bash
# From the project root
python -m unittest discover -s tests -v
```

The suite covers: calculator math (precedence, division, power, modulo, invalid input, code-execution rejection), registry lookup semantics, document search relevance, weather mock errors, the full multi-step loop (exact trace ordering), direct calculation, search-backed answers, graceful unknown-tool failure, and loop termination at the iteration budget.

---

## Interview talking points

**ReAct loop**
- ReAct interleaves reasoning and acting, which beats pure chain-of-thought on tasks that need external information. The key insight: each tool observation becomes context for the next thought.
- Loop termination is a correctness requirement, not an optimization. Production agents budget steps, tokens, and wall-clock time, then fail gracefully (return what they have, flag incomplete).
- A planner can be an LLM prompt or a deterministic rule set. Deterministic planners are testable and cheap; LLM planners are flexible. Hybrids (rules for routing, LLM for free-form reasoning) are common.

**Tool calling**
- The tool registry is the security boundary: every action resolves through it, so unregistered tools are rejected before any code runs.
- Never `eval` untrusted expressions. The AST whitelist here (only numbers, arithmetic operators, unary sign) is a mini case study in safe code execution. Mention allowlisting vs denylisting.
- Tools should validate inputs, return plain serializable strings (observations), and raise `ValueError` for bad input instead of crashing the loop.

**Memory**
- Working memory holds observations for the current task (readings, results); long-term memory persists facts across sessions (a vector DB or key-value store).
- Memory limits matter: context windows fill up, so production agents summarize or evict old observations.

**Safety**
- Guardrails = iteration budget + tool allowlist + input validation + output checks. In production add permission scoping per tool, rate limits, and human-in-the-loop approval for destructive actions.
- Graceful failure beats silent wrong answers: an agent that says "tool 'email' is not registered" is debugged in minutes; one that fabricates a result is not.

**Why this matters in interviews**
AI engineering interviews increasingly contain an agent-design round: "design a customer support bot that can check orders, refund, and escalate". The scoring rubric is exactly this project's component list: orchestrator, tools, registry, memory, guardrails, traceability. If you can draw the ReAct loop, explain where the registry gates security, and describe graceful degradation on missing tools, you have the skeleton of a strong answer. Having a working stdlib implementation to walk through is a differentiator.

---

## Extension ideas

- Add a `_plan` upgrade to call tools in parallel when observations are independent
- Persist memory across `run()` calls (session memory)
- Add a rate limiter and permission flags to `Tool`
- Implement an LLM-backed planner behind the same `_plan` interface (see module 22 Advanced AI Agents)
- Add a `history` tool so the agent can read its own previous trace
- Ship a second agent type (planner + executor pattern) and compare traces
