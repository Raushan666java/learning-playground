# The Exact Skill Roadmap

**One sentence target:** backend engineer who builds and measures LLM systems.

Nothing outside this list. No new courses. Priority order below — learn top to
bottom, do not jump.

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
