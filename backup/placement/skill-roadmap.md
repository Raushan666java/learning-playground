# The Exact Skill Roadmap

**One sentence target:** backend engineer who builds and measures LLM systems.

Nothing outside this list. No new courses. Priority order below — learn top to
bottom, do not jump.

**Evidence base:** 196 live postings scraped 2026-11-12 (LinkedIn + FreeHire,
India + UAE) plus 2026 market trend sources. See `09-projects/ai-job-search/job_scraper/SHORTLIST.md`.

---

## What the market actually pays for (2026, India)

| Evidence | Source |
|---|---|
| Agentic AI engineer demand **+260% YoY** | CIEL HR 2026 analysis |
| RAG named in essentially every GenAI JD | Naukri/LinkedIn/Glassdoor scans |
| LangChain/LangGraph named in most agentic JDs | Neurealm, Enterprise Minds, Infosys, PwC, Xceedance postings |
| Typical agentic AI engineer pay: **₹12–15.4 LPA** (1–9 yrs) | AmbitionBox, 100+ employers |
| **₹25 LPA+ JDs explicitly require production observability** (LangSmith/Langfuse, guardrails) | SCDL 2026 salary analysis |
| Salary drivers: agent frameworks, RAG, vector DBs, cloud deploy, system design | IIT-KGP 2026 guide |

The salary ladder has a mechanism, not just numbers: **₹12 LPA is "built a
demo"; ₹25+ LPA is "runs it in production with traces, evals and cost
control."** Items 4 and 5 below are the ₹12 → ₹25 lever.

---

## The 8 things


| # | Skill | Exact scope | Proof it's learned | Time |
|---|---|---|---|---|
| 1 | **Python, production-grade** | Writing, testing, typing, packaging. NOT pandas/numpy/ML maths. | retrieval-lab exercises — *your* code, no AI autocomplete | ongoing, 2–4 wks |
| 2 | **Retrieval engineering** | Mostly done (retrieval-lab, 35 tests). Remaining: reranker or query expansion; then re-run on 10 *real* PDFs, not the toy corpus. | The failing question passes, numbers before/after written down | 1–2 wks |
| 3 | **LLM API fundamentals** | Chat completions, streaming, **tool/function calling**, structured output (JSON schema), embeddings, token counting + cost arithmetic | tool-loop extended: structured output + cost-per-run accounting | 1 wk |
| 4 | **Agent engineering** | Idempotency keys on writes, `max_steps`, token budget, error-as-data, loop termination, cost per run | telecalling agent production-grade: duplicate-refund bug impossible by construction | 2–3 wks |
| 5 | **Evaluation** | Golden sets, Recall@k / MRR (done), refusal rate, LLM-as-judge basics, regression tests for prompts | eval harness running on the real corpus, reported weekly | 1–2 wks |
| 6 | **System design for LLM apps** | Multi-tenant RAG, ingestion queues, caching, model routing (small→large), observability, cost per tenant | can whiteboard MOCK-01 Q4.1 cold, with numbers | 3–4 wks, parallel |
| 7 | **DSA ticket** | 40 problems. **No AI, no autocomplete.** Arrays, strings, hashmaps, two pointers, sliding window, trees, BFS/DFS, DP basics | pass a 45-min mock screen cold | 4 wks, parallel |
| 8 | **Enough DevOps to ship** | Docker, one CI pipeline (GitHub Actions), deploy one service to one cloud (Render/Fly.io), env config, structured logging, an uptime check | telecalling agent deployed and monitored | 1–2 wks |

## Market-verified additions (small, cheap, named in the JDs)

These are tokens that get you past the JD keyword screen. Depth stays in the
8 items above; these are days, not weeks.

| Addition | Why | Size |
|---|---|---|
| **LangGraph** | Named in nearly every agentic JD; you already built the same state machine by hand — learn the graph runtime's mapping (state, conditional edges, checkpointing) | 2–3 days |
| **Langfuse (or LangSmith)** | Named explicitly in Deloitte JD and ₹25 LPA+ bands; wire traces into the telecalling agent | 1–2 days |
| **pgvector or Pinecone** | JDs name PGVector/Pinecone/FAISS alongside your ChromaDB; embed one more in a project | 1 day |
| **Azure OpenAI** | The Indian-MNC default cloud LLM; add it as a provider in the rag-service alongside OpenAI/Ollama | 1 day |
| **MCP** | Named in the Deloitte JD; wrap one existing tool as an MCP server — it is a thin layer over function calling you already have | 1 day |
| **2-agent pattern** | PwC names AutoGen/LangGraph multi-agent; one supervisor + one worker is enough to claim it honestly | 2 days |

Framework policy, corrected: **not "ignore frameworks" — one framework,
deliberately.** Primitives remain the depth (you can rebuild LangGraph's core
by hand, which is exactly what tool-loop is); LangGraph is the keyword the
screen filters on. You learn it fast precisely because you built the thing it
wraps.

---

## The do-NOT-learn list


- PyTorch, training/fine-tuning, ML theory — different career, PhD-shaped door
- Every agent framework — pick the primitives, ignore the churn
- Kubernetes, Terraform, advanced DevOps — not your job
- Spark / Airflow / data engineering — not your job
- Another course, another curriculum — you are rich in inputs, poor in outputs
- Blockchain, quantum, anything trending — no

---

## Order of operations

```
Weeks 1–2   #2 retrieval exercise (your code)  +  apply: Aptlogica first
Weeks 2–4   #3 LLM APIs  +  #7 DSA starts     +  mock interview 01 finished
Weeks 4–8   #4 agent production work          +  #6 system design starts
Weeks 8–12  #8 ship it                        +  apply: Deloitte, PwC
Weeks 12–16 #5 evals on real corpus           +  mock interview 02
```

Everything above week 16 is a job, not a study plan.

---

## What each skill buys at interview

| Skill | Round it wins |
|---|---|
| Retrieval + eval | Project deep-dive (the round that decides the offer) |
| Agent engineering | Agent design round — the duplicate-refund question |
| System design | System design round, and the seniority jump |
| DSA | The screen — it is a ticket, not a differentiator |
| DevOps | Credibility: "I deployed and monitored it" |
