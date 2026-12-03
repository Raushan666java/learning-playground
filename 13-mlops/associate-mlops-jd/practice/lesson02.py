"""Lesson 02 practice - SQL.

Run:  python lesson02.py

Write real SQL in each Q__ string. The checks at the bottom run your query and
compare the result. Do not edit the checks.

Tables
  students(student_id, name, batch, city, enrolled_on, attendance_pct, test1, test2, test3)
  payments(payment_id, student_id, paid_on, amount, mode)
"""

from db import build_db, q

engine = build_db()


# ---------------------------------------------------------------- Q1
# Students per batch, largest first. Two columns: batch, students.
Q1 = """
SELECT 'WRITE YOUR QUERY HERE';
"""


# ---------------------------------------------------------------- Q2
# How many students have attendance_pct >= 90? One column, one row.
Q2 = """
SELECT 0;
"""


# ---------------------------------------------------------------- Q3
# Average test1 per city, only students with attendance_pct >= 75.
# Two columns (city, avg_test1), sorted best first.
Q3 = """
SELECT 'x', 0;
"""


# ---------------------------------------------------------------- Q4
# How many students have paid 12000 or more in total? One number.
# Hint: GROUP BY student_id inside a subquery, then COUNT outside.
Q4 = """
SELECT 0;
"""


# ---------------------------------------------------------------- Q5
# How many students have paid LESS than 12000 in total? One number.
Q5 = """
SELECT 0;
"""


# ---------------------------------------------------------------- Q6
# Money collected per month. Two columns: month (YYYY-MM), collected.
# Bonus: the check only looks at the best month.
Q6 = """
SELECT 'x', 0;
"""


# ---------------------------------------------------------------- Q7
# The top student in each batch by the average of their three tests.
# Three columns: batch, name, avg_test.
# Careful: SQL has no mean(axis=1). Missing tests must be skipped, not zeroed.
Q7 = """
SELECT 'x', 'y', 0;
"""


# ---------------------------------------------------------------- Q8
# Batches with average attendance below 70. Two columns: batch, avg_attendance.
Q8 = """
SELECT 'x', 0;
"""


# ---------------------------------------------------------------- Q9
# Cumulative money collected per month. Two columns: month, cumulative.
# The check finds the first month where cumulative >= 1000000.
Q9 = """
SELECT 'x', 0;
"""


# ---------------------------------------------------------------- Q10
# Collection rate per batch: students, fully_paid, rate_pct. Worst rate first.
# rate_pct = fully_paid * 100.0 / students
Q10 = """
SELECT 'x', 0, 0;
"""


# =============================================================== checks
def run(label, fn):
    try:
        ok, detail = fn()
    except Exception as e:  # noqa: BLE001
        ok, detail = False, f"{type(e).__name__}: {e}"
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  -> {detail}" if detail else ""))


run("Q1 per batch", lambda: (q(engine, Q1)[0] == ("B1-Morning", 58) and len(q(engine, Q1)) == 6, q(engine, Q1)[:2]))
run("Q2 attendance>=90", lambda: (q(engine, Q2)[0][0] == 19, q(engine, Q2)[0][0]))
run("Q3 best city", lambda: (q(engine, Q3)[0][0] == "Patna" and abs(q(engine, Q3)[0][1] - 77.81) < 0.05, q(engine, Q3)[0]))
run("Q4 fully paid", lambda: (q(engine, Q4)[0][0] == 185, q(engine, Q4)[0][0]))
run("Q5 underpaid", lambda: (q(engine, Q5)[0][0] == 55, q(engine, Q5)[0][0]))
run("Q6 best month", lambda: (max(q(engine, Q6), key=lambda r: r[1]) == ("2026-03", 362000), max(q(engine, Q6), key=lambda r: r[1])))
run(
    "Q7 top per batch",
    lambda: (
        {r[1] for r in q(engine, Q7)}
        == {"Kabir Ranjan", "Tanya Yadav", "Riya Rai", "Uday Sharma", "Gaurav Chaudhary", "Priya Jha"},
        sorted(r[1] for r in q(engine, Q7)),
    ),
)
run("Q8 low attendance", lambda: ({r[0] for r in q(engine, Q8)} == {"B5-Weekend", "B6-Weekend"}, [r[0] for r in q(engine, Q8)]))
run(
    "Q9 million month",
    lambda: (
        next(r[0] for r in q(engine, Q9) if r[1] >= 1_000_000) == "2026-05",
        [r for r in q(engine, Q9) if r[1] >= 1_000_000][:1],
    ),
)
run("Q10 worst rate", lambda: (q(engine, Q10)[0][0] == "B5-Weekend" and abs(q(engine, Q10)[0][3] - 61.8) < 0.1, q(engine, Q10)[0]))
