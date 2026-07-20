# 13 — AI Agents & LangGraph (10 chapters)

## Agent Architecture

```
User → LLM → Tool Call → Execute → Observe → LLM → Final Answer
```

## Key Patterns

| Pattern | Description |
|---------|-------------|
| ReAct | Reason + Act loop |
| Tool Calling | LLM decides which tool to use |
| Memory | Store conversation history |
| Multi-Agent | Multiple agents collaborating |
| Human-in-Loop | Pause for human approval |

## Practice

```python
practice/react-agent.py        # ReAct loop from scratch
practice/langgraph-agent.py    # LangGraph state machine
practice/tool-use.py          # Custom tool creation
practice/multi-agent.py       # 2+ agents collaborating
```

## LangGraph

```python
from langgraph.graph import StateGraph

graph = StateGraph(AgentState)
graph.add_node("agent", call_model)
graph.add_node("tools", call_tool)
graph.set_entry_point("agent")
graph.add_conditional_edges("agent", should_continue)
graph.add_edge("tools", "agent")
```
