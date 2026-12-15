# Indian MNC AI Engineer track — 3 years experience

**Goal:** convert "3 years backend, 1.5 years LLM projects" into an **AI Engineer** offer at an
Indian MNC, at INR 12-20 LPA, in 6-10 weeks.

**Why this exists:** the generic 500-Q&A material in `10-interview-prep/` teaches facts. Indian MNC
interviews at the 3-year band do not test facts. They test whether you can **defend the things you
claim on your resume**. That is a different skill, and it is the one this track drills.

---

## 1. Which companies, and why these

The market splits by how they interview, not by how big they are.

### Tier 1 — best odds (apply first)

These hire AI engineers in volume, and their bar at 3 years matches "shipped an LLM application
in production" rather than "trained a model".

| Company | Typical title | Location | Why it fits you |
|---|---|---|---|
| **Deloitte USI** | AI Engineer, Consultant | Hyderabad, Bengaluru | Posts `2-3+ years hands-on AI engineering, LLM apps in production`. Your exact band. Asks RAG, agents, FastAPI, eval. |
| **PwC AC** | Associate, GenAI & Agentic AI | Bengaluru, Kolkata | 3-7 yrs, min 2 in GenAI. RAG, multi-agent, enterprise delivery. |
| **EY GDS** | AI Engineer / Senior Associate | Bengaluru, Kochi, Trivandrum | Same consulting shape, large AI delivery pipeline. |
| **Publicis Sapient** | Senior Associate, AI Engineering | Bengaluru, Gurugram | Product-engineering culture, LLM features for clients. |
| **Nagarro** | Staff Engineer, AI | Gurugram, remote | Values project depth over pedigree. |
| **Persistent Systems** | AI Engineer | Pune | Strong LLM delivery practice, Pune is commutable. |
| **Haptik / Yellow.ai / Gupshup / Observe.AI / Uniphore** | AI Engineer, LLM Engineer | Mumbai, Bengaluru | **Conversational AI** — your telecalling platform is directly relevant. Small rounds, fast process. |

### Tier 2 — better pay, harder gate

Product companies. Same role, but they add a real DSA round and a system design round.

Razorpay, PhonePe, Groww, Meesho, Swiggy, Flipkart, Zoho, Freshworks, Postman, Jupiter, Fi, CRED.

Apply here in week 4, after the DSA baseline is done — not before.

### Tier 3 — avoid for now

- **Infosys / TCS / Wipro / Capgemini "AI/ML Engineer"** — the JD asks for scikit-learn, PyTorch,
  XGBoost, model training. You fail the first technical screen, and the pay is below your baseline.
- **Sarvam AI, Krutrim, Google DeepMind India, Microsoft Research India** — research-adjacent. They
  want training depth and often a publication record.
- **"Data Scientist" anything** — statistics and model training, not your market.

### Titles to search for

Use these exact strings. Do not search "machine learning engineer".

```
AI Engineer
GenAI Engineer
Generative AI Engineer
LLM Engineer
LLM Application Developer
AI Application Developer
Software Engineer - AI
Backend Engineer (AI Platform)
Solutions Engineer AI
```

---

## 2. The five rounds, and what each one actually tests

Every Indian MNC AI interview at 3 years follows roughly this shape. Know which round you are in,
because the preparation is different for each.

| Round | Duration | What it tests | Where you currently stand |
|---|---|---|---|
| **1. Online assessment / DSA screen** | 45-90 min | 1-2 medium problems: arrays, strings, hashmap, two pointers, sometimes SQL | **Weak.** This is the gate. 40 focused problems fixes it. |
| **2. Project deep dive** | 45-60 min | Can you defend every number and choice in your RAG and agent projects | **Strong**, if you prepare the numbers. This is your round. |
| **3. System design** | 45-60 min | Design a RAG service / document pipeline at scale: ingestion, queue, caching, cost, evals | **Medium.** Your VPS experience is real but not at scale. |
| **4. Hiring manager / behavioural** | 30-45 min | Why this role, conflict, failure, ownership — STAR format | **Medium.** Your story is good but untold. |
| **5. HR / compensation** | 20-30 min | Notice period, expectations, negotiation | Not started. |

**The strategy that follows from this table:** the DSA screen is a *ticket*, not a differentiator.
Nobody gets hired for solving it. But you never reach round 2 without it. So: minimal viable DSA
(40 problems, 3 weeks), then spend the real effort on rounds 2 and 3, where your projects make you
better than the average 3-year applicant.

---

## 3. The six-week plan

| Week | Focus | Output |
|---|---|---|
| 1 | **Defend your RAG** — chunking math, embedding choice, top-k, recall, failure modes | Can answer 15 retrieval questions without hedging |
| 2 | **Defend your agent** — loop, tool errors, guardrails, idempotency, cost | Can whiteboard the loop and its limits |
| 3 | **Evaluation** — build the eval harness, get Recall@5 and p95 on the real RAG project | Two numbers on the resume |
| 4 | **DSA gate** — 40 problems: arrays, strings, hashmap, two pointer, binary search | Solve 2 medium in 45 min |
| 5 | **System design** — design a document RAG platform; LLD for the service | One whiteboarded design you can defend |
| 6 | **Mock interviews + applications** — 3 full mocks, 10 applications to Tier 1 | Offer-track |

Weeks 1-3 are the differentiator. Weeks 4-5 are the ticket. Week 6 is execution.

---

## 4. The rule for this track

Every answer has three parts, in this order:

1. **The decision** — what you chose, in one sentence.
2. **The reason, with a number** — why that value, measured or estimated.
3. **The failure mode** — where it breaks, and what you would change.

An answer without part 3 is a demo answer. Interviewers at this band are not checking whether it
works — they assume it works, you shipped it. They are checking whether you know where it breaks.
That is the entire difference between a 3-year hire and a 6-year hire.

---

## Files

- `01-defend-your-rag.md` — lesson 1, the round that decides the offer
- `02-defend-your-agent.md` — lesson 2
- `03-evaluation-that-proves-it.md` — lesson 3, the missing numbers
- `MOCK-01-interview.md` — the live mock: questions, rubric, model answers
