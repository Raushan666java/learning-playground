# CURRENT-STATE — CONTINUE FROM HERE (auto-read by fresh sessions)

> **READ THIS FIRST on any machine/clone.** This file says EXACTLY where to resume.
> Live tracker numbers, the exact pending drill, and the queue. The whole repo is
> portable — clone → `/learning` → continue from this spot, not from the beginning.

---

## 📍 EXACT RESUME POINT (updated 2026-09-28)

**MODE: Experienced AI/ML Engineer hiring sprint (3yr exp, leaving Givni, full-time prep ~2 months)**

| Track | Status |
|---|---|
| DSA/Python solving | **Day 1 of independent solving — Mini-Test #1 IN PROGRESS** |
| Python depth plan | `placement/150-PROBLEMS-PYTHON-MASTER.md` — Track 2, Week 1 |
| Curated problem queue | 150 problems, Tier A → start at #1 Two Sum |

### THE PENDING ITEM (answer this first on next session)
**Mini-Test #1, Problem 4 (Kadane) IN PROGRESS — owner said "didn't understand" the
formula approach, so the lesson is re-presented WORDS-FIRST (no code yet):**
- Rule: "Is my carried sum negative? Then DROP it, start fresh with the current number.
  Otherwise keep adding. `carry = max(num, carry + num)` is just that in math."
- Two pending walk-throughs (words/numbers only, await answers):
  - A) `[4,-1,2]` → carry after 4? after -1? after 2? final best?
  - B) `[3,-5,6]` → same, plus "did you drop somewhere?"
- Then code `def max_subarray(nums): carry, best` loop.
- After Problem 4 → Problem 5 (BST inorder, Machine 4) → log Mini-Test baseline.
- NOTE 2026-09-28: owner asked for Kadane fresh-start explanation AGAIN; three new
  verification walks were posted (unanswered): `[5,-3,5]`→7, `[-2,-3,-1]`→-1,
  `[1,-2,3,-1,2]`→4. Answer these first, then code.

### MARKET ANALYSIS (saved 2026-09-28)
**`placement/MARKET-ANALYSIS-LIVE-2026.md`** — sourced live data (Naukri JobSpeak, LinkedIn
AI Labour Report, foundit, Xpheno). Key numbers to quote:
- 2.9L AI jobs 2025 → ~3.8L in 2026 (+32%); 1.17L tech openings live; AI/ML hiring +33% YoY
- AI engineering postings +59.5% YoY (fastest of any major market)
- ~91K open agentic-AI roles India vs ~7K engineers with shipped-agent experience
- 3-6 yr AI engineer median: ₹22 LPA; LLM/GenAI +40-60% over generalist; production AI +30-50%
- Own realistic bands: floor 10-12, core 15-25, stretch 25-45 LPA. NEVER quote the old ₹13.8k.
- Funnel: services 3-5 wks, startup/agentic 4-6 wks, off-campus typical 6-14 wks.
- 28% of entry ROI roles fill before job boards → connects/referrals mandatory.

### WHAT TO DO NOW (top of list, Week 1)
1. Resign clean from Givni (collect MASTER-EXIT-RUNBOOK Part A docs first; ~15-day exit)
2. Flip on application engine: 5-10 apps + 10 recruiter connects/day, DAILY
3. Finish Mini-Test #1 → enter Tier A of the 150
4. Follow `placement/1-MONTH-HYPER-SPRINT.md` rhythm; mock #1 by end of Week 1
5. Build proof arcs: A = telecalling agent (LEAD story), B = RAG + Docker + Azure (weeks 7-8)

### Completed since last sync (Mini-Test 1: 3/5 solved INDEPENDENTLY)
- P1 Two Sum → `[0,1]`, O(n) dict, solved from memory
- P2 Valid Anagram → Counter(s)==Counter(t); caught length-only trap
- P3 Binary Search → built brick-by-brick by owner, ran, returned 3 (skills logged)
- Types cheat sheet re-certified (Q24, 3/3)
- Logs: Q24-Q27 correct · skills: two-sum - hash map, anagram - letter counts,
  binary-search - halving = mastered
- Full session saved as **Part U** in the master revision notes

### What happens AFTER Mini-Test #1
1. Grade + log baseline → set the Day-1 "real solving experience" number
2. Begin Tier A problems in order: `placement/150-PROBLEMS-PYTHON-MASTER.md`
3. Python depth Track 2, Phase 1 (fundamentals) topics in evening blocks
4. Keep FAST-LANE: applications + recruiter connects run DAILY in parallel

---

## 📊 LIVE TRACKER STATE (as of last sync)

