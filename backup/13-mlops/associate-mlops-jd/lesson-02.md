# Lesson 02 — SQL, including the part interviews actually test

**Time:** 90 minutes · **Prereq:** lesson 01 · **Practice:** `practice/lesson02.py`

---

## Learning Objectives

- Filter, group and join in SQL against the same tables you used in pandas
- Write window functions: `ROW_NUMBER`, `RANK`, `SUM() OVER`
- Use CTEs instead of nesting subqueries
- Understand why `NULL` breaks averages and joins, and how to handle it
- Translate any pandas result you already produced into SQL

---

## 1. Setup

`practice/db.py` loads both CSVs into an in-memory SQLite database. Nothing to install, nothing to configure.

```python
from db import build_db, q
engine = build_db()
q(engine, "SELECT COUNT(*) FROM students")
```

Two tables:

```
students(student_id, name, batch, city, enrolled_on, attendance_pct, test1, test2, test3)
payments(payment_id, student_id, paid_on, amount, mode)
```

Every query below runs against them.

---

## 2. The four clauses you already know

```sql
SELECT batch, COUNT(*) AS students
FROM students
WHERE attendance_pct >= 50
GROUP BY batch
HAVING COUNT(*) > 30
ORDER BY students DESC;
```

Execution order — memorise it, it explains every confusing error:

```
FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

Because `WHERE` runs *before* grouping, you cannot write `WHERE COUNT(*) > 30`. That is what `HAVING` is for. Interviewers ask this one constantly.

---

## 3. Joins, and the NULL that eats your rows

```sql
SELECT s.batch, COUNT(*) AS students, SUM(CASE WHEN p.total >= 12000 THEN 1 ELSE 0 END) AS fully_paid
FROM students s
LEFT JOIN (SELECT student_id, SUM(amount) AS total FROM payments GROUP BY student_id) p
  ON s.student_id = p.student_id
GROUP BY s.batch;
```

```
B1-Morning   58   46
B2-Morning   43   36
B3-Evening   45   35
B4-Evening   37   29
B5-Weekend   34   21
B6-Weekend   23   18
```

Three traps live in those six lines:

1. **`LEFT JOIN` vs `JOIN`.** Same trap as pandas `how="left"`. An inner join silently drops students with no payment row.
2. **`SUM(amount)` over rows you aggregated twice.** Always collapse `payments` to one row per student *before* joining, or your fee totals multiply.
3. **`COUNT(*)` vs `COUNT(p.total)`.** After a left join, `COUNT(*)` counts the student, `COUNT(p.total)` counts the payments and returns 0 for non-payers. Both are correct — for different questions.

---

## 4. NULL is not zero

```sql
SELECT AVG(test1) FROM students;          -- ignores NULLs, averages 216 rows
SELECT AVG(COALESCE(test1, 0)) FROM students;  -- treats missing as 0, averages 240
```

The first is right, the second quietly invents 24 zeros. The JD's data will have NULLs in it; this distinction is a real production bug, not trivia.

Combined with joins: `NULL = NULL` is `NULL`, not true. That is why `NOT IN (SELECT ...)` returns nothing when the subquery contains a NULL — use `NOT EXISTS` instead.

---

## 5. Window functions — the interview gate

A window function computes across a set of rows **without collapsing them**. `GROUP BY` gives you one row per group; a window keeps every row and adds context.

```sql
SELECT batch, name, ROUND(avg_test, 1) AS avg_test,
       ROW_NUMBER() OVER (PARTITION BY batch ORDER BY avg_test DESC) AS rn
FROM (
  SELECT batch, name,
         (COALESCE(test1,0) + COALESCE(test2,0) + COALESCE(test3,0)) * 1.0
         / ((test1 IS NOT NULL) + (test2 IS NOT NULL) + (test3 IS NOT NULL)) AS avg_test
  FROM students
)
WHERE rn = 1;
```

```
B1-Morning   Kabir Ranjan      86.2  1
B2-Morning   Tanya Yadav       92.6  1
B3-Evening   Riya Rai          90.7  1
B4-Evening   Uday Sharma       91.5  1
B5-Weekend   Gaurav Chaudhary  85.4  1
B6-Weekend   Priya Jha         81.4  1
```

Three things to notice:

- `PARTITION BY batch` = "restart the numbering for each batch". This is `groupby().rank()` in pandas.
- You cannot filter on `rn` in the same `SELECT` — the window is computed after `WHERE`. Wrap it in a subquery or CTE (that is why the `WHERE rn = 1` sits outside).
- **SQL has no `mean(axis=1)`.** To average three columns you use the `COALESCE` sum divided by the count of non-null columns. Ugly, and exactly the kind of thing that separates people who write SQL from people who read about it.

`ROW_NUMBER` vs `RANK` vs `DENSE_RANK`: with ties, `ROW_NUMBER` breaks them arbitrarily (1,2,3), `RANK` skips (1,1,3), `DENSE_RANK` does not (1,1,2). If the answer changes with ties, your query is wrong.

---

## 6. Running totals

```sql
WITH monthly AS (
  SELECT substr(paid_on, 1, 7) AS month, SUM(amount) AS collected
  FROM payments GROUP BY month
)
SELECT month, collected, SUM(collected) OVER (ORDER BY month) AS cumulative
FROM monthly;
```

```
2026-01   116000    116000
2026-02   202000    318000
2026-03   362000    680000
2026-04   300000    980000
2026-05   210000   1190000   <- crosses a million here
```

`SUM() OVER (ORDER BY ...)` with no `PARTITION BY` = running total over the whole result. Add `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` for a 3-month rolling average — a question that appears in almost every analytics round.

---

## 7. CTEs instead of nesting

```sql
WITH paid AS (
  SELECT student_id, SUM(amount) AS total FROM payments GROUP BY student_id
),
flagged AS (
  SELECT s.*, COALESCE(p.total, 0) AS total_paid
  FROM students s LEFT JOIN paid p ON s.student_id = p.student_id
)
SELECT batch, COUNT(*) AS n, SUM(total_paid >= 12000) AS fully_paid
FROM flagged GROUP BY batch ORDER BY fully_paid * 1.0 / COUNT(*) ASC;
```

A CTE is a named subquery. Three benefits: you can read it top to bottom, you can reuse it, and in Databricks/Spark it becomes a pipeline stage you can inspect. Write CTEs in interviews — nested subqueries three levels deep read as inexperience.

Note `SUM(total_paid >= 12000)` — SQLite and Databricks both treat a boolean as 0/1. In Postgres you need `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`.

---

## 8. Practice

```bash
cd 13-mlops/associate-mlops-jd/practice
python lesson02.py
```

Ten queries, ten checks. Write SQL, not pandas.

| Task | Expected |
|---|---|
| 1 students per batch | B1 = 58, six rows |
| 2 attendance ≥ 90 | 19 |
| 3 best city (attendance ≥ 75) | Patna, 77.81 |
| 4 fully paid | 185 |
| 5 underpaid | 55 |
| 6 best month | 2026-03, 362000 |
| 7 top student per batch | Kabir Ranjan, Tanya Yadav, Riya Rai, Uday Sharma, Gaurav Chaudhary, Priya Jha |
| 8 batches below 70% attendance | B5-Weekend, B6-Weekend |
| 9 month crossing ₹10L cumulative | 2026-05 |
| 10 worst collection rate | B5-Weekend |

---

## 9. Why this matters for the JD

The posting asks for "strong ability to write database queries (SQL and NoSQL)" and "experience with Databricks". Databricks is Spark SQL — the queries in this lesson run there almost unchanged. Every feature you build in lessons 05–11 will start as a `GROUP BY` on a warehouse table.

If you can write window functions without looking them up, you clear the SQL round of most data roles. If you cannot, no amount of MLflow saves you.

---

## Summary

- Clause order: `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`
- `LEFT JOIN` when the missing side matters; collapse before joining
- `AVG` ignores NULLs, `COALESCE(x,0)` invents zeros — choose deliberately
- Window functions add columns without collapsing rows; filter them in an outer query
- CTEs for readability and reuse
- `SUM() OVER (ORDER BY ...)` = running total

## Practical Takeaways

1. Always state the grain before writing SQL: one row per what?
2. After any join, `SELECT COUNT(*)` and compare with what you expected
3. Prefer `NOT EXISTS` over `NOT IN` when NULLs are possible
4. Use `ROW_NUMBER` for "top N per group"; use `RANK` when ties matter
5. Write CTEs, name them after the business concept, not `t1`

## Exercises

1. 3-month rolling average of collections.
2. For each city, the batch with the most students (window function, then filter).
3. Students whose attendance is below their batch average.
4. Months where collected money dropped more than 20% from the previous month (`LAG`).
5. Payment mode share per quarter — one query, no Python.
