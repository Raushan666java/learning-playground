"""Lesson 01 practice - pandas fundamentals.

Run:  python lesson01.py

Fill in each TODO. The checks at the bottom tell you if you are right.
Do not edit the checks.
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data"

students = pd.read_csv(DATA / "students.csv", parse_dates=["enrolled_on"])
payments = pd.read_csv(DATA / "payments.csv", parse_dates=["paid_on"])

FEES = 12_000


# ---------------------------------------------------------------- task 1
# Inspect the data. Do not compute anything yet.
#   task1_shape    -> a tuple: students.shape
#   task1_missing  -> how many values are missing in the "test1" column
task1_shape = None
task1_missing = None


# ---------------------------------------------------------------- task 2
# Students per batch, largest first.
#   task2 -> a Series indexed by batch name, values = count
task2 = None


# ---------------------------------------------------------------- task 3
# Average test1 per city, but only students with attendance_pct >= 75.
#   task3       -> a Series, sorted descending
#   task3_denom -> how many students are in the filtered set
task3 = None
task3_denom = None


# ---------------------------------------------------------------- task 4
# Fee collection. Merge payments up to student level first, using a LEFT join.
#   task4_fully_paid -> how many students have paid >= 12_000 in total
#   task4_outstanding -> total rupees unpaid across all students
paid = None          # hint: payments.groupby("student_id")["amount"].sum()
merged = None        # hint: students.merge(paid, on="student_id", how="left")
task4_fully_paid = None
task4_outstanding = None


# ---------------------------------------------------------------- task 5
# Money collected per calendar month.
#   task5 -> a Series indexed by month (2026-01, 2026-02, ...)
task5 = None


# ---------------------------------------------------------------- task 6
# Average of test1..test3 per student (skipping missing), then rank each
# student inside their batch, best = 1.
#   task6 -> DataFrame with columns batch, name, avg_test, rank_in_batch,
#            containing only the top 3 from every batch (18 rows total)
students["avg_test"] = None
students["rank_in_batch"] = None
task6 = None


# ---------------------------------------------------------------- task 7
# Bucket attendance into <50, 50-74, 75+ and show the average test score in
# each bucket, plus how many students are in it.
#   task7 -> DataFrame indexed by bucket, columns count and mean
students["att_bucket"] = None
task7 = None


# =============================================================== checks
def run(label, fn):
    try:
        ok, detail = fn()
    except Exception as e:  # noqa: BLE001 - a failing check must not stop the rest
        ok, detail = False, f"{type(e).__name__}: {e}"
    print(f"[{'PASS' if ok else 'FAIL'}] {label}" + (f"  -> {detail}" if detail else ""))


run("1 shape", lambda: (task1_shape == (240, 9), task1_shape))
run("1 missing", lambda: (task1_missing == 24, task1_missing))
run("2 per batch", lambda: (abs(task2["B1-Morning"] - 58) < 1 and len(task2) == 6, task2.to_dict() if task2 is not None else None))
run("3 top city", lambda: (task3.index[0] == "Patna" and abs(task3.iloc[0] - 77.81) < 0.5, f"{task3.index[0]} {task3.iloc[0]:.2f}"))
run("3 denominator", lambda: (task3_denom == 94, task3_denom))
run("4 fully paid", lambda: (task4_fully_paid == 185, task4_fully_paid))
run("4 outstanding", lambda: (abs(task4_outstanding - 324_000) < 1000, task4_outstanding))
run("5 best month", lambda: (str(task5.idxmax()) == "2026-03", f"{task5.idxmax()} Rs {task5.max():,.0f}"))
run("6 top3 per batch", lambda: (len(task6) == 18, len(task6)))
run("7 buckets", lambda: (list(task7["mean"].round(1)) == [56.8, 66.7, 74.7], list(task7["mean"].round(1))))
