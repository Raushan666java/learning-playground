# Experienced AI/ML Engineer Plan — 3-Year Experience, MNC + Good Startup Target

**Who you are:** 3-year-experienced PHP/Laravel full-stack dev, pivoting to AI/ML Engineer.
**Real strength (not a gap):** production backend + API integration + shipped an AI
telecalling agent (FastAPI + Laravel + Smartflo streaming). MNCs NEED engineers who can
deploy AI, not just demo it.
**Target roles:** AI/ML Engineer (2-4 yr band), GenAI Engineer, Senior Software Engineer
(AI/ML), AI Application Engineer.
**Target bands (India, honest):** MNC AI engineer 2-4yr ≈ ₹18-32 LPA base; AI-first
startups ≈ ₹20-35 LPA + equity. ₹60 LPA is the stretch goal, build toward it with
MNC-experienced + startup offers competing.

---

## WHY THIS IS YOUR SUPERIOR POSITION (say this to yourself daily)

- Fresher struggle: "I know algorithms." You: "I've shipped production systems for 3 years."
- Fresher fear: "can I deploy?" You: deployed APIs in production at scale already.
- Companies' real problem: AI models are easy, **production AI is hard**. That's YOUR lane.
- Your pivot is IN DEMAND: every MNC has an "AI Centre of Excellence" hunting exactly
  for backend engineers who can wire LLMs into real products (your TTBS target proves it).

---

## The 12-Week Experienced-Hire Sprint (differs from fresher plan — heavily)

### Week 1-2: Python hardening + DSA maintenance (NOT hard grind)
As experienced, DSA is a *filter*, not the decision-maker. Maintain it, don't obsess.
- 2 hours/day: medium problems on your existing patterns (Two Sum, sliding window,
  trees, hash). Skip most DP/backtracking at this stage.
- 2 hours/day: finish Python fluency (data structures, OOP, FastAPI patterns).
- Deliverable: 30 solved mediums logged.

### Week 3-4: Machine Learning core (depth over theory)
- train/validate/test split, overfitting, cross-validation — THE interview buzzwords
- sklearn hands-on: Linear Regression, Random Forest, XGBoost end-to-end
- classification metrics: accuracy/precision/recall/F1, confusion matrix, ROC
- one recsys (collaborative filtering) mini-project
- Deliverable: 2 notebooks + can blackboard-explain each model's tradeoffs.

### Week 5-6: SYSTEM DESIGN — the experienced-hire differentiator ⭐
This is where experienced interviews are won or lost. TWO kinds:
1. **Backend system design** (you have 3yr advantage): scaling APIs, caching, queues,
   databases, load balancing — you know these from Laravel work; formalize headlessly.
2. **ML/LLM system design**: RAG pipeline architecture, vector DB selection,
   embedding strategy, evaluation, cost/latency tradeoffs, guardrails.
- Deliverable: whiteboard RAG system design for a support bot, end-to-end.

### Week 7-8: RAG + GenAI depth (the AI-engineer core)
- embeddings + vector DBs: FAISS hands-on, then one hosted (Pinecone/Chroma)
- LangChain/LlamaIndex: build the retrieval chain yourself then in framework
- prompt engineering: few-shot, CoT, output structuring, hallucination control, eval
- Deliverable: **production-grade RAG service** on your telecalling agent's infra.

### Week 9-10: Production pillar (your differentiator amplifier)
- Dockerize your AI services (Pull model to production you already run)
- Azure path: Azure OpenAI + app service deployment (TTBS prefers Azure)
- basic CI, logs, monitoring, model versioning
- Deliverable: your RAG service deployed on Azure with Docker.

### Week 11-12: Interview craft — THE experienced version
- Story framework: "3 years shipping backend → 1 shipped AI agent → RAG service deployed"
- Behavioral: ownership, tradeoffs, conflict, ambiguous-to-solution stories (3yr of material)
- System design mocks weekly, ML rapid-fire daily
- 3 mock interviews minimum. Start applying WEEK 6 (not after) — experienced roles have
  longer cycles, pipeline overlap = momentum.

---

## What Experienced Interviewers Probe (prepare these specifically)

### 1. Your 3 years (they will dig)
Prepare 3 stories: (a) hardest production incident you solved, (b) a scaling challenge,
(c) a time you owned/led a feature. Use 3-line formula + real numbers.

### 2. The pivot (they WILL ask "why AI now?")
One line: "3 years of backend taught me how software ships; AI is the layer on top
that customers now expect. I chose to add it to my engineering depth instead of
ignoring it."

### 3. Tradeoffs (experienced answer ≠ fresher answer)
"Vector DB choice?" → "Trade off latency, cost, scale: FAISS for small embedded, Pinecone
for managed scale — I'd pick by workload, not by hype." They probe THIS.
Never give a single "right answer" — give the tradeoff framework.

### 4. Real production depth
"Fine — but have you deployed it?" → telecalling agent (live streaming API, real users)
+ RAG service on Azure = proof. Freshers can't answer this. You can.

### 5. Behavioral = hires, and 3 years gives you material.
Prepare 5 stories minimum: ownership, disagreement, mistake+recovery, mentorship,
ambiguous problem solved. 3-line formula each.

---

## Experience-mapped JD scoring (what a 2-4yr AI engineer JD checks)
- Strong Python & backend ✅ you (build fluency W1-2)
- ML/LLM product chips → W3-8
- Production deployment → W9-10 (Docker + Azure) + your agent
- System design → W5-6 (your unfair advantage)
- Prompt/agents/RAG → W7-8
- 3+ years experience → ✅ already have it (LEAN INTO THIS, never apologize)

---

## Salary negotiation notes (experienced)
- Do NOT anchor low from fresher mindset; your floor is ₹15-18 LPA for the first
  AI-engineer step, then stack MNC + startup offers to pull to 25-35+.
- At 3yr, interviewers expect you to name a range confidently. Prepare:
  "I'm evaluating 25-32 LPA total for AI/ML engineering, flexible for equity upside."
- Use the telecalling agent + deployed RAG as your leverage; projects beat certificates.

---

## 12-Week Countdown Log (update every week)
| Week | Done | Next |
|---|---|---|
| 1-2 | | |
| 3-4 | | |
| 5-6 | | |
| 7-8 | | |
| 9-10 | | |
| 11-12 | | |

---

## Where this lives in the system
- Master notes: `journals/revision-notes-MASTER-ALL-SESSIONS.md`
- Tracker: `tracker/study_tracker.py`, `tracker/sync_session.py`
- Curriculum: `placement/END-TO-END-PLACEMENT-PLAN.md` (fresher base, this file is the
  experienced overlay)