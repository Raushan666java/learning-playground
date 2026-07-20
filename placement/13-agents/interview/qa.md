# AI Agents & LangGraph — Interview Q&A

## Q1: What is the ReAct pattern in AI agents?
**A**: ReAct (Reasoning + Acting) interleaves reasoning traces with tool calls. The agent thinks step-by-step (e.g., "I need to find the weather"), calls a tool (e.g., `get_weather(city="London")`), observes the result, and continues reasoning until it can answer the user.

## Q2: How does tool calling work in LLM agents?
**A**: The LLM outputs a structured JSON (function call) instead of text when it decides to use a tool. Your runtime parses this JSON, executes the tool function, and feeds the result back into the LLM's context window as a tool response message.

## Q3: What types of memory do agents use?
**A**: Short-term memory holds the current conversation context within the LLM's window. Long-term memory persists information across sessions (vector DB summaries or key-value stores). Entity memory extracts and stores facts about mentioned entities for later reference.

## Q4: How does multi-agent communication work?
**A**: Agents communicate by passing messages—typically structured JSON with role, content, and metadata. In LangGraph, each agent is a node in a state graph, and edges define who can message whom, with a supervisor agent or router deciding the next speaker.

## Q5: What is LangGraph and how is it different from LangChain?
**A**: LangGraph models agent workflows as a directed cyclic graph where nodes are functions and edges define control flow. Unlike LangChain's linear chains, LangGraph supports cycles (loops), conditional branching, and fine-grained state management, making it ideal for agent orchestration.

## Q6: How do you handle errors when an agent calls a tool?
**A**: Wrap tool execution in try/catch and return an error message to the LLM as a tool response. The agent can then retry with corrected parameters, ask the user for clarification, or fall back to a default answer. Set a max retry limit to avoid infinite loops.

## Q7: What is a supervisor agent?
**A**: A supervisor agent receives outputs from worker agents and decides the next step—assigning a new task, requesting clarification, or producing the final answer. It maintains the high-level plan and delegates specialized subtasks to worker agents.

## Q8: How do you implement a human-in-the-loop pattern?
**A**: Before executing critical actions (e.g., sending an email, making a payment), the agent pauses and asks for human approval. In LangGraph, use `interrupt()` to pause the graph, wait for a human response, then `resume()` with the approval or rejection.

## Q9: What is a state graph in LangGraph?
**A**: A state graph defines nodes (functions that process state) and edges (transitions between nodes). State is a shared TypedDict that accumulates information as the graph executes. Each node reads and updates state, and conditional edges route execution based on state values.

## Q10: How do you evaluate an AI agent's performance?
**A**: Measure task completion rate (did the agent achieve the goal?), number of tool calls per task (efficiency), latency per step, and robustness to ambiguous inputs. Use trajectory-level evaluation comparing the agent's action sequence to an optimal path.
