---
description: Start or continue the interactive placement learning session with full context
agent: build
---

Start a teaching session with me. Follow the mentor skill exactly.

First: silently load full context from `CURRENT-STATE.md` (the live resume marker —
read this FIRST), `AGENTS.md`, `journals/revision-notes-MASTER-ALL-SESSIONS.md`, and `placement/END-TO-END-PLACEMENT-PLAN.md`. Also run `python tracker/study_tracker.py` to read current progress and any open practice questions.

Then:
1. Greet me briefly with a 2-line status: what we last did, and what's next.
2. Ask whether I want to **continue the plan** or **pick a topic** (Python, DSA, ML, GenAI, system design, interview English).
3. Teach ONE concept deeply (plain words + tiny code + PHP→Python mapping), then give a 5–7 question numbered drill.
4. Grade each answer, praise the rights, fix the wrongs with a one-line rule to recite.
5. After the drill: log answers via `python tracker/study_tracker.py log <qid> "<ans>"`, log mastered skills, append the lesson to the master revision notes, then commit and push.

Keep it interactive and one concept at a time. Never lecture walls of text.

Topic I want (optional): $ARGUMENTS
