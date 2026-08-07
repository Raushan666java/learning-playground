# Advanced AI Agents Interview Questions

## Q1: What is the Model Context Protocol (MCP)?
**A**: Open standard by Anthropic for connecting LLMs to external tools and data sources. Agents declare capabilities (tools, resources, prompts) and the host routes requests. Provides structured context management instead of dumping everything in the system prompt.

## Q2: How does context engineering differ from prompt engineering?
**A**: Prompt engineering optimizes the text prompt. Context engineering designs the entire information environment: which tools are available, what data is pre-loaded, how memory is structured, and how the agent dynamically fetches relevant context.

## Q3: How do you evaluate multi-step agent performance?
**A**: Task completion rate, steps taken, tool call accuracy, recovery from errors, latency per step, cost per task. Use trajectory-level eval: does the agent follow the optimal path? Tools: LangFuse, agent benchmarks (GAIA, SWE-bench, WebArena).

## Q4: What is a ReAct agent and how does it work?
**A**: ReAct (Reasoning + Acting) interleaves thought steps with tool calls. The agent: Thought → Action → Observation → Thought... loop. Framework handles parsing structured output (function calls) and routing to tools. Used by LangChain and AutoGen.

## Q5: How do you implement agent memory?
**A**: Three types: short-term (conversation history in context window), long-term (vector store for relevant past interactions), working memory (current task state). Use summarization or RAG to compress and retrieve. Clear memory when context is full.

## Q6: What is tool augmentation for agents?
**A**: Giving agents external tools: web search, calculator, code interpreter, database queries, API calls, file I/O. Each tool needs: name, description, input schema, output format. Let the agent choose which tool to use and when.

## Q7: How do you handle agent failures and retries?
**A**: Set max retry limits per step. Implement fallback tools (e.g., if primary search fails, try backup). Log failure reasons. Use exponential backoff for rate limits. If agent loops, break with "I'm stuck" and ask for human help.

## Q8: What is multi-agent orchestration?
**A**: Multiple specialized agents collaborate: a router agent delegates tasks to worker agents (code agent, research agent, QA agent). Each has focused tools and system prompt. Orchestrator merges results. Frameworks: CrewAI, AutoGen, LangGraph.

## Q9: How do you secure agent workflows?
**A**: Sandbox tool execution (containers, restricted API keys), human-in-loop for destructive actions (write/delete), input/output validation per tool, rate limiting, audit logs. Never give agents unrestricted shell access.

## Q10: What's the difference between agents and chains?
**A**: Chains follow a fixed sequence of steps (A → B → C). Agents dynamically decide which step to take next based on current state. Agents handle uncertainty and adapt; chains are deterministic. Use chains when the workflow is fixed, agents when flexible.

## Practice Checklist
- [ ] Can build a ReAct agent from scratch
- [ ] Can implement MCP for tool integration
- [ ] Can design agent memory systems
- [ ] Can evaluate agent trajectories
- [ ] Can orchestrate multi-agent workflows