```
Subjects        : 3
Completed lessons: 22
Mastered skills : 17        (Python 9, DSA 4, English 4)
Practice Qs     : 13
Answers logged  : 23        (Q1–Q23, incl. all 5 revision waves logged)
Skills learning : stack + queue [learning]  ← re-certify in Mini-Test wave
```

Command: `python tracker/study_tracker.py` — verify on the new machine.

---

## 🗂️ THE POSITION MAP — everything built this journey

### Decision locked (2026-09-23)
- **Leaving Givni** (₹13,800/m, ₹2,90,620 total / 27 months — proof:
  `placement/Salary-Verdict-Proof.md`)
- **Full-time prep** ~2 months, applications start immediately
- Docs collected before resignation per `placement/MASTER-EXIT-RUNBOOK.md` Part A

### Strategic files (all pushed, all portable)
| File | Role |
|---|---|
| `placement/AI-ENGINEER-EXPERIENCED-PLAN.md` | Experienced-hire strategy, 12-week focus |
| `placement/12-Week-Day-by-Day-Plan.md` | Hour-by-hour schedules + week plans |
| `placement/FAST-LANE-Get-Job-Faster.md` | Speed rules: apply-from-day-1, referrals |
| `placement/Salary-Verdict-Proof.md` | The ₹2.9L proof + resignation scripts |
| `placement/MASTER-EXIT-RUNBOOK.md` | Documents→exit→apply→interview→negotiate |
| `placement/150-PROBLEMS-PYTHON-MASTER.md` | **Curated 150 + full Python depth curriculum** |
| `placement/MARKET-ANALYSIS-LIVE-2026.md` | **Sourced market data + salary bands + action list** |
| `placement/END-TO-END-PLACEMENT-PLAN.md` | Original 24-week plan + TTBS JD matrix |

### Learning core
| File | Role |
|---|---|
| `journals/revision-notes-MASTER-ALL-SESSIONS.md` | The brain — Parts A–T (all lessons) |
| `tracker/study_tracker.py` + `study.db` | Live skills/answers (tracked in git) |
| `learning-methods/` | 13 learning tools |
| `16-500-interview-qa/` | ~500-question bank, 10 files |
| `languages/python/` | Starter scripts |

---

## 🎯 THE MAIN PATH FROM HERE (fixed, in order)

1. **TODAY/NEXT SESSION:** Mini-Test #1 Problems 1–5 (await answers one at a time).
   Grade each, log, praise/correct with one-liners. Three straight 10/10 waves already
   prove he CAN — first reps build the "solving" muscle.
2. **Weeks 1-10:** `placement/150-PROBLEMS-PYTHON-MASTER.md` battle map —
   morning problems (Track 1) + evening Python deep-dive (Track 2) + close-log-push.
3. **Daily (parallel):** 5-10 applications + 10 recruiter connects (FAST-LANE scripts).
4. **Week 3+:** first mock interview. **Week 6+:** volume up, dream MNCs in parallel.
5. **Month 2:** ML core + RAG build if interviews need coverage
   (`placement/12-Week-Day-by-Day-Plan.md` Weeks 3-10).

---

## 🔧 PORTABLE-ENVIRONMENT NOTES (verified working)

- `AGENTS.md` at root → auto-loaded by opencode on ANY clone (already this file's purpose)
- `/learning` command (`.opencode/command/learning.md`) greets with 2-line status
- Mentor skill: `.opencode/skills/mentor/SKILL.md` — teaches one concept, drills, grades
- `study.db` is **committed to git** → progress travels with the clone (verified
  `git ls-files tracker/`)
- Multi-machine: opencode serve + Tailscale if same-PC remote; clone = full context
- `ai-memory` considered & rejected — repo-brain is the system, not external memory

---

## ⚠️ STYLE RULES (kept alive across machines)

1. PHP→Python mapping ALWAYS ("list = PHP indexed array", "dict = PHP assoc array")
2. Teach ONE concept → drill → grade → praise rights/fix wrongs → save + push
3. One-liner hooks for every rule (e.g. "stop is exclusive", "= points, .copy() copies")
4. Store EVERYTHING — "never take risk, all properly materials available"
5. Commit + push after every lesson. Use bash (no git tool), `;` not `&&`.
6. Owner's weak spots (re-drill gently): range starts at 0, slice stop-exclusive,
   defaults-go-last. All currently re-locked.
7. Salary/company facts are PRIVATE in this repo — never auto-quote in applications.

---

**If you are on a new machine, run `python tracker/study_tracker.py` to confirm the DB
matches, then greet with a 2-line status and proceed to the Mini-Test Problem 1 answer.**