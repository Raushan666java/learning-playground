"""Lesson 01 - solution. Run from this folder:  python lesson01_solution.py

Every answer is one or two pandas calls. If yours is a for-loop, it works but
it is not the answer an interviewer is looking for.
"""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent.parent / "data"
students = pd.read_csv(DATA / "students.csv", parse_dates=["enrolled_on"])
payments = pd.read_csv(DATA / "payments.csv", parse_dates=["paid_on"])

FEES = 12_000

print("=" * 60)
print("1. Shape, dtypes, missing values")
print("=" * 60)
print("students:", students.shape, " payments:", payments.shape)
print(students.dtypes.to_string())
print("\nmissing per column:\n" + students.isna().sum().to_string())

print("\n" + "=" * 60)
print("2. Students per batch")
print("=" * 60)
print(students.groupby("batch").size().sort_values(ascending=False).to_string())

print("\n" + "=" * 60)
print("3. Mean test1 by city, attendance >= 75")
print("=" * 60)
good = students[students["attendance_pct"] >= 75]
print(good.groupby("city")["test1"].mean().round(2).sort_values(ascending=False).to_string())
print(f"\nstudents in this filtered set: {len(good)} of {len(students)}")

print("\n" + "=" * 60)
print("4. Fee collection by batch")
print("=" * 60)
paid = payments.groupby("student_id")["amount"].sum().rename("total_paid")
merged = students.merge(paid, on="student_id", how="left").fillna({"total_paid": 0})
merged["fully_paid"] = merged["total_paid"] >= FEES
by_batch = merged.groupby("batch").agg(
    students=("student_id", "count"),
    fully_paid=("fully_paid", "sum"),
    collected=("total_paid", "sum"),
)
by_batch["collection_rate_%"] = (by_batch["fully_paid"] / by_batch["students"] * 100).round(1)
by_batch["outstanding"] = by_batch["students"] * FEES - by_batch["collected"]
print(by_batch.sort_values("collection_rate_%").to_string())
print(f"\nstudents fully paid: {merged['fully_paid'].sum()} / {len(merged)}")
print(f"money still on the table: Rs {by_batch['outstanding'].sum():,}")

print("\n" + "=" * 60)
print("5. Fees collected per month")
print("=" * 60)
monthly = payments.groupby(payments["paid_on"].dt.to_period("M"))["amount"].sum()
print(monthly.to_string())
print(f"\nbest month: {monthly.idxmax()} with Rs {monthly.max():,}")

print("\n" + "=" * 60)
print("6. Test average + rank inside batch")
print("=" * 60)
students["avg_test"] = students[["test1", "test2", "test3"]].mean(axis=1).round(1)
students["rank_in_batch"] = students.groupby("batch")["avg_test"].rank(
    ascending=False, method="min"
)
top3 = students[students["rank_in_batch"] <= 3].sort_values(["batch", "rank_in_batch"])
print(top3[["batch", "name", "avg_test", "rank_in_batch", "attendance_pct"]].to_string(index=False))

print("\n" + "=" * 60)
print("7. Attendance bucket vs test average")
print("=" * 60)
students["att_bucket"] = pd.cut(
    students["attendance_pct"],
    bins=[0, 50, 75, 100],
    labels=["<50", "50-74", "75+"],
    include_lowest=True,
)
print(
    students.groupby("att_bucket", observed=True)["avg_test"]
    .agg(["count", "mean"])
    .round(2)
    .to_string()
)
