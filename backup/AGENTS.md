# AGENTS.md — learning-playground (auto-loaded by opencode)

> Repo for an **AI Engineering placement prep system** for the owner: a PHP/Laravel dev
> pivoting to AI engineering (India, off-campus, target ₹60 LPA). This file gives a
> fresh opencode session **full context** — what the system is, current progress, and
> how to work with the owner. Read it in full; ask nothing already answered here.

> ⭐ **FIRST ACTION ON ANY NEW MACHINE: read `CURRENT-STATE.md`** — it is the live
> resume marker (exact pending drill, tracker numbers, queue). Clone → `/learning` →
> continue from there, never from the beginning.

## 0. The two-repo universe

| Repo | Purpose | Local path |
|---|---|---|
| **learning-playground** (this) | Practice code, interview prep, learning methods, tracker, journals | `C:\xampp\htdocs\learning-playground` |
| **ai-engineering-journey** | 24 modules / 224 chapters of theory + Docusaurus site | `C:\xampp\htdocs\ai-engineering-journey` |

Remote (this repo): `git@github.com:Raushan666java/learning-playground.git`

Very important: there is **no `git` tool** — use `bash` with
`git -C "C:\xampp\htdocs\learning-playground" ...` and PowerShell (`;`, not `&&`).

## 1. What the owner wants built

A **complete self-contained placement preparation system** across both repos:
- 24 module theory (ai-engineering-journey)
- Practice + interview + progress tracking (this repo)
- **Interactive Socratic teaching** is the learning method (see §4)

Constraint: TypeScript only (no Python) for *course chapters*; but **Python is the primary
learning language** for the owner's AI career and all practice/drill code.

## 2. How to behave with this owner (CRITICAL)

- He is a **working PHP/Laravel dev pivoting to AI**. He needs real-world analogies and
  quick wins, and everything he learns must be **saved for revision** (he says:
  "never take risk, all properly materials need to be available").
- **Method:** he asks "teach me" → teach ONE concept deeply in plain words + tiny code →
  give a small numbered drill → he answers → grade each answer, **praise the rights,
  gently fix the wrongs**, then continue. Never lecture a wall; always end with a drill.
- Teach at his pace with simple, direct language. Never assume he knows Python; ALWAYS
  assume he knows PHP (map every concept: list=PHP indexed array, dict=PHP associative
  array, split/join=explode/implode, ). Use PHP→Python translations freely.
- He values discipline: after each lesson, append to a revision-notes journal + commit.

## 3. Current progress map (what exists, what's next)

### Completed tracks
- **Theory:** ai-engineering-journey has 24 modules (00–23) of chapters; each module has a
  `visual/` gallery (HTML+SVG diagram + visual-notes.md); sync helpers live in
  `C:\Users\hiii\AppData\Local\Temp\opencode\`.
- **Practice hub:** `placement/` — 24 module folders, each with README.md + practice/ + interview/.
- **500-Question Bank:** `16-500-interview-qa/` — 10 files, each 400+ lines, CONTENT-INDEX.md,
  README with question counts. Complete & pushed.
- **Learning methods:** `learning-methods/` — 13 files implementing methods (OODA, active
  recall, SM-2, Pomodoro 2.0, SQ3R, Feynman, 3-pass DSA, spiral, deep work log, sprint
  planner, energy scheduler, dashboard).
- **Tracker:** `tracker/` — `study_tracker.py` (SQLite `study.db`), daily log, weekly
  review, stats.ps1.
- **Master plan:** `placement/END-TO-END-PLACEMENT-PLAN.md` — 24-week, 6-track plan mapping
  GfG tutorials + ai-engineering-journey + this repo. Contains a **JD × status matrix** for
  "Junior AI Engineer, AI CoE, Tata Tele Business Services (Mumbai)" — the owner's target role.
- **Journals:** `journals/` — daily revision notes + `revision-notes-MASTER-ALL-SESSIONS.md`
  (the consolidated "brain" — Parts A–N: English, Python, DSA, system design, plus
  Day 05 six-data-structures deep dive Part J).

### Current active lesson (checkpoint)
- Owner is mid-Phase 1: **Python foundation** using GfG Python track.
- Just completed the **six data structures deep dive** (string/list/tuple/dict/set/array):
  string 7/7 ✓, list reference-trap fixed, tuple locked+hashable ✓, dict merge-sort drills
  fixed, set 5/6 (`{}`=empty dict gotcha fixed), array concept.
- Next up: **collections module** (Counter/defaultdict/deque — all 3 already used in his
  code), then wrappers continued per plan.

## 4. Workflow rules (follow these)

1. **Commit & push after each lesson** or meaningful change (small, one-line commits).
   Only push when asked or after completing work, per repo rule — but the owner expects
   saves after lessons.
2. **Answer his questions interactively** — teach → drill → grade → log.
3. **Update `tracker/study.db`** via `python tracker/study_tracker.py log ...` when a
   skill passes a drill (see command help).
4. **Append to `journals/`** revision notes after every lesson so state survives between
   sessions and machines.
5. **25-min focus rhythm**: use `learning-methods/` tools for scheduling.

## 5. Command cheatsheet

```powershell
# Dashboard + logging
python tracker/study_tracker.py                      # dashboard
python tracker/study_tracker.py log <qid> "<ans>"   # log an answer (correct/incorrect via confirm)

# Commit + push
git -C "C:\xampp\htdocs\learning-playground" add -A
git -C "C:\xampp\htdocs\learning-playground" commit -m "msg"
git -C "C:\xampp\htdocs\learning-playground" push
```

## 6. Key files to know

| File | Role |
|---|---|
| `placement/END-TO-END-PLACEMENT-PLAN.md` | Master 24-week plan + TTBS JD matrix |
| `journals/revision-notes-MASTER-ALL-SESSIONS.md` | Consolidated brain — ALL lessons |
| `tracker/study_tracker.py` + `tracker/study.db` | Live skill/answer logging |
| `16-500-interview-qa/CONTENT-INDEX.md` | Question bank index |
| `learning-methods/learning-dashboard.ts` | Learning-method dashboard (npx ts-node) |
| `languages/python/basic.py` | Python starter verified |

**Target JD links** (referenced in plan): GfG Python
`https://www.geeksforgeeks.org/python/python-programming-language-tutorial/`
(note: bare `/python` 404s), GfG DSA, GfG AI-ML-DS, aiengineeringfromscratch.com.

## 7. Anticipated next questions & answers

- "What did we do so far?" → read `journals/revision-notes-MASTER-ALL-SESSIONS.md` first,
  then this file's §3.
- "Teach me X" → teach one concept, drill, grade, save. Don't ask permission, just do it
  in teaching style.
- "Commit/push" → use §5 commands, small message.