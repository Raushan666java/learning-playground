# 22 — Advanced AI Agents (10 chapters)

## Topics

| # | Topic | Key Concept |
|---|-------|-------------|
| 1 | Agent Fundamentals & Harness | Agent = LLM + Context + Tools + Harness |
| 2 | Context Engineering | KV cache, prompt compression, injection defense |
| 3 | User Memory & Knowledge Bases | Memory systems, Agentic RAG, GraphRAG |
| 4 | MCP Protocol & Tools | Standardized tool interface for agents |
| 5 | Coding Agents | Code gen, self-healing, proposer-reviewer |
| 6 | Agent Evaluation | SWE-bench, GAIA, ELO, cost analysis |
| 7 | Model Post-Training | SFT vs RL, DAPO, RLHF |
| 8 | Agent Self-Evolution | Learning from experience, tool discovery |
| 9 | Multimodal & Real-Time Agents | Voice, Computer Use, streaming |
| 10 | Advanced Multi-Agent Collaboration | Topologies, agent society, failure modes |

## Practice

```python
practice/agent-harness.py        # Build an agent from scratch
practice/mcp-server.py           # MCP protocol server
practice/coding-agent.py         # Self-healing code agent
practice/multi-agent-collab.py   # 2+ agents working together
practice/agent-eval.py           # Evaluate agent performance
```

## Agent Harness Template

```python
class Agent:
    def __init__(self, llm, tools, memory):
        self.llm = llm
        self.tools = {t.name: t for t in tools}
        self.memory = memory
    
    def run(self, task):
        context = self.memory.get_context()
        while True:
            action = self.llm.decide(task, context, self.tools)
            if action.type == "final":
                return action.result
            result = self.tools[action.tool].execute(action.args)
            context += f"\nTool result: {result}"
```
