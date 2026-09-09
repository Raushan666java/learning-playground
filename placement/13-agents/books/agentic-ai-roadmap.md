# Agentic AI -- End-to-End Roadmap (for Raushan)

Built on top of what you already have: FastAPI, ChromaDB/RAG, n8n, MCP exposure, Laravel production experience. Goal: go from "I understand RAG" to "I can design, build, and ship multi-tool autonomous agents" in ~6-8 weeks of focused evening work.

---

## Phase 0: Mental Model (Day 1-2, no code)

Before touching frameworks, get these concepts rock-solid -- everything else is just implementation detail on top of these.

- **Agent = LLM + Tools + Loop + Memory.** That's it. Frameworks (LangGraph, CrewAI, AutoGen) are just opinionated ways of wiring these four things.
- **The loop is the whole trick.** A plain LLM call: prompt in, text out, done. An agent: prompt in -> LLM decides "do I need a tool?" -> if yes, call tool -> feed result back to LLM -> repeat -> LLM decides "am I done?" -> final answer out.
- **Autonomy is a spectrum, not binary.** Fully scripted (fixed pipeline, e.g. your n8n flows) -> tool-augmented single-turn -> ReAct loop (multi-turn reasoning) -> planning agent (writes its own multi-step plan) -> multi-agent (agents delegate to other agents). You choose the level based on task complexity -- more autonomy = more capability but less predictability and higher cost.
- **Key failure modes to know upfront:** infinite loops (agent keeps calling tools without converging), hallucinated tool calls (wrong params), context window bloat (every tool result gets added to history), and cost explosion (each loop iteration = another LLM call).

**Resources:** Anthropic's "Building Effective Agents" blog post, and the ReAct paper (Yao et al., 2022) -- read the abstract + diagrams, skip the math.

---

## Phase 1: Tool Calling From Scratch (Days 3-5)

Do this with raw Python + the Anthropic API. No framework. This is the single most important phase -- skipping it means you'll never understand what LangGraph is doing under the hood.

**Build:** A single-tool agent -- e.g., a `get_weather(city)` function the model can call.

What to actually learn hands-on:
1. How to define a tool schema (name, description, JSON schema for inputs) and pass it to the API's `tools` parameter.
2. How the model's response comes back as a `tool_use` content block instead of plain text.
3. How you execute the function yourself (the API never runs code -- you do), then send the result back as a `tool_result` message.
4. How the conversation history grows with each round trip -- this is the "memory" of the loop.

**Milestone:** An agent that can answer "what's the weather in Patna, and should I carry an umbrella" using a real tool call, with you manually printing out each step of the loop so you can see the reasoning happen.

---

## Phase 2: ReAct Loop, Multi-Tool (Days 6-9)

Extend Phase 1 to 3-4 tools and a proper loop with a stopping condition.

**Build:** An agent with tools like: `search_web`, `calculate`, `query_database` (hit one of your existing Laravel/MySQL APIs), `send_notification`.

Learn:
- **Multi-step reasoning** -- model chains 2-3 tool calls before answering (e.g., "search for X, then calculate Y from the result, then save it").
- **The stopping condition** -- how you detect "no more tool_use blocks = final answer" vs. "still reasoning."
- **Max iteration guard** -- always cap loop iterations (e.g., 10) so a confused agent doesn't burn tokens forever.
- **Error handling in the loop** -- what happens when a tool call fails; feed the error back to the model so it can retry differently instead of crashing.

**Milestone:** An agent that, given "check if order #4521 is overdue and notify the customer if so," autonomously queries your DB, reasons about the date, and calls a notification tool -- no framework, just your own loop code (~150 lines of Python).

This is the phase most people skip by jumping straight to LangChain -- don't skip it. Once you've built this by hand, LangGraph will feel like syntactic sugar, not magic.

---

## Phase 3: LangGraph (Days 10-16)

You already have exposure -- go deep here since it's the most production-relevant framework right now.

Core concepts to master:
- **State graphs** -- nodes (functions/LLM calls) and edges (control flow) instead of a linear loop.
- **Conditional edges** -- routing logic ("if the agent needs a tool, go to tool node; else go to end").
- **Checkpointing/persistence** -- saving agent state so a conversation can pause and resume (critical for anything long-running or human-in-the-loop).
- **Human-in-the-loop nodes** -- interrupt the graph, wait for approval, then resume. Very relevant for anything touching money/production data (e.g., an agent that drafts a refund but a human approves it).
- **Subgraphs** -- composing smaller graphs into bigger ones (this is how multi-agent systems get built in LangGraph).

**Build:** Rebuild your Phase 2 agent in LangGraph, then extend it with a human-approval step before any "write" action (e.g., before it actually sends the customer notification, a human clicks approve).

**Milestone:** A LangGraph agent with persistence (can be paused/resumed across sessions using a checkpointer, e.g. SQLite or Postgres) -- genuinely useful skill for anything you'd deploy on your Hetzner VPS.

---

## Phase 4: Agentic RAG (Days 17-21)

This is where your ChromaDB experience compounds directly. Regular RAG = fixed retrieve-then-generate. Agentic RAG = the agent *decides* whether/when/what to retrieve, and can iterate if the first retrieval is bad.

Learn and build:
- **Query rewriting** -- agent reformulates the user's question before searching (better recall).
- **Retrieval-as-a-tool** -- instead of always retrieving, the agent decides *if* retrieval is needed at all (skip it for small talk).
- **Self-correction loop** -- agent evaluates whether retrieved chunks actually answer the question; if not, it rewrites the query and searches again (up to N times).
- **Multi-source retrieval** -- agent chooses between multiple knowledge bases/tools (e.g., "is this a pricing question -> search ChromaDB docs, or an order status question -> query the Laravel API").

**Milestone:** Upgrade your existing ChromaDB/FastAPI memory server into an agentic RAG service -- a real, resume-worthy upgrade to something you've already built.

---

## Phase 5: Multi-Agent Systems (Days 22-28)

Understand the landscape, build one real example.

- **Patterns:** Supervisor/orchestrator (one agent delegates to specialist sub-agents), pipeline (agents in sequence, each doing one job), debate/critique (two agents check each other's work).
- **Frameworks to survey (comparison, not deep mastery):** CrewAI (role-based, easiest to start), AutoGen (Microsoft, conversation-driven), LangGraph subgraphs (what you already know -- often the better production choice since it's the same mental model as Phase 3).
- **When multi-agent is actually worth it vs. overkill:** most tasks don't need it -- a single well-designed agent with good tools beats a chaotic 5-agent system. Multi-agent earns its complexity when sub-tasks genuinely need different context/tools/personas (e.g., a "researcher" agent + a "writer" agent + a "fact-checker" agent).

**Build:** A 2-3 agent supervisor system relevant to your work -- e.g., for ApexERP: a "support triage" agent that classifies the query, hands off to either a "billing agent" (queries payment DB) or a "technical agent" (searches docs via RAG), then a final agent formats the response.

---

## Phase 6: MCP -- Model Context Protocol (Days 29-33)

You're already touching this -- go deep since it's becoming the standard for tool interoperability across agent systems (this exact chat interface uses it).

- **Why MCP exists:** before MCP, every agent framework had its own way of defining tools -- no interoperability. MCP standardizes "here's a server, here's what tools/resources it exposes," so any MCP-compatible client (Claude, other agents) can use it without custom glue code.
- **Build an MCP server** exposing 2-3 tools from one of your existing systems (e.g., expose ApexERP order-lookup as an MCP tool).
- **Connect it to a client** (Claude Desktop, or your own LangGraph agent via an MCP client library) and verify an agent can discover and call your tools without you hardcoding the integration.

**Milestone:** A working MCP server for one of your production systems -- directly demonstrates "I can make my company's systems agent-accessible," which is exactly what AI Automation Engineer job descriptions ask for.

---

## Phase 7: Production Concerns (Days 34-38)

The part that separates a demo from something you'd actually ship -- and the part interviewers probe hardest.

- **Observability/tracing** -- log every tool call, every LLM decision, every loop iteration (LangSmith, or your own logging into Postgres). Without this, debugging a misbehaving agent is nearly impossible.
- **Cost control** -- token usage per loop iteration adds up fast; set hard iteration caps, use cheaper/faster models for routing decisions and reserve the expensive model for final reasoning.
- **Guardrails** -- validate tool inputs before execution (never let the LLM directly run raw SQL or shell commands without a validation layer), rate-limit destructive actions, require human approval for anything irreversible (payments, deletions, external emails).
- **Evaluation** -- build a small test set of realistic tasks and check whether the agent completes them correctly across framework/prompt changes, instead of eyeballing outputs.
- **Deployment** -- wrap the agent in FastAPI (you already know this), deploy on your Hetzner VPS behind the Cloudflare Tunnel you've already set up, expose it via n8n or a webhook for real workflows.

---

## Phase 8: Capstone Project (Week 6-8)

Pick ONE and build it fully, end to end, deployed:

1. **ApexERP Support Agent** -- triages incoming queries, uses agentic RAG over your docs, checks order/payment status via MCP-exposed Laravel APIs, drafts responses, requires human approval before sending. (Strongest portfolio piece -- ties Laravel + AI directly, matches your "AI Automation Engineer" positioning exactly.)
2. **Purvanchal Flow Studio Agent Upgrade** -- turn your Bhojpuri content pipeline from a fixed n8n flow into an agent that decides content angles, checks trending topics, and self-corrects if generated content fails quality checks.
3. **GATE/Interview Prep Agent** -- an agent that quizzes you, tracks weak topics in a DB, and adaptively generates harder questions in weak areas using your existing question bank as a RAG source.

Whichever you pick: document it properly (architecture diagram, README, a short case study write-up like the ones you've done before) -- this becomes a direct resume/portfolio artifact, not just a learning exercise.

---

## Agent Architecture Deep-Dive

### The Tool-Calling Loop (Pseudocode)

```
function agent_run(user_message, tools, max_iterations=10):
    history = [system_prompt, user_message]

    for i in range(max_iterations):
        response = llm_call(history, tools=tools)

        if response contains no tool_use blocks:
            return response.text   # final answer -- loop done

        for tool_call in response.tool_use_blocks:
            result = execute_tool(tool_call.name, tool_call.arguments)
            history.append(tool_call)
            history.append(tool_result(result))

    return "Error: agent exceeded max iterations without converging"
```

The critical insight: the LLM never directly executes code. It generates structured JSON describing which tool to call with what arguments. You (the host application) are responsible for executing the function and returning the result. The LLM sees the result as a new message and decides what to do next.

### Python Skeleton: Tool Calling Loop from Scratch

```python
import anthropic
import json

client = anthropic.Anthropic()

# --- Step 1: Define tools ---
tools = [
    {
        "name": "get_weather",
        "description": "Get current weather for a city",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "City name"}
            },
            "required": ["city"]
        }
    },
    {
        "name": "search_docs",
        "description": "Search internal knowledge base",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query"}
            },
            "required": ["query"]
        }
    }
]

# --- Step 2: Tool implementations ---
def get_weather(city: str) -> str:
    # In production, call a real weather API
    return json.dumps({"temp": "28C", "condition": "sunny", "city": city})

def search_docs(query: str) -> str:
    # In production, hit your ChromaDB/RAG endpoint
    return json.dumps({"results": [f"Doc matching '{query}': ..."]})

TOOL_MAP = {"get_weather": get_weather, "search_docs": search_docs}

# --- Step 3: The loop ---
def agent_run(user_message: str, max_iterations: int = 10):
    history = [
        {"role": "user", "content": user_message}
    ]

    for iteration in range(max_iterations):
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            tools=tools,
            messages=history
        )

        # Check if LLM is done (no tool calls)
        tool_calls = [block for block in response.content
                      if block.type == "tool_use"]

        if not tool_calls:
            # Final answer
            text_blocks = [b.text for b in response.content if b.type == "text"]
            print(f"Agent finished after {iteration + 1} iterations")
            return " ".join(text_blocks)

        # Process tool calls
        history.append({"role": "assistant", "content": response.content})

        tool_results = []
        for tc in tool_calls:
            print(f"  [Iter {iteration+1}] Calling tool: {tc.name}({tc.input})")
            result = TOOL_MAP[tc.name](**tc.input)
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tc.id,
                "content": result
            })

        history.append({"role": "user", "content": tool_results})

    return "Error: max iterations exceeded"

# --- Run it ---
if __name__ == "__main__":
    answer = agent_run("What's the weather in Patna and should I carry an umbrella?")
    print(f"\nFinal answer: {answer}")
```

This ~80-line script is the foundation of every agent framework. LangGraph wraps this loop in a state graph. CrewAI wraps it in role-based agents. AutoGen wraps it in multi-agent conversations. But underneath, they all do this.

### Key Decisions in the Loop

| Decision | Options | Recommendation |
|----------|---------|----------------|
| Max iterations | 5, 10, 20 | 10 for most tasks; increase only if you have evidence the task needs it |
| LLM model | GPT-4, Claude Sonnet, Haiku | Use fast/cheap for routing, expensive for final reasoning |
| Tool error handling | Crash, retry, feed error to LLM | Feed error back -- LLM can often self-correct |
| History management | Full history, sliding window, summary | Sliding window of last 10 messages + system prompt |
| Parallel tool calls | Sequential, parallel | Parallel when tools are independent (saves latency) |

---

## Deliverables and Verification for Each Phase

### Phase 0 -- Mental Model
- [ ] Can draw the agent loop from memory on a whiteboard
- [ ] Can explain the difference between a chatbot, a tool-augmented LLM, and an agent
- [ ] Can name 3 failure modes of agents and how to mitigate each
- **Verify:** Explain the agent loop to someone non-technical in under 2 minutes

### Phase 1 -- Tool Calling from Scratch
- [ ] Working single-tool agent (weather, search, or any simple API)
- [ ] Code that prints each step of the loop (tool call, result, next LLM call)
- [ ] Understanding of the `tool_use` / `tool_result` message format
- **Mini-project:** Add a second tool (calculator) and have the agent chain: "What is 15% tip on a $85 dinner in Mumbai? Also check if I need an umbrella there."
- **Verify:** Can explain what happens at each API call without looking at code

### Phase 2 -- ReAct Loop
- [ ] Agent with 3-4 tools that chains 2-3 tool calls in one run
- [ ] Max iteration guard that prevents infinite loops
- [ ] Error handling that feeds tool failures back to the LLM
- **Mini-project:** Build an agent that queries your Laravel order API, checks if an order is overdue, and drafts a customer notification. Log every loop iteration to a file.
- **Verify:** Run the agent 10 times with different inputs; it should never crash or loop forever

### Phase 3 -- LangGraph
- [ ] State graph with conditional edges (tool node vs. end node)
- [ ] Checkpointer that persists state across sessions (SQLite or Postgres)
- [ ] Human-in-the-loop node that pauses for approval before write actions
- **Mini-project:** Rebuild Phase 2 agent in LangGraph. Add a human-approval step before the notification is sent. Verify you can pause the conversation, shut down the process, and resume later.
- **Verify:** Can explain state graphs, conditional edges, and checkpointing without referencing docs

### Phase 4 -- Agentic RAG
- [ ] Query rewriting before retrieval
- [ ] Self-correction loop (retrieval quality check, re-search if poor)
- [ ] Multi-source routing (different knowledge bases for different question types)
- **Mini-project:** Upgrade your ChromaDB/FastAPI memory server with agentic retrieval. The agent should decide whether to search docs, query the memory store, or respond from its own knowledge.
- **Verify:** Test with 20 questions spanning factual, conversational, and ambiguous -- the agent should route correctly

### Phase 5 -- Multi-Agent
- [ ] Supervisor agent that classifies and delegates to 2 specialist agents
- [ ] Specialist agents with different tools and prompts
- [ ] Final aggregation agent that formats the response
- **Mini-project:** Build a support triage system: classifier agent -> billing agent or technical agent -> response formatter. Log which agent handled which query.
- **Verify:** Can explain when multi-agent is warranted vs. over-engineering

### Phase 6 -- MCP
- [ ] MCP server exposing 2-3 tools from an existing system
- [ ] MCP client (Claude Desktop or your own agent) that discovers and calls those tools
- [ ] Understanding of MCP vs. function calling vs. tool definitions
- **Mini-project:** Expose an ApexERP API endpoint as an MCP tool. Connect it to Claude Desktop and verify the agent can use it.
- **Verify:** Can explain MCP's value proposition vs. direct API integration

### Phase 7 -- Production
- [ ] Observability: every tool call and LLM decision logged with timestamps
- [ ] Cost control: iteration cap, model selection based on task complexity
- [ ] Guardrails: input validation, rate limiting, human approval for destructive actions
- [ ] Evaluation: test suite of 20+ tasks with pass/fail criteria
- [ ] Deployment: FastAPI wrapper on Hetzner behind Cloudflare Tunnel
- **Verify:** Can walk through the production checklist for deploying an agent

---

## Interview and Portfolio Tie-in

### How to Talk About Agents in Interviews

**Opening framing (30 seconds):**
"I've built autonomous agents that use LLMs to reason, call tools, and iterate on their own. The core architecture is a tool-calling loop where the LLM decides what to do next, executes tools via structured JSON, and feeds results back until the task is complete. I built this from scratch before using frameworks, so I understand the internals."

**When they ask "tell me about a project":**
Structure your answer around the loop, not the framework:
1. "I built an X that needed to do Y, Z, and W."
2. "The agent loop handled tool selection, error recovery, and iteration control."
3. "I hit this challenge (infinite loops, context bloat, cost), and solved it by (specific solution)."
4. "The result was (measurable outcome)."

**Resume bullets (strongest to weakest):**
- "Designed and deployed an autonomous agent system that [specific outcome] using LangGraph, tool-calling loops, and MCP-exposed APIs"
- "Built a self-correcting RAG agent that evaluates retrieval quality and rewrites queries, improving answer accuracy by X%"
- "Implemented human-in-the-loop approval for agent actions touching production data, reducing error rate by X%"
- "Created an MCP server exposing [system] tools to any compatible agent, enabling cross-platform tool interoperability"
- "Built multi-agent supervisor architecture for [task], with specialist agents handling [subtask A] and [subtask B]"

**Portfolio artifact (the capstone):**
Your ApexERP Support Agent is the strongest piece because it is:
1. Production-deployed (not a notebook demo)
2. Tied to a real business (not a toy problem)
3. Uses multiple agent concepts (RAG, tool calling, human approval, MCP)
4. Measurable (response time, accuracy, cost)

### Common Interview Questions About Agents

1. "How do you prevent an agent from running forever?" -> Max iteration cap, timeout per iteration, convergence detection (same tool call twice = stop).
2. "How do you handle tool failures?" -> Feed the error back to the LLM as a tool_result with an error message. The LLM can usually retry with different parameters or take a different path.
3. "How do you control cost?" -> Model routing (cheap model for simple decisions, expensive for complex reasoning), iteration caps, context window management (sliding window, summarization), caching frequent tool results.
4. "What is the difference between an agent and a chain?" -> A chain is a fixed sequence of steps. An agent dynamically decides which steps to take based on intermediate results.
5. "When would you not use an agent?" -> When the task is deterministic and well-defined (use a pipeline), when latency is critical (agents are slow due to multiple LLM calls), when cost is a hard constraint.

---

## Common Failure Modes and Debugging

### Infinite Loop
**Symptom:** Agent keeps calling the same tool or cycling between tools without producing a final answer.
**Cause:** The LLM does not recognize that the task is complete, or the tool result does not satisfy the LLM's internal plan.
**Fix:** Set `max_iterations=10`. Add a convergence check: if the same tool is called with the same arguments twice, force-stop. Log every iteration to identify the cycle.

### Hallucinated Tool Calls
**Symptom:** LLM calls a tool with invalid arguments (wrong type, non-existent values, fabricated entity IDs).
**Cause:** The tool schema is ambiguous, or the LLM is guessing because it lacks context.
**Fix:** Make tool descriptions extremely specific. Add input validation in your tool implementation (return a clear error message, not a crash). Include examples in the tool description.

### Context Bloat
**Symptom:** Agent works for 3-4 iterations then slows down, gives worse answers, or hits token limits.
**Cause:** Every tool result gets appended to the conversation history. After 5 tool calls, the context is 50% tool results.
**Fix:** Use a sliding window (keep system prompt + last N messages). Summarize old tool results into a compact format. For long-running agents, maintain a separate "scratchpad" (a summary variable) instead of stuffing everything into the message history.

### Cost Explosion
**Symptom:** A single user query costs $0.50+ in API calls.
**Cause:** Too many iterations, using the expensive model for every call, large context windows.
**Fix:** Route simple decisions to a cheap model (Haiku/GPT-4o-mini). Cache tool results. Set hard token limits per iteration. Monitor cost per query in production.

### Tool Poisoning / Prompt Injection
**Symptom:** User input tricks the agent into calling tools with malicious arguments.
**Cause:** The agent does not sanitize user input before passing it to tool parameters.
**Fix:** Never pass raw user input directly to tool arguments. Validate and sanitize all inputs. Use structured schemas that constrain valid values.

### Stale Context
**Symptom:** Agent makes decisions based on outdated information from earlier in the conversation.
**Cause:** The agent remembers a tool result from iteration 1 but the underlying data changed by iteration 5.
**Fix:** For time-sensitive data, re-fetch in later iterations. Add timestamps to tool results. If the agent's task is long-running, periodically refresh critical context.

---

## Framework Comparison

### LangGraph vs CrewAI vs AutoGen vs OpenAI Agents SDK

| Feature | LangGraph | CrewAI | AutoGen | OpenAI Agents SDK |
|---------|-----------|--------|---------|-------------------|
| **Mental model** | State graph (nodes + edges) | Role-based crews | Multi-agent conversations | Agent-as-function |
| **Learning curve** | Medium-high | Low | Medium | Low-medium |
| **Production readiness** | High (checkpointing, persistence) | Medium | Medium | Low (newer) |
| **Multi-agent** | Via subgraphs | Native (crew = group of agents) | Native (agent groups) | Via handoffs |
| **Human-in-the-loop** | First-class support | Limited | Via conversation patterns | Via guardrails |
| **Tool definition** | Function-based | Decorator-based | Function-based | Decorator-based |
| **State management** | Explicit (TypedDict) | Implicit (task context) | Implicit (chat history) | Minimal |
| **Checkpointing** | Built-in (SQLite, Postgres) | No native support | No native support | No native support |
| **LangSmith integration** | Excellent | Via LangChain | Limited | No |
| **Best for** | Complex, production agents | Quick prototypes, role-based tasks | Research, conversation-heavy agents | Simple OpenAI-based agents |

### Decision Guide

**Use LangGraph when:**
- Building production agents that need persistence and human approval
- The agent logic has complex branching (conditional routing)
- You need observability (LangSmith tracing)
- You want fine-grained control over the agent loop

**Use CrewAI when:**
- You want the fastest path from idea to working prototype
- The task maps naturally to roles (researcher, writer, reviewer)
- You are building internal tools, not customer-facing production systems
- You value simplicity over control

**Use AutoGen when:**
- The task benefits from multi-agent conversation (debate, critique, iteration)
- You are doing research or experimentation
- The agents need to have back-and-forth dialogue, not just delegate

**Use OpenAI Agents SDK when:**
- You are committed to the OpenAI ecosystem
- The agent is relatively simple (single agent, few tools)
- You want minimal boilerplate

**My recommendation for your roadmap:** Master LangGraph (Phase 3) as your primary tool. Survey CrewAI and AutoGen to understand the landscape (Phase 5). Use MCP (Phase 6) for tool interoperability regardless of framework.

---

## Suggested Weekly Pace

| Week | Focus |
|---|---|
| 1 | Phase 0-2: mental model, hand-built tool loop |
| 2 | Phase 3: LangGraph deep dive |
| 3 | Phase 4: Agentic RAG (upgrade your ChromaDB server) |
| 4 | Phase 5: Multi-agent system |
| 5 | Phase 6: MCP server |
| 6-8 | Phase 7-8: production hardening + capstone |

## Core Resources
- Anthropic: "Building Effective Agents" (blog) -- the best short conceptual read
- LangGraph official docs + tutorials (you're already circling this)
- ReAct paper (Yao et al.) -- skim for the loop pattern
- MCP spec docs (modelcontextprotocol.io)
- Anthropic Cookbook (GitHub) -- real code examples for tool use, agents, MCP

---

## Next 30-Day Plan

**Days 1-2:** Read Anthropic's "Building Effective Agents" and the ReAct paper abstract. Draw the agent loop from memory. Write down 3 failure modes and their mitigations.

**Days 3-5:** Build the single-tool weather agent from scratch. Print every loop iteration. Add a second tool. Verify the agent chains tool calls.

**Days 6-9:** Extend to 3-4 tools. Implement max iteration guard and error handling. Build the order-check-and-notify agent. Log everything to a file.

**Days 10-16:** Rebuild in LangGraph. Implement state graph with conditional edges. Add checkpointing (SQLite). Add human-in-the-loop approval node.

**Days 17-21:** Upgrade your ChromaDB/FastAPI server with agentic RAG. Add query rewriting, self-correction loop, multi-source routing. Test with 20+ queries.

**Days 22-28:** Build the 2-3 agent supervisor system. Survey CrewAI and AutoGen (1 day each, build a small demo). Compare with LangGraph.

**Days 29-33:** Build an MCP server for ApexERP. Connect to Claude Desktop. Verify tool discovery and execution.

**Days 34-38:** Production hardening: add logging, cost controls, guardrails, evaluation suite. Deploy on Hetzner.

**Days 39-56:** Capstone project: ApexERP Support Agent, fully deployed and documented.

---

## Glossary

| Term | Definition |
|------|-----------|
| **Agent** | An LLM-based system that can reason, call tools, and iterate autonomously to complete a task |
| **Tool** | A function the agent can call (e.g., search, API call, database query) with structured JSON input/output |
| **ReAct** | Reasoning + Acting pattern: the LLM thinks step-by-step, decides which tool to call, observes the result, and repeats |
| **State graph** | LangGraph's representation of an agent as nodes (functions) and edges (control flow) |
| **Checkpointing** | Saving agent state to disk/database so a conversation can be paused and resumed |
| **Human-in-the-loop** | Pausing agent execution to get human approval before proceeding (e.g., before sending an email) |
| **MCP** | Model Context Protocol -- a standard for exposing tools/resources so any compatible agent can use them |
| **SUTVA** | Stable Unit Treatment Value Assumption -- one user's treatment does not affect another's outcome |
| **Context bloat** | When the conversation history grows too large, consuming tokens and degrading performance |
| **Agentic RAG** | RAG where the agent decides whether/when/what to retrieve, rather than always retrieving |
| **Supervisor pattern** | One agent (supervisor) classifies tasks and delegates to specialist sub-agents |
| **Hallucination** | The LLM generates plausible-sounding but factually incorrect content, including fabricated tool arguments |
| **Token** | The unit of text processing in LLMs; roughly 4 characters per token for English text |

---

## Common Mistakes

1. **Skipping Phase 1-2 and jumping to LangGraph.** Without understanding the raw loop, you cannot debug framework issues. The 3-5 days spent building from scratch pays for itself immediately.

2. **Not capping iterations.** Every agent needs a max iteration guard. Without it, a confused agent burns tokens indefinitely. Always set `max_iterations` and log a warning when hit.

3. **Storing everything in message history.** After 10 tool calls, the context is bloated. Use a sliding window, summary variable, or structured scratchpad instead.

4. **Using the expensive model for every call.** Route simple decisions (classify intent, decide which tool to call) to a cheap/fast model. Reserve the expensive model for complex reasoning and final answer generation.

5. **Not validating tool inputs.** Never trust the LLM's tool arguments blindly. Validate types, ranges, and existence of referenced entities before executing.

6. **Ignoring cost.** A single agent run with 10 iterations at $0.03/iteration = $0.30 per query. At 1000 queries/day, that is $300/day. Monitor cost from day one.

7. **Building multi-agent when single-agent suffices.** Most tasks do not need multiple agents. A single well-designed agent with good tools beats a complex multi-agent system in reliability, cost, and maintainability.

8. **Not having a test set.** "It works on my test input" is not evaluation. Build a set of 20+ realistic tasks and run them automatically after every prompt/framework change.

9. **Ignoring error handling.** Tool calls will fail (API timeouts, invalid inputs, network errors). Feed errors back to the LLM -- it can often self-correct. Do not crash.

10. **Deploying without observability.** You cannot improve what you cannot measure. Log every tool call, every LLM decision, every iteration. Use LangSmith or your own structured logging.

---

## Summary

This roadmap takes you from understanding RAG to building, deploying, and shipping autonomous agents in 6-8 weeks. The critical path: build the tool-calling loop from scratch (Phase 1-2), master LangGraph for production (Phase 3), upgrade your RAG to agentic (Phase 4), and deploy a real capstone project (Phase 8). Every phase builds on the previous one, and every deliverable is a portfolio artifact you can show in interviews. The key differentiator is understanding the loop -- once you see that all agent frameworks are just opinionated wrappers around the same LLM + Tools + Loop + Memory pattern, you can evaluate, debug, and build with any of them.
