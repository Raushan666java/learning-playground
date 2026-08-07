# 13 — AI Agents & LangGraph (10 chapters + 2 full books)

## What's Here

| Resource | Path | What it gives you |
|---|---|---|
| **Agentic AI — The Complete Book** | `books/agentic-ai-complete-book.md` | 17 chapters: first principles → tool calling → ReAct loop → LangGraph → agentic RAG → multi-agent → MCP → guardrails → eval → deployment → capstone |
| **Agentic AI Roadmap (8 phases)** | `books/agentic-ai-roadmap.md` | 6-8 week week-by-week plan with milestones and job-search mapping |
| ReAct agent from scratch | `practice/react-agent.py` | Hand-built agent loop (no framework) |
| Interview Q&A | `interview/qa.md` | Conceptual agent questions with answers |

## Agent Architecture

```
User → LLM → Tool Call → Execute → Observe → LLM → Final Answer
```

## Key Patterns

| Pattern | Description |
|---------|-------------|
| ReAct | Reason + Act loop |
| Tool Calling | LLM decides which tool to use |
| Memory | Working / short-term / long-term (ChromaDB) |
| Multi-Agent | Supervisor / pipeline / debate patterns |
| Human-in-Loop | Pause for human approval (interrupt_before) |
| Agentic RAG | Model decides if/when/what to retrieve, grades results, retries |
| MCP | Standard protocol to expose tools to any AI client |

## The One Mental Model

> **Agent = LLM + Tools + Loop + Memory.** The loop is the whole trick:
> prompt in → LLM decides "do I need a tool?" → if yes, call tool → feed result back → repeat → LLM decides "am I done?" → answer out.

## Build Order (from the book)

1. **Ch. 4-5:** hand-built tool loop (~30 lines) — never skip this
2. **Ch. 7:** rebuild it in LangGraph (state graph, checkpointing, human-in-the-loop)
3. **Ch. 8:** upgrade your ChromaDB RAG to agentic RAG (grade + rewrite + retry)
4. **Ch. 9:** multi-agent supervisor with subgraphs
5. **Ch. 10:** expose your production tools via an MCP server
6. **Ch. 11-14:** logging, guardrails, evaluation, FastAPI deployment
7. **Ch. 15:** capstone — ApexERP Support Agent (portfolio piece)

## Practice

```powershell
cd placement/13-agents/practice
python react-agent.py        # ReAct loop from scratch
# Follow books/agentic-ai-complete-book.md milestone projects chapter by chapter
```
