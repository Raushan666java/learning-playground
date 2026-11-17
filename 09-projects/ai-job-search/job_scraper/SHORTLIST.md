# Ranked shortlist — India + Dubai, AI/LLM engineering

Generated 2026-11-12 from a live scrape of `linkedin-search` (5 markets × 4 queries) and
`freehire-search` (IN + AE × 4 queries), 14-day window.

| | |
|---|---|
| Raw rows | 280 |
| Unique postings after dedupe (`tools/job_key.py`) | 196 |
| Survived title/location rejects | 191 |
| Full descriptions fetched | 13 |
| Recommended applications | **3** |

---

## The honest read

India's "AI Engineer" market in November 2026 splits into two populations, and only one of them
is winnable at three years.

**Population A — ML engineer roles wearing an AI title.** Infosys, Accenture, Optum, most GCC
postings. They ask for scikit-learn, XGBoost, PyTorch, computer vision, model training, MLOps.
You do not have that, and pretending otherwise fails the first technical screen. Example, the
Infosys `AI ML Engineer` posting: *"Design, develop, train, and optimize Machine Learning and
Deep Learning models… feature engineering, hyperparameter tuning."* That is an ML engineer job.

**Population B — LLM application engineering.** Deloitte, PwC, and mid-size product shops. They
ask for RAG pipelines, tool calling, FastAPI, agent frameworks, evaluation, cost and latency
ownership. That is an exact description of what you have already built and shipped.

Your resume is a Population B resume. Apply to Population B. Ignore Population A for now —
it is the 6-12 month ML-fundamentals path, not this month's path.

---

## Tier 0 — Local (Patna) update, 2026-11-17

### 0. AI Engineer — agenticity, Patna (on-site)

**₹50k–1L/month (₹6–12 LPA), 3+ years.** Python, LLM apps, agents, voice AI,
retrieval, workflow automation, end-to-end ownership. The only Patna posting
found that matches the stack AND the seniority — and voice AI is the
telecalling-agent niche. Highest local priority; apply before Aptlogica ranking
changes (it is remote and remains #1 overall).

Source: saralrojgar.com posting, Aug 2026. Verify the company and salary in the
interview before committing — the range is wide.

### Also seen, weaker fits (do not lead with these)

- Netopsys AI Pvt Ltd, Patna — GenAI/agentic engineer; right stack, band says
  0–2 yrs. Verify flex.
- HDFC Life AI Engineer (LLM), Patna — ₹61k/month; 0–2 yrs band; real brand,
  likely below his 3-yr band.
- Quantela, Patna — backend 3–8 yrs, but Node/e-governance stack.
- Local Laravel roles at ₹15–25k/month exist and are pay cuts; never apply.

---

## Tier 1 — Apply this week

### 1. RAG / AI Engineer — Aptlogica Technologies (Remote)

**Fit: strongest of the entire scrape.** Remote, so no relocation.

The requirements read like someone wrote them from your resume:

| They ask | You have |
|---|---|
| 3-7 yrs total, 1-3 yrs relevant | 3 yrs backend, ~1.5 yrs LLM systems |
| Python + FastAPI REST APIs | FastAPI, Pydantic, JWT, 7-endpoint service |
| LangChain + RAG architecture | ChromaDB, chunking, top-k, citations |
| PGVector / Pinecone / FAISS / vector DB | ChromaDB in production-shaped use |
| OpenAI / Gemini / Claude integration | OpenAI API + self-hosted Ollama fallback |
| PostgreSQL | MySQL + PostgreSQL |
| Docker, Git | Docker, docker-compose, GitHub Actions |

**Gaps to name honestly in interview:** LangGraph (you use LangChain, not the graph runtime),
RAG evaluation frameworks (you have no measured Recall@k), hybrid search and reranking (you use
dense retrieval only).

**Why it wins:** it is a *remote* role asking for exactly your stack, from a company small enough
that a 3-year candidate with shipped projects is a real hire rather than a resume-screen reject.

### 2. Agentic AI Developer — Deloitte, Hyderabad (Consultant / Engineer III)

**Fit: strong.** `2–3+ years of hands-on AI engineering experience, including deploying LLM-based
applications to production.` That is your exact band — the first posting in the whole scrape that
doesn't inflate the requirement to 5-7 years.

| They ask | You have | Gap |
|---|---|---|
| Production AI agents, tool use, multi-agent | Tool loop + 9-state conversation machine | multi-agent orchestration |
| RAG: embeddings, vector DB, hybrid search, reranking | ChromaDB, top-k, page citations | hybrid search, reranking |
| FastAPI services in production | 4 FastAPI services on Docker/VPS | — |
| Evaluation + observability (LLM-as-judge, LangSmith/Langfuse) | none | **real gap** |
| GCP deployment | Hetzner VPS, Docker, Nginx | **real gap** |
| MCP, structured outputs | structured JSON output, function calling | MCP |
| Own prompt quality, cost, latency | INR 6.75 vs 0.18/call cost model | latency unmeasured |

**Strategy:** the evaluation gap is the one that decides this interview. Go in with a concrete
answer — "I'd add a labelled set of 50 questions, measure Recall@5 and answer faithfulness, and
wire Langfuse traces" — not with a claim that you have done it. Consultancy interviews reward
someone who can describe the missing piece precisely.

### 3. Associate, GenAI and Agentic AI — PwC India, Bengaluru (GCC Advisory)

**Fit: good.** `3–7 years of experience, including a minimum of 2 years in Generative AI.`
You are at the low edge on GenAI years; your 1.5 is close enough to argue, and the rest of the
posting (RAG at enterprise scale, multi-agent with AutoGen/LangGraph, tool-using agents) is
your territory.

**Watch:** "Associate" at PwC is a grade band, not a junior title — but confirm the compensation
band early, because consulting Associate pay at 3 years can land under your INR 50-60k baseline.

---

## Tier 2 — Worth a shot, lower odds

| Role | Company | Why it's tier 2 |
|---|---|---|
| AI / ML Engineer | Accenture, Bengaluru | Asks 5 yrs minimum, then 7.5 yrs in AI agents in the fine print. Inflated, but Accenture hires below the stated bar. |
| Generative AI / LLM Engineer | Cognizant, Hyderabad | Right stack, but a services body-shop role — verify it is build work, not maintenance. |
| Gen AI, LLM Engineer | Infosys, Bengaluru | Same caveat; the "AI ML Engineer" at Infosys is a genuine no (ML training). |
| LLM + AI Developer | Anlage Infotech, Bengaluru | Right stack, small staffing firm — check the end client before investing time. |
| Applied AI Engineer | Apple, Bengaluru | Prestige application. Expect a hard ML-fundamentals screen; treat as practice. |
| Backend Engineer, LLM Inference | Farcana, Remote/UAE | Genuine LLM-infra role, but inference-systems depth (vLLM, CUDA, batching) is a real gap. |
| Data Scientist / Sr DS, NLP GenAI | Fractal, Bengaluru | "Data Scientist" title — likely statistics and model training. Skip unless the JD names RAG. |

## Rejected on sight

- Anything requiring scikit-learn / PyTorch / model training as a *primary* duty (Infosys AI ML,
  Optum AI/ML, most GCC ML roles). Not your market yet.
- Internships, traineeships, "fresher" postings — a pay cut and a title regression.
- Sales, presales, "AI trainer", annotation, and support roles wearing AI titles.
- Director / VP / Head of — 3 years does not survive that screen.
- UAE postings that do not mention visa sponsorship. You cannot absorb that risk blind.

---

## What to do with this list

1. Apply to Aptlogica first — best fit, remote, smallest applicant pool.
2. Apply to Deloitte second — the experience band genuinely matches.
3. PwC third, only after confirming the band.
4. Do not spray 50 applications. Three tailored ones with a measured project story beat fifty
   generic ones, and you have the projects to make that true.

The single highest-leverage thing you can do this week is not another application. It is to
measure one RAG project — Recall@5 on 20 labelled questions and p95 latency — and put the two
numbers on the resume. Every tier-1 posting above asks for exactly that evidence, and right now
your resume has the architecture but none of the proof.
