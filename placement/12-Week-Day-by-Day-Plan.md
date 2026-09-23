# 12-WEEK DAY-BY-DAY PLAN — Experienced AI/ML Engineer (3yr, MNC/Startup)

**Companion to:** `placement/AI-ENGINEER-EXPERIENCED-PLAN.md`
**Tracking:** every day ends with a `tracker/study_tracker.py` log + a revision note.
**Daily rhythm (fixed, all 12 weeks):**
- Morning (2h): DSA/tracked topic (deep focus, Pomodoro 25/5)
- Day (flexible, work reality): capitalize lunch/breaks with 1 rapid-fire drill
- Evening (2h): ML/AI/system-design track
- Weekends (4h Saturday, 4h Sunday): projects + mocks + weekly review
- **Daily close:** log progress, write 10-line revision note, push to git.

> Reality rule: if your day job eats the evening, protect the MORNING block. 2h of
> morning deep-focus beats 4h of tired evening. Miss a day? Roll content, don't panic.

---

## WEEK 1 — Python Hardening + DSA Maintenance (Filter-track)

Goal: 6 fluent Python topics + 10 medium DSA problems. Zero new concepts — depth only.

| Day | Python (2h) | DSA (mixed into same 2h or lunch) | Deliverable |
|---|---|---|---|
| Mon | Data structures recap: list/dict/set/tuple traps | Two Sum (dict), Two-Pointer pair | 2 solved + notes |
| Tue | Comprehensions deep: nested, conditional, dict/set comps | Sliding window (fixed k) ×3 | 2 solved + notes |
| Wed | str methods in interview patterns (split/join/count/replace) | Sliding window (variable size) intro | 2 solved + notes |
| Thu | OOP: classes + magic methods + dataclass | Kadane ×3 (max subarray) | 2 solved + notes |
| Fri | *args/**kwargs, decorators intro | Binary search ×3 (vanilla/first/last) | 2 solved + notes |
| Sat | Collections module complete (Counter/defaultdict/deque) | 2 harder mediums mixed set | 2 solved + notes |
| Sun | **Weekly review:** revision sweep of all 10 problems; refresh 3 one-liners | — | Review log |

**Week 1 checklist:** 10 mediums ❑ · 6 Python topics fluent ❑ · daily push ❑

---

## WEEK 2 — Python + DSA Maintenance (complete filter-track)

Goal: finish DSA maintenance (10 more mediums), add graphs/DP lightly — mention-awareness only.

| Day | Focus | Output |
|---|---|---|
| Mon | Hash pattern family: anagram, first-unique, top-k | 2 mediums |
| Tue | Two-pointer family: triples, two-sum-closest (don't overdo) | 2 mediums |
| Wed | Tree DFS: inorder/preorder/postorder + height | 2 mediums |
| Thu | Tree BFS: level order + queue problems | 2 mediums |
| Fri | Graphs intro: adjacency list + BFS/DFS traversal (mention level) | 1-2 mediums |
| Sat | DP teaser: recursion→memoization on one pattern (fib/climb stairs) | 1 medium |
| Sun | **Weekly review sweep** + mock 20-min DSA self-test (timer) | Review log |

**Week 2 MODE SWITCH:** DSA drops to maintenance (2h/wk after this). ML hikes to center.

---

## WEEK 3 — Machine Learning Core (depth)

Goal: understand + blackboard-explain the ML interview core. Deep, not tool-typing.

| Day | Topic | Hands-on |
|---|---|---|
| Mon | ML mental model: features, labels, train/test; why split | split data in sklearn |
| Tue | Overfitting vs underfitting; bias-variance | visualize on a curve |
| Wed | Cross-validation (k-fold); why CV beats one split | GridSearchCV loop |
| Thu | Linear/Logistic Regression + cost + gradient | train both, print metrics |
| Fri | Metrics deep: accuracy/precision/recall/F1, confusion matrix, ROC/AUC | confusion matrix on imbalanced data |
| Sat | Random Forest: ensemble, bagging, feature importance | RF on your dataset |
| Sun | **Weekly review:** write "explain regression/RF to a non-tech person" | Review log |

**Week 3 checkpoint — you can now answer:** "how do you know your model generalizes?"

---

## WEEK 4 — ML Core: Trees + XGBoost + Recsys + Blackboard

Goal: JD's "Random Forest/XGBoost + recommendation" — certificate-level.

| Day | Topic | Hands-on |
|---|---|---|
| Mon | Decision Trees: splitting, gini/entropy (concept) | train a tree, plot it |
| Tue | XGBoost: boosting vs bagging; when to reach for it | xgb.train on tabular data |
| Wed | Feature engineering + missing values + categoricals | pipeline on messy data |
| Thu | Recsys intro: collaborative filtering idea, user-item matrix | small CF toy model |
| Fri | Content-based filter + hybrid; evaluation (not accuracy!) | build both, compare |
| Sat | Blackboard drills: explain each model's tradeoffs aloud (record yourself) | audio log |
| Sun | **Weekly review + 1st mini ML mock (20 min)** | Review log |

**Week 4 checkpoint:** "Which model would you choose and why at 10M rows?" → tradeoff answer.

---

## WEEK 5 — SYSTEM DESIGN ⭐ (Your Experienced Edge, Part 1: Backend)

Goal: convert 3 years of Laravel-tacit-knowledge into formal system-design language.

| Day | Topic | Notes |
|---|---|---|
| Mon | Backend design basics: horizontal vs vertical scaling | your agent's API as example |
| Tue | Caching: Redis layers, cache invalidation, CDN | design cache for your telecalling API |
| Wed | Queues + async: message queues, retries, dead-letter | Laravel queues → formal model |
| Thu | Databases: SQL vs NoSQL, indexing, sharding | when to denormalize |
| Fri | Load balancing + API rate limiting + graceful degradation | draw + explain |
| Sat | Full design: "design the telecalling agent's backend at 100k calls/day" | whiteboard, timed |
| Sun | **Weekly review + backend design mock (one sub-question)** | Review log |

**Week 5 checkpoint:** you can draw rate-limiter/cache/queue architecture fluently.

---

## WEEK 6 — SYSTEM DESIGN ⭐ (Experienced Edge, Part 2: ML/LLM)

Goal: the domain MNCs screen for — **designing AI systems**, not just coding them.

| Day | Topic | Output |
|---|---|---|
| Mon | RAG architecture: ingest → embed → store → retrieve → generate | draw full pipeline |
| Tue | Embeddings: what they are, distance math, chunking strategy | FAISS hands-on start |
| Wed | Vector DB choice tradeoffs: FAISS vs Pinecone vs Chroma | decision table |
| Thu | Retrieval quality: top-k, reranking, hybrid search | improve a retrieval |
| Fri | LLM system design: context window, cost, latency estimation | cost calc for 1M tokens/day |
| Sat | Full mock design: "RAG support bot for 10k users/day" | timed whiteboard |
| Sun | **Weekly review + START APPLYING this week (10-15 JD-matched apps)** | Review log + apps |

**Week 6 = YOUR MOMENTUM WEEK. Applications open. Interviews will trickle in from W8.**

---

## WEEK 7 — RAG + GenAI Deep (Build)

Goal: build a production-grade RAG service (the portfolio centerpiece).

| Day | Task | Deliverable |
|---|---|---|
| Mon | Load docs + chunk + embed (FAISS) | ingestion pipeline |
| Tue | Retrieval + prompt template with few-shot | basic RAG answers |
| Wed | Add rerank / top-k tuning / eval questions | quality metrics |
| Thu | LangChain/LlamaIndex wrapper (framework legible to interviewers) | framework version |
| Fri | REST API around RAG (FastAPI) + error handling | API endpoint |
| Sat | Prompt engineering eval: few-shot, CoT, hallucination tests | eval report |
| Sun | **Weekly review + write README for the RAG project** | Review log + README |

---

## WEEK 8 — GenAI: Agents + Prompt Engineering Eval

Goal: the "AI Engineer" title — agents, tools, prompt control.

| Day | Topic | Hands-on |
|---|---|---|
| Mon | Agent loop: LLM + tools + retry; function calling | simple agent using your API key |
| Tue | Prompt patterns: zero/few-shot, CoT, structured output | 5 test prompts |
| Wed | Hallucination control: grounding, constraints, citations | grounded-answer checks |
| Thu | Prompt evaluation + versioning (the underrated skill) | evalset + pass rate |
| Fri | Multi-step agent task (search → summarize → answer) | agent finishes a task |
| Sat | Portfolio polish: connect RAG + agent into ONE project doc | project doc + demo script |
| Sun | **Weekly review + 2nd mock interview (ML/LLM focus, real human or AI)** | Review log + mock |

**Week 8 checkpoint:** you can explain "agent vs RAG vs fine-tune" with production sense.

---

## WEEK 9 — Production Pillar (Docker + Deployment)

Goal: **"have you deployed it?" → "yes."** — the answer freshers cannot give.

| Day | Task | Deliverable |
|---|---|---|
| Mon | Dockerize the RAG API (Dockerfile, deps, port) | container runs |
| Tue | Docker Compose: app + vector store + cache | compose up |
| Wed | Containerize the telecalling agent API (existing project) | second container |
| Thu | CI basics: GitHub Actions build/test on push | green pipeline |
| Fri | Logging + monitoring: structured logs, health endpoints | health check + logs |
| Sat | Load test the RAG API (how many req/s, latency) | perf numbers |
| Sun | **Weekly review + update resume/portfolio with deployments** | Review log |

---

## WEEK 10 — Cloud (Azure) + MLOps Basics

Goal: TTBS's "Azure preferred" + MLOps nice-to-have — deployed, not just read.

| Day | Task | Deliverable |
|---|---|---|
| Mon | Azure OpenAI setup + key management (no hardcoded secrets) | working client |
| Tue | Deploy RAG API to Azure App Service | live URL |
| Wed | Model/service versioning + env config | versioned deploy |
| Thu | Basic monitoring/alerting on Azure | dashboard + alert |
| Fri | MLOps concepts: training-serving skew, drift, retraining triggers | notes + mental model |
| Sat | End-to-end: fresh deploy of the WHOLE stack on Azure | deploy runbook |
| Sun | **Weekly review + 3rd mock (system design + production focused)** | Review log + mock |

**Week 10 = interview-risk removal. All "can you deploy/cloud?" fears neutralized.**

---

## WEEK 11 — Interview Craft: The Experienced Story

Goal: convert everything into answers. Story > fact list, always.

| Day | Task | Deliverable |
|---|---|---|
| Mon | Story bank: ownership, disagreement, mistake, mentorship, ambiguity | 5 stories written |
| Tue | "Why AI now?" + "Why us?" alignment answers | 2 memorized frames |
| Wed | Behavioral mock: record + time-box answers | audio + pacing fix |
| Thu | Technical rapid-fire: ML metrics, RAG, system design terms | pass rate logged |
| Fri | Salary conversations: range, negotiation scripts | confident scripts |
| Sat | Full mock interview (45-60 min, real-time) scored | scorecard |
| Sun | **Weekly review + apply 20 more matched jobs this week** | Review log + apps |

**Week 11 checkpoint:** every "tell me about..." answer is 3-lines + proof. No dead air.

---

## WEEK 12 — Intensity: Mocks, Apply, Convert Offers

Goal: interviews → offers → leverage. Ramp applications to 30/wk.

| Day | Task | Deliverable |
|---|---|---|
| Mon | 2 timed DSA self-tests (30 min each) | scores logged |
| Tue | 1 full ML/LLM mock (with feedback loop) | fix-top-3 list |
| Wed | System design mock, timed whiteboard | fix-top-3 list |
| Thu | Behavioral mock + nervousness drill (record + review) | confident delivery |
| Fri | Portfolio/site final polish + apply 10 targeted | polish complete |
| Sat | 2 back-to-back mocks (stamina drill) + apply 10 | stamina + volume |
| Sun | **FINAL weekly review + interview-preferred-week: apply 30, schedule mocks** | Review log |

**Week 12+ — INTERVIEW MODE:** interviews are now your daily workout. Offer in hand?
Do not stop applying until you have 2+ competing offers (that's your 25-35+ leverage).

---

## THE DAILY CLOSE (5 min, non-negotiable — do it EVERY day)

1. `python tracker/study_tracker.py` — check dashboard
2. log the day: `python tracker/study_tracker.py log <newqid> "<today's conquest>" 1`
3. Append 10 lines to today's revision note in `journals/`
4. `git -C "C:\xampp\htdocs\learning-playground" add -A; commit -m "Day N: <what>"; push`

---

## PROGRESS LEVERS (check weekly)

| Metric | Target |
|---|---|
| Medium DSA solved | 20 by W2, maintained after |
| ML models built | 5 by W4 |
| System designs whiteboarded | 3 by W6 |
| Deployed services | 2 by W10 |
| Applications sent | 10/W6 → 20/W11 → 30/W12 |
| Mocks completed | 1/W4 · 2/W8 · 3/W10 · 4+/W12 |
| Salary offers | 2+ by end (compete = leverage) |