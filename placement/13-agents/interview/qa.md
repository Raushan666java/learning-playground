# AI Agents & LangGraph — Interview Q&A

## Q1: What is an AI agent?
**A**: An AI agent is a system that perceives its environment, reasons about goals, and takes actions autonomously using tools and memory. Unlike a simple LLM call, an agent operates in a loop: perceive inputs, decide what to do, execute actions, and observe results until the task is complete.

## Q2: What is the ReAct pattern in AI agents?
**A**: ReAct (Reasoning + Acting) interleaves reasoning traces with tool calls. The agent thinks step-by-step (e.g., "I need to find the weather"), calls a tool (e.g., `get_weather(city="London")`), observes the result, and continues reasoning until it can answer the user. This outperforms pure chain-of-thought or pure action-only approaches.

## Q3: How does tool calling (function calling) work in LLM agents?
**A**: The LLM outputs a structured JSON (function call) instead of text when it decides to use a tool. Your runtime parses this JSON, executes the tool function, and feeds the result back into the LLM's context window as a tool response message. The LLM then continues reasoning with that information.

```python
tools = [{"type": "function", "function": {"name": "get_weather", "parameters": {"city": "string"}}}]
response = client.chat.completions.create(model="gpt-4", messages=messages, tools=tools)
```

## Q4: What types of memory do agents use?
**A**: Short-term memory holds the current conversation context within the LLM's context window. Long-term memory persists information across sessions using vector DB summaries or key-value stores. Entity memory extracts and stores facts about mentioned entities. Working memory tracks the current plan and intermediate results.

## Q5: How does multi-agent communication work?
**A**: Agents communicate by passing structured messages with role, content, and metadata. In LangGraph, each agent is a node in a state graph, and edges define who can message whom. A supervisor agent or router decides the next speaker based on the current state and task requirements.

## Q6: What is LangGraph and how is it different from LangChain?
**A**: LangGraph models agent workflows as a directed cyclic graph where nodes are functions and edges define control flow. Unlike LangChain's linear chains, LangGraph supports cycles, conditional branching, persistence, and fine-grained state management, making it ideal for complex agent orchestration.

## Q7: How do you handle errors when an agent calls a tool?
**A**: Wrap tool execution in try/catch and return an error message to the LLM as a tool response. The agent can then retry with corrected parameters, ask the user for clarification, or fall back to a default answer. Set a max retry limit to avoid infinite loops and log failures for debugging.

## Q8: What is a supervisor agent?
**A**: A supervisor agent receives outputs from worker agents and decides the next step—assigning a new task, requesting clarification, or producing the final answer. It maintains the high-level plan and delegates specialized subtasks to worker agents with domain-specific tools.

## Q9: How do you implement a human-in-the-loop pattern?
**A**: Before executing critical actions (e.g., sending an email, making a payment), the agent pauses and asks for human approval. In LangGraph, use `interrupt()` to pause the graph, wait for a human response, then `resume()` with the approval or rejection. This is essential for high-stakes workflows.

## Q10: What is a state graph in LangGraph?
**A**: A state graph defines nodes (functions that process state) and edges (transitions between nodes). State is a shared TypedDict that accumulates information as the graph executes. Each node reads and updates state, and conditional edges route execution based on state values.

## Q11: How do you evaluate an AI agent's performance?
**A**: Measure task completion rate, number of tool calls per task (efficiency), latency per step, and robustness to ambiguous inputs. Use trajectory-level evaluation comparing the agent's action sequence to an optimal path. Track cost per task and error recovery rate.

## Q12: What are planning strategies for agents?
**A**: Common strategies: ReAct (interleaved reasoning), Plan-and-Execute (generate full plan upfront, then execute step by step), and tree-of-thought (explore multiple reasoning branches). Plan-and-Execute is better for complex multi-step tasks; ReAct excels at dynamic tasks where each step depends on previous results.

## Q13: What is the orchestrator-worker pattern?
**A**: An orchestrator agent receives the user task, breaks it into subtasks, and dispatches them to specialized worker agents. Each worker has domain-specific tools and prompts. The orchestrator collects results, handles failures, and synthesizes the final answer. This scales better than a single monolithic agent.

## Q14: How do you implement agent memory with a vector store?
**A**: Store conversation summaries and extracted facts in a vector DB (Chroma, Pinecone). On each query, retrieve relevant memories by semantic similarity and inject them into the system prompt. Periodically summarize old conversations to compress memory. Use metadata filters for user-specific or session-specific retrieval.

```python
from langchain.vectorstores import Chroma
vectorstore = Chroma.from_texts([summary], embedding=OpenAIEmbeddings())
relevant = vectorstore.similarity_search(current_query, k=5)
```

## Q15: What is MCP and why does it matter for agents?
**A**: Model Context Protocol (MCP) is a standard interface for connecting LLM agents to external tools and data sources. It defines a client-server protocol where the agent (client) discovers and calls tools exposed by MCP servers. This enables portable, composable tool ecosystems across different agent frameworks.

## Q16: When do agents fail and how do you handle it?
**A**: Agents fail from infinite loops (tool calls with no progress), context window overflow, incorrect tool selection, ambiguous user goals, and cascading errors in multi-agent setups. Mitigations: max iteration limits, progress tracking (detect stuck states), clear tool descriptions, structured output validation, and graceful degradation to human support.

## Q17: What is the agent loop and how does it work?
**A**: The agent loop is the core runtime cycle: (1) observe input/context, (2) reason about what to do next (LLM call), (3) take action (tool call or final response), (4) observe the result, (5) repeat until the task is done or a stopping condition is met. The loop continues until the agent outputs a final answer or hits a max-iteration limit.

## Q18: How do you handle cost and latency in agent systems?
**A**: Each loop iteration costs an LLM API call. Reduce cost by caching tool results, using smaller models for simple decisions, batching parallel tool calls, and setting token budgets. Reduce latency by running independent tool calls concurrently, streaming intermediate results, and pre-computing expensive retrievals.

## Q19: When should you use a state machine instead of an agent?
**A**: Use a state machine when the workflow is deterministic with known branches and no ambiguity (e.g., order processing). Use an agent when the task requires dynamic reasoning, tool selection based on context, or handling unpredictable inputs. Many production systems combine both: a state machine for the outer workflow with an agent node for unstructured subtasks.

## Q20: What prompts work best for agent reasoning?
**A**: System prompts should define the agent's role, available tools with usage examples, output format (structured JSON for tool calls), error handling instructions, and when to stop. Use few-shot examples of the full observe-reason-act cycle. Instruct the agent to explain its reasoning before acting.

## Q21: How do you ensure agent safety and guardrails?
**A**: Implement tool-level permissions (allow only safe operations), input validation (reject obviously harmful requests), output filtering (check generated code before executing), sandboxed execution environments, max budget/cost limits, and human approval gates for irreversible actions. Log all agent decisions for audit.

## Q22: What is RAG in the context of agents?
**A**: RAG gives agents access to external knowledge. The agent decides when to retrieve information based on the current query, constructs a retrieval query, fetches relevant documents from a vector store, and uses the context to answer. This keeps the agent grounded in factual data rather than relying on parametric memory.

## Q23: How do you handle multi-agent task delegation?
**A**: The supervisor evaluates the current task, selects the best-equipped worker agent based on tool availability and domain expertise, and routes the subtask. Workers return structured results. If a worker fails, the supervisor can reassign or escalate. Use structured message schemas to ensure interoperability between agents.

## Q24: What are MCP server tools and how do they relate to LangChain tools?
**A**: MCP servers expose tools (like web search, database queries, file operations) over a standardized protocol. LangChain tools are Python functions wrapped with descriptions. MCP tools are more portable across frameworks and support dynamic tool discovery. You can bridge them: wrap MCP tools as LangChain tools or vice versa.

## Q25: How do you test and debug agent systems?
**A**: Use deterministic test inputs to verify tool selection logic. Mock tool outputs to test reasoning paths without real API calls. Trace the full agent loop with observability tools (LangFuse, LangSmith). Evaluate with golden trajectories (expected action sequences). Test edge cases: empty tool results, contradictory instructions, and tool failures.

---

## Common Mistakes

- Assuming agents are just prompt engineering — agents require runtime tool execution, state management, and error handling loops
- Not setting max iterations — infinite loops burn API credits and hang indefinitely; always cap at 10-20 iterations
- Ignoring tool description quality — vague tool descriptions cause wrong tool selection; write clear descriptions with examples
- Skipping human-in-the-loop for high-stakes actions — agents should never autonomously send emails or make payments without approval
- Putting all logic in one agent — monolithic agents fail at complex tasks; decompose into orchestrator + specialized workers
- Not caching tool results — repeated identical tool calls waste money; cache responses with TTLs
- Forgetting error propagation — tool errors must be caught and returned to the LLM as context, not silently swallowed
- Over-relying on a single LLM for all agent decisions — use small fast models for routing, large models for complex reasoning
- Not tracking agent costs per task — without cost attribution, agents can become unexpectedly expensive at scale
- Testing only happy-path scenarios — agents must be tested with tool failures, ambiguous inputs, and context overflows

---

## Chapter Quiz (5 MCQ)

**Q1: What does the ReAct pattern do?**
A. Only reasons without taking actions
B. Only acts without reasoning
C. Interleaves reasoning traces with tool calls in a loop
D. Runs reasoning and tool calls in parallel without sequencing

**Answer: C**

**Q2: What is the primary advantage of LangGraph over linear LangChain chains?**
A. Faster LLM inference
B. Lower token usage
C. Support for cycles, conditional branching, and persistent state
D. Built-in model training capabilities

**Answer: C**

**Q3: In the orchestrator-worker pattern, what does the supervisor agent do?**
A. Executes all tools directly
B. Delegates subtasks to specialized workers and synthesizes results
C. Only answers user questions without tool use
D. Trains worker agents during execution

**Answer: B**

**Q4: How should an agent handle a tool execution error?**
A. Terminate the entire workflow immediately
B. Retry the same tool call infinitely
C. Return the error to the LLM as context so it can adjust its approach
D. Ignore the error and continue with the next tool call

**Answer: C**

**Q5: What is the agent loop's core cycle?**
A. Train, predict, deploy
B. Observe, reason, act, observe result, repeat
C. Prompt, generate, validate, return
D. Load, infer, cache, serve

**Answer: B**

---

## Next

- [14-fine-tuning/interview/qa.md](../14-fine-tuning/interview/qa.md) — Fine-tuning, LoRA, and PEFT
- [15-eval/interview/qa.md](../15-eval/interview/qa.md) — Evaluation and observability for AI systems
- [16-mlops/interview/qa.md](../16-mlops/interview/qa.md) — MLOps and production deployment
- [12-rag/interview/qa.md](../12-rag/interview/qa.md) — RAG pipelines and retrieval systems
- [17-security/interview/qa.md](../17-security/interview/qa.md) — AI security and guardrails
