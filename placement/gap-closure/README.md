# Gap Closure — 30-Day AI/ML Interview Readiness Master Plan

> This directory is the answer to the 6 gaps found in the placement hub: derivations depth,
> production project, ML system design, mock interviews, resume, and DSA consistency.
> Everything is built on top of what already exists (246-problem DSA bank, 400-line theory
> chapters, practice code). You do NOT need to buy more material — you need a system.

---

## The 6 Gaps and Their Fix (file map)

| # | Gap | Fix | Location | Start | Finish |
|---|-----|-----|----------|-------|--------|
| 1 | Deep derivations (write from memory, not recognize) | Derivations workbook — 30 prompts + worked answers | `derivations-workbook.md` | Day 1 | Day 30 |
| 2 | No production-grade project | Production RAG spec with eval + deploy + CI | `production-rag-spec.md` | Day 1 | Day 30 |
| 3 | ML-specific system design | 4 cases with worked frameworks + memory math | `ml-system-design-cases.md` | Day 11 | Day 30 |
| 4 | Zero verbal mock interviews | 6 scripts + scoring rubric + companions | `mock-interview-scripts.md` | Day 3 | Day 30 |
| 5 | Resume/portfolio hollow | `resume-content-guide.md` + existing `portfolio/resume-template.md` | `resume-content-guide.md` | Day 1 | Day 7 |
| 6 | DSA consistency | 14-day grind on the existing bank + 3 timed rounds | `dsa-daily-schedule.md` (uses `03-dsa/practice/problem-bank.md`) | Day 1 | Day 14 |

Gaps already strong (no work needed, stay warm):
- Theory breadth — 33 modules / 224 chapters in `ai-engineering-journey`
- Aptitude + service-company Q&A — `21-interview/practice/`
- Behavioral / HR question banks — `21-interview/practice/`
- DSA **problem inventory** (246 problems) — the gap was *reps*, not inventory

---

## The Daily Ritual (non-negotiable, ~4 hrs/day)

| Block | Time | Task |
|-------|------|------|
| Warm-up | 15 min | 3 LeetCode warm-ups from already-solved list (retrieval, not research) |
| DSA deep work | 45 min | One new problem: 25-min solo solve → 20-min study of best solution → note in tracking file |
| Derivations | 40 min | Pick 1 derivation, write it on paper from memory, compare with workbook |
| Project | 60 min | Work the spec milestones (see `production-rag-spec.md`), commit daily |
| System design | 30 min | After Day 10: rotate one ML-design case |
| Mock / speaking | 30 min | Every other day: record yourself answering 3 questions from mock scripts |
| Review | 20 min | Evening: update tracker box, note 3 things you'd stumble on, plan tomorrow |

Daily log: copy `../tracker/daily-log-template.md` to `../journals/GAP-YYYY-MM-DD.md`.

---

## 30-Day Calendar

| Day | Focus | Deliverable |
|-----|-------|-------------|
| 1 | Kickoff | Resume skeleton filled (`resume-content-guide.md` §1); start project milestone 0; start DSA schedule Day 1 |
| 2 | DSA (Arrays/Two Pointers) + deriv 1-2 + project scaffolding (repo + FastAPI + DTOs) |
| 3 | DSA (Sliding Window) + deriv 3-4 + **Mock session #1 (DSA rounding)** | Resume first draft out |
| 4 | DSA (Hash/Heap) + deriv 5-6 + project: ingestion + chunking + embedding pipeline |
| 5 | DSA (Trees/BST) + deriv 7-8 + vector DB + retrieval v1 |
| 6 | DSA (Graphs) + deriv 9-10 + eval harness (asserts, LLM-as-judge) |
| 7 | DSA (DP 1D) + deriv 11-12 + **Mock session #2 (ML basics)** | Resume final; launch small LinkedIn reachout |
| 8 | DSA (DP 2D) + deriv 13-14 + project: hybrid search + rerank |
| 9 | DSA (Backtracking) + deriv 15-16 + guardrails + dockerize app |
| 10 | DSA (Intervals/Matrix/Bits) + deriv 17-18 + **Mock session #3 (DSA II)** | Day 10 checkpoint: 1 project demo video |
| 11 | MLSD case 1 (search) + deriv 19-20 + deploy to a free host (Render/Fly) |
| 12 | MLSD case 2 (recommendation) + deriv 21-22 + CI (GH Actions) + `.env` hygiene |
| 13 | MLSD case 3 (inference serving) + deriv 23 + README + architecture diagram |
| 14 | **DSA blitz finish** + deriv 24-25 + **Mock session #4 (System design)** | DSA schedule complete; solved-log at 100+ |
| 15 | MLSD case 4 (fraud pipeline) + project: observability (logging, eval dashboards) |
| 16 | Light review — all derivations re-attempt without notes; project polish |
| 17 | **Mock session #5 (full loop, mixed)** | Recording review: list top 3 verbal flaws |
| 18 | Project: load test + latency targets + error budget writeup |
| 19 | Derivations sweep + MLSD quick-fire (case sketches in 15 min each) |
| 20 | Resume v2 (2 pages) + portfolio page domain + LinkedIn featured |
| 21 | **Mock session #6 (full loop #2)** | Score vs. rubric — target ≥ 80% |
| 22 | DSA — 5 hard/mixed problems collected from groups you failed |
| 23 | Project final: README, demo script (2-min walkthrough), deployment URL |
| 24 | Derivations timed: bank of 10 random in 60 min |
| 25 | MLSD full presentation (whiteboard style, recorded) |
| 26 | Behavioral + HR + salary negotiation drill from `21-interview/practice/` |
| 27 | **Mock session #7 (company mock — pick a target company)** | Confidence run |
| 28 | Referral push: reach out to 5 recruiters/hiring managers w/ link to project |
| 29 | Rest + light recall only (no new material); sleep, health |
| 30 | **Final dry run** — simulate a real day: 45 DSA, 1 derivation, 1 MLSD, 1 behavioral | Send applications |

> Adjust: each of the 7 mocks is a real commitment. Book them as calendar events with a
> friend, mentor, or yourself on video (self-recording is fine).

---

## Tier Targets (what "done" looks like at each level)

| Tier | Must demonstrate | Target evidence after 30 days |
|------|------------------|-------------------------------|
| Service (TCS/Infosys/Accenture) | aptitude + basics + behavioral + one project | Project deployed + resume + 10 mock answers + aptitude bank complete |
| Product (Walmart/Amazon/Flipkart) | medium DSA + solid ML + 1-2 strong projects | 100+ solved, deriv workbook done, project with eval + observability |
| AI startups / MLE (OpenAI, Anthropic, NVIDIA) | deep derivations, MLSD, research reading, 2 projects | all 6 artifacts completed + conference/blog writeup of project |

---

## Progress Tracker (tick daily)

- [ ] Day 1 — resume skeleton, project repo, DSA Day 1, deriv 1-2
- [ ] Day 2 — DSA 2, deriv 3-4, project scaffold
- [ ] Day 3 — DSA 3, deriv 5-6, MOCK #1, resume v1 out
- [ ] Day 4 — DSA 4, deriv 7-8, ingestion + chunking
- [ ] Day 5 — DSA 5, deriv 9-10, retrieval v1
- [ ] Day 6 — DSA 6, deriv 11-12, eval harness
- [ ] Day 7 — DSA 7, deriv 13-14, MOCK #2
- [ ] Day 8 — DSA 8, deriv 15-16, rerank
- [ ] Day 9 — DSA 9, deriv 17-18, docker-compose
- [ ] Day 10 — DSA 10, deriv 19-20, MOCK #3, deploy v1 [video]
- [ ] Day 11 — MLSD#1, deriv 21-22, CI
- [ ] Day 12 — MLSD#2, deriv 23, README + diagram
- [ ] Day 13 — MLSD#3, deriv 24
- [ ] Day 14 — DSA blitz, deriv 25, MOCK #4
- [ ] Day 15 — MLSD#4, observability
- [ ] Day 16 — deriv re-run (all from memory)
- [ ] Day 17 — MOCK #5, verbal flaws list
- [ ] Day 18 — project latency + err budget
- [ ] Day 19 — MLSD quick-fire
- [ ] Day 20 — resume v2 + portfolio page
- [ ] Day 21 — MOCK #6 ≥ 80%
- [ ] Day 22 — 5 failed problems redo
- [ ] Day 23 — project frozen + docs
- [ ] Day 24 — deriv random bank
- [ ] Day 25 — MLSD whiteboard recording
- [ ] Day 26 — HR/behavioral drill
- [ ] Day 27 — MOCK #7 (company-specific)
- [ ] Day 28 — recruiter outreach x5
- [ ] Day 29 — recall only
- [ ] Day 30 — full simulation → APPLY

---

## Rules That Make It Stick

1. **Retrieval > re-reading.** Every day starts by writing, not reading. If you can't produce
   it, you don't know it — the artifact tells you what to study.
2. **One project, done well, beats five half-projects.** You are building ONE production RAG.
3. **Recording < 3 days.** Every mock gets a video you watch once and rate with the rubric.
4. **Sleep and recall.** The final 3 days are low-load on purpose.
5. **Apply while learning.** Send at least 15 applications during the month (even if you keep building).

---

## Files in this folder

| File | Purpose |
|------|---------|
| `derivations-workbook.md` | 25 write-from-memory derivations with full worked answers |
| `dsa-daily-schedule.md` | 14-day grind on the existing 246-problem bank |
| `ml-system-design-cases.md` | 4 ML system design cases + frameworks + whiteboard protocol |
| `mock-interview-scripts.md` | 7 mock scripts with timing, questions, scoring rubrics |
| `production-rag-spec.md` | full production RAG spec → your capstone |
| `resume-content-guide.md` | resume building formulas + ATS rules + portfolio |