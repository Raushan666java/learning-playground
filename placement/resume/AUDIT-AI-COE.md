# ATS + Technical Hiring Manager Audit

**Resume:** `Raushan-Kumar-Resume-AI-Engineer.pdf` (1 page, verified)
**Target:** Junior AI Engineer, Tata Tele Business Services (AI CoE), Mumbai
**Auditor stance:** technical hiring manager reading 200 resumes, plus ATS parse check

---

## 0. Which job description was used

Your prompt left the placeholder empty:

```
TARGET JOB DESCRIPTION:
[Paste the complete job description here]
```

No posting text existed, so this audit uses your saved target from
`placement/END-TO-END-PLACEMENT-PLAN.md` line 17: the TTBS Junior AI Engineer
requirement matrix. That matrix is a distilled requirement list, not the employer's
verbatim wording, so keyword coverage below is validated against requirements rather
than exact phrasing. Paste the real posting and the rewrite gets re-tuned in one pass.

---

## 1. Requirements extracted

**Mandatory**

| # | Requirement | Read as |
|---|---|---|
| M1 | Strong Python | primary language, not a side skill |
| M2 | Prompt engineering | few-shot, chain-of-thought, output structure, hallucination control |
| M3 | LLMs (OpenAI / Azure OpenAI) | real API integration, cost and failure handling |
| M4 | RAG + embeddings + vector DBs | chunking, retrieval, evaluation - not just the acronym |
| M5 | Integrate models into APIs | serving layer, not notebooks |
| M6 | Lightweight ML | recsys, Random Forest / XGBoost, regression |
| M7 | Training / validation / overfitting | can read a metric and defend a split |
| M8 | LangChain / LlamaIndex / Semantic Kernel / n8n | framework fluency |
| M9 | Cloud (Azure preferred) | deploy somewhere that is not a laptop |
| M10 | Docker / API deployment | containerised service |

**Preferred**

| # | Requirement | Read as |
|---|---|---|
| P1 | Optimise latency / cost / quality | the LLMOps judgement signal |
| P2 | POCs in 2-4 weeks | shipping speed under ambiguity |
| P3 | Ownership, fast learner | evidence of finishing things alone |
| P4 | Enterprise stakeholder handling | AI CoE serves internal business units |

---

## 2. Requirement x evidence map

Evidence column = what actually exists on disk. "Was on resume" = before this audit.

| Req | Evidence found | Was on resume | Now |
|---|---|---|---|
| M1 Python | `ai-telecalling` (FastAPI, 20+ service modules), `rag-chatbot`, `document-intelligence`, `meeting-assistant` | Weak - 3rd item in a skills row, PHP led the headline | **Strong** - first in skills, leads summary |
| M2 Prompt engineering | `ai-telecalling/app/services/ai/prompts.py` builds a system prompt per campaign from agent config + knowledge block; post-call extraction prompt at `temperature=0.3`; RAG prompt carries an explicit cannot-answer rule | Generic phrase only | **Strong** - now names templated prompts, structured output, hallucination control |
| M3 OpenAI | `openai` SDK in 4 projects; `_openai_chat` / `_ollama_chat` dispatcher in `llm.py` | Yes, generic | **Strong** - plus the Ollama fallback, which is a real cost decision |
| M4 RAG + embeddings + vector DB | `rag-chatbot/app/services/rag.py` (retrieval chain, chunking, page metadata), `db/vector_store.py` (`langchain_chroma`), `services/embedding.py` (provider abstraction) | **NO** - "RAG" appeared only as a skills word | **Fixed** - project #1, with chunk size, overlap, top-k |
| M5 Model -> API | FastAPI routers, Pydantic schemas, JWT dependency, upload + chat endpoints | Partial | **Strong** |
| M6 Lightweight ML | No sklearn / RF / XGBoost code anywhere in `09-projects` | No | **Still a gap** - correctly absent |
| M7 Training / validation | Same - no train/test split, no metric code | No | **Still a gap** |
| M8 LangChain | `langchain-chroma==0.1.1`, `langchain_openai`, `create_retrieval_chain`, `RecursiveCharacterTextSplitter`, `ConversationSummaryBufferMemory` | Only as a keyword | **Strong** |
| M9 Cloud | Hetzner VPS, Linux, Nginx, Cloudflare Tunnels. No Azure, no AWS | Partial | **Honest partial** - not inflated |
| M10 Docker | `Dockerfile` + `docker-compose.yml` in rag-chatbot, document-intelligence, meeting-assistant, resume-screener, sales-analytics | Yes | **Strong** |
| P1 Cost / latency | `docs/COST_MODEL.md`: INR 6.75 managed vs INR 0.18 self-hosted; Redis TTL; configurable `top_k` | Weakly (stated as if achieved) | **Strong** - now framed as a cost model |
| P2 POC speed | 9 client apps + 4 AI services | Yes | **Strong** |
| P4 Stakeholders | ApexPillar: 9 paying clients across 5 domains | Yes | **Strong** |

---

## 3. The single biggest problem found

The job's central requirement is **RAG + embeddings + vector databases**. The resume
mentioned "RAG" in a skills row and **had no project evidence for it**.

A technical hiring manager does not score an unbacked keyword. It reads as resume
padding, and it gets probed first in the interview - "walk me through your retrieval
pipeline" - where an unprepared answer costs more than never claiming it.

You already have the implementation:

- `rag-chatbot/app/services/rag.py`: PDF ingestion, `RecursiveCharacterTextSplitter`
  at 1000/200, page-level metadata, `create_retrieval_chain` with `top_k=4`
  similarity search, source documents returned with filename and page, Redis session
  history with TTL
- `app/db/vector_store.py`: Chroma via `langchain_chroma`, behind a `VectorStore` type
  so the store is swappable
- `app/services/embedding.py`: `Embeddings` Protocol, so OpenAI embeddings are
  replaceable
- `Dockerfile` + `docker-compose.yml`

That is a better RAG answer than most junior applicants have. It is now project #1.

---

## 4. Claims removed because nothing on disk supports them

These were liabilities, not assets. Each one is a question you cannot answer well.

| Claim | Why it had to go | Action |
|---|---|---|
| **LangGraph** | No `langgraph` dependency in any `requirements.txt` or `composer.json`. The only occurrence in the repo is a seed-data string in `scripts/final_e2e.py`. | Removed |
| **MCP** | `laravel/mcp` is installed in 3 PHP projects, but the only `routes/ai.php` has its registrations commented out. No server implemented. | Removed |
| **Anthropic API** | No `anthropic` SDK, no config, no call site. | Removed |
| **Java + Spring Boot** | No Java project in any repo. You asked for these to be removed earlier and they had survived into the skills row. | Removed |
| **TypeScript** | Cited in the telecalling stack; no `.ts`/`.tsx` source found in the projects named. | Removed - confirm below |
| **Whisper / self-hosted voice stack** | `faster-whisper` and `piper-tts` are **commented out** in `ai-telecalling/requirements.txt`; the self-hosted path is modelled in `COST_MODEL.md`, not run in production. | Replaced with "cost model" phrasing |
| **"hundreds of active members"** | No member/user data anywhere to support the number. | Removed |
| **"INR 0.18 per call self-hosted"** as an achieved fact | It is a projection from a cost model. | Now: "Cost model: INR 6.75 managed versus INR 0.18 self-hosted" |

Keeping any one of the first three would have been the fastest way to lose the room in
a technical round.

---

## 5. Weak evidence that was strengthened

| Before | After | Why |
|---|---|---|
| "Provider-agnostic telephony behind a TelephonyProvider interface (Bland.ai, Twilio, Exotel, Tata SIP)" | Names the abstraction, marks Bland.ai as *implemented* and the rest as *pluggable* | The original implied four working integrations. One working provider + a clean interface is a stronger and truer story. |
| "Webhook pipeline extracts structured outcomes by LLM" | "a post-call prompt at low temperature extracts structured outcomes" | Points at a real design decision (`temperature=0.3` for determinism) instead of a vague verb. |
| "RAG over vector databases" (skills row) | Chunk size, overlap, page metadata, top-4 retrieval, citations | Numbers prove you touched the pipeline. |
| Two separate ERP project blocks | Merged into one 2-line block | Both ERPs use the same evidence type. Merging freed the slot for RAG. The JD contains zero PHP. |
| "Targeting AI Engineer roles where production reliability decides what ships" | "Looking for AI engineering work where retrieval accuracy, latency and cost per request are measured rather than assumed" | The original was a slogan. The new line states the standard you hold yourself to, which is what an AI CoE hires for. |

---

## 6. Recruiter concerns (read these as the interviewer's internal notes)

1. **Two concurrent roles.** Givni (2024 - Present, full-time) and ApexPillar
   (2022 - Present, founder). For a full-time Mumbai role, the immediate question is
   "are you actually available, and will the agency compete for your hours?" This is
   the highest-risk item on the page and it is a *wording* problem, not a facts problem.
2. **No AI job title.** Every title is Full-Stack / Founder. The AI work is
   self-directed. Defensible for a junior role, but you will be asked why the AI work
   is not in a company.
3. **3+ years with a 2023 graduation.** Consistent (2022 start), but interviewers do
   the arithmetic. Keep the dates exactly as they are - they hold up.
4. **AI projects have no named users.** Nothing claims production AI traffic, and it
   should stay that way. They read as strong portfolio engineering, which is the
   correct register for this level.
5. **Relocation.** Handled explicitly in the contact line. Leave it in - Patna to
   Mumbai is the first filter question for this employer.

---

## 7. Qualitative alignment

No numeric ATS score is claimed. No scoring product was run, and published "ATS scores"
are not comparable across systems.

| Dimension | Before | After | Basis |
|---|---|---|---|
| Technical skills coverage | Moderate | **Strong** | 8 of 10 mandatory requirements now have code-backed evidence; M6 and M7 remain genuinely absent |
| Project evidence | Moderate | **Strong** | A working RAG pipeline with citations is the exact artifact this JD screens for |
| Experience relevance | Moderate | **Moderate** | Titles remain non-AI. Fixed by evidence, not wording. |
| Impact / quantification | Moderate | **Moderate-strong** | Real numbers only: 9 apps, Laravel 10-13, 90+ models, 6.75 -> 0.18, 9 states, 1000/200 chunks, top-4 |
| Readability / ATS | Strong | **Strong** | 1 page, no tables or columns, standard headings, 0 ligature characters, clean parse order |

**Net:** strong shortlist candidate for this JD, with two visible gaps an interviewer
will find (classical ML, Azure). Both are better addressed by building than by wording.

---

## 8. Changes made

**Positioning**
1. Headline changed from `Laravel/PHP Backend` to `Production Backend` - PHP is now
   evidence of delivery discipline, not the identity of the candidate.
2. Summary rewritten around Python + RAG + telecalling, with the 9 Laravel apps as
   supporting depth in a single clause.

**Evidence**
3. Added **RAG Document Assistant** as project #1, sourced from `rag-chatbot`.
4. Merged the OnRoute and Construction ERP blocks into one `Enterprise ERP Systems`
   block, freeing the page space.
5. Telecalling bullets rewritten around the two real abstractions (telephony provider,
   OpenAI -> Ollama fallback) and the cost model.
6. Added the memory server's ChromaDB + session namespace detail to the vector story.

**Truth**
7. Removed LangGraph, MCP, Anthropic API, Java, Spring Boot, TypeScript, Whisper and
   the "hundreds of active members" metric (see section 4).
8. RAG cost line reframed as a cost model rather than an achieved unit cost.

**ATS**
9. Skills consolidated from 8 rows to 5, ordered Python -> AI/LLM -> vector/data ->
   APIs -> platform. Laravel moved to the last row instead of its own row.
10. Zero ligature characters, headings extract as whole words, single column, one page.
11. `.md`, `.txt` and `.html` now carry identical content - the ATS paste version no
    longer contains sections the PDF does not.

---

## 9. Remaining gaps and the questions I need answered

**Gaps, ranked by how likely they are to be asked**

| Rank | Gap | Real fix |
|---|---|---|
| 1 | No classical ML: no Random Forest / XGBoost, no train/test split, no metric | One small project with a real split, a confusion matrix and a stated reason for the model choice. This is the only mandatory requirement with zero coverage. |
| 2 | No Azure | Free-tier Azure OpenAI + one deployment would close M3/M9 together. Do not add it to the resume before it exists. |
| 3 | No RAG evaluation | Retrieval that cannot be measured is a demo. Even 20 labelled question/answer pairs with hit-rate@k turns project #1 into an engineering story. Highest leverage per hour. |
| 4 | AI projects have no users | Fine at junior level. Do not invent usage. |

**Questions - I will not guess these**

1. **ApexPillar 2022 - Present vs Givni 2024 - Present.** Are you genuinely running
   both now? If ApexPillar wound down to maintenance or ended, give me the real end
   date and I will change `Present` - it removes the strongest objection on the page.
2. **TypeScript.** Do you use it anywhere I can point to (a `.ts` file, a Vue/React
   project with types)? If yes, it goes back in. If no, it stays out.
3. **Azure.** Any real exposure, even a free-tier deployment or a course lab? If it is
   only reading, it stays off the resume - a "familiar with Azure" line gets tested in
   round one.
4. **Users.** Do the telecalling platform or the RAG service have any real external
   users or a named client? If yes, tell me the shape of it (number of calls, number of
   documents) and I will phrase it without overstating.
5. **LangGraph.** Did you write any graph code outside course material? If there is a
   file, point me at it and it returns to the skills row with project backing.

---

*Regenerate the PDF after any edit - command is in `RESUME-PLAYBOOK.md` section 12.*
