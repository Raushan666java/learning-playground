# Start here — the first 7 days

2 hours a day. Not more. The plan fails from enthusiasm on day 1, not from lack of it on day 30.

---

## Day 1 — pandas: read, then run

```bash
cd 13-mlops/associate-mlops-jd/practice
python lesson01.py
```

- **0:00–0:20** read `lesson-01.md` §1–§3
- **0:20–1:20** fill tasks 1–4 in `lesson01.py`, run after each one
- **1:20–2:00** read §4–§5, finish tasks 5–7

**Done when:** all ten checks print `PASS`, and you can say out loud why `how="left"` matters.

---

## Day 2 — the five exercises

No new material. Open `lesson-01.md` §Exercises and answer all five in a scratch file.

Then, without looking at the solution:

1. Delete your `lesson01.py` answers
2. Re-do tasks 3, 4 and 6 from memory
3. Compare your version with `lesson01_solution.py`

**Done when:** you can write the fee-collection merge and the in-batch rank without opening a tab.

---

## Day 3 — SQL: read

```bash
python lesson02.py          # expect 10 FAIL, that is fine
```

- **0:00–0:30** `lesson-02.md` §1–§4 (clause order, joins, NULL)
- **0:30–1:10** §5–§7 (window functions, running totals, CTEs)
- **1:10–2:00** write Q1–Q4 in `lesson02.py`

**Done when:** Q1 and Q3 pass, and you can explain `WHERE` vs `HAVING` without notes.

---

## Day 4 — SQL: the hard half

- **0:00–0:50** Q5–Q8
- **0:50–1:40** Q9 and Q10 — these are the interview questions
- **1:40–2:00** read `lesson02_solution.py`, but only the queries you failed

**Done when:** 10/10 `PASS`, and `ROW_NUMBER() OVER (PARTITION BY ...)` is muscle memory.

---

## Day 5 — same answer, two languages

Pick five results you produced in pandas, then produce them again in SQL — and vice versa for five others.

The point is not repetition. It is that by Friday you should see a question like *"which batch has the worst collection rate"* and know both answers instantly.

**Done when:** you can move between `groupby().agg()` and `GROUP BY ... HAVING` in under a minute.

---

## Day 6 — cold redo

Blank file. No lesson open. Rebuild from memory:

1. Lesson 01 task 4 (the merge + fully-paid count)
2. Lesson 02 Q7 (top student per batch)
3. Lesson 02 Q10 (collection rate, worst first)

Anything you cannot rebuild is what you actually did not learn — re-read only that section.

---

## Day 7 — buffer or move ahead

If Day 6 was clean, start `lesson-03.md` (Python OOP + typing). If not, repeat Day 6.

---

## What to send me

| When | Send |
|---|---|
| End of Day 1 | output of `python lesson01.py` |
| End of Day 4 | output of `python lesson02.py` |
| Day 6 | your cold-redo file, however broken |

I will grade against the checks and point at the gap, not the fixed code.

---

## Rules

- **No solution before 5 passing checks.** Reading a solution feels like learning and is not.
- **One commit per lesson.** `git add 13-mlops/associate-mlops-jd && git commit -m "mlops: lesson 01 pandas"`.
- **Type every line.** Copy-paste produces recognition, not recall.
- **If a check fails twice, print the intermediate DataFrame.** Every pandas bug is a shape bug you did not look at.
