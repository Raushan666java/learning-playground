"""Generate the practice dataset for lesson 01.

Two tables, because every real MLOps task starts with a join:
  students.csv  - one row per student
  payments.csv  - one row per fee payment (0..3 rows per student)

Deterministic: seed 42. Re-running overwrites both files identically.
"""

from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
HERE = Path(__file__).parent

FIRST = [
    "Aarav", "Aditi", "Amit", "Ananya", "Ankit", "Anjali", "Arjun", "Aryan",
    "Ayush", "Bhavna", "Deepak", "Divya", "Gaurav", "Harsh", "Isha", "Kabir",
    "Kajal", "Karan", "Kritika", "Manish", "Meera", "Mohit", "Neha", "Nikhil",
    "Nisha", "Pankaj", "Pooja", "Pranav", "Priya", "Rahul", "Rakesh", "Ravi",
    "Riya", "Rohan", "Rohit", "Sakshi", "Sandeep", "Saurabh", "Shreya", "Shubham",
    "Simran", "Sneha", "Sumit", "Swati", "Tanya", "Uday", "Varun", "Vikas",
]
LAST = [
    "Kumar", "Singh", "Sharma", "Verma", "Yadav", "Gupta", "Mishra", "Pandey",
    "Jha", "Tiwari", "Rai", "Chaudhary", "Thakur", "Paswan", "Sinha", "Ranjan",
]
BATCHES = ["B1-Morning", "B2-Morning", "B3-Evening", "B4-Evening", "B5-Weekend", "B6-Weekend"]
CITIES = ["Patna", "Gaya", "Muzaffarpur", "Bhagalpur", "Darbhanga"]
BATCH_CITY_WEIGHTS = {
    "B1-Morning": [0.55, 0.15, 0.10, 0.10, 0.10],
    "B2-Morning": [0.45, 0.20, 0.15, 0.10, 0.10],
    "B3-Evening": [0.50, 0.15, 0.15, 0.10, 0.10],
    "B4-Evening": [0.40, 0.20, 0.20, 0.10, 0.10],
    "B5-Weekend": [0.25, 0.20, 0.25, 0.15, 0.15],
    "B6-Weekend": [0.20, 0.25, 0.25, 0.15, 0.15],
}

N = 240
names = [f"{rng.choice(FIRST)} {rng.choice(LAST)}" for _ in range(N)]
batches = rng.choice(BATCHES, size=N, p=[0.22, 0.20, 0.20, 0.16, 0.12, 0.10])
cities = [rng.choice(CITIES, p=BATCH_CITY_WEIGHTS[b]) for b in batches]
enrolled = pd.to_datetime("2026-01-06") + pd.to_timedelta(rng.integers(0, 300, N), unit="D")

# attendance: weekend batches attend less, a real-world pattern
base = np.where(np.char.startswith(batches.astype(str), "B5"), 62, 74)
base = np.where(np.char.startswith(batches.astype(str), "B6"), 58, base)
attendance = np.clip(rng.normal(base, 14, N), 5, 100).round(1)

# test scores correlate with attendance; some are missing entirely
def score(i):
    s = rng.normal(38 + attendance * 0.45, 12, N)
    return np.clip(s, 0, 100).round(1)

t1, t2, t3 = score(1), score(2), score(3)
for arr in (t1, t2, t3):
    arr[rng.random(N) < 0.08] = np.nan

students = pd.DataFrame(
    {
        "student_id": [f"S{i:04d}" for i in range(1, N + 1)],
        "name": names,
        "batch": batches,
        "city": cities,
        "enrolled_on": enrolled,
        "attendance_pct": attendance,
        "test1": t1,
        "test2": t2,
        "test3": t3,
    }
)

# fees: 12,000 total, paid in 1-3 instalments. ~18% have not completed payment.
rows = []
pid = 1
for _, s in students.iterrows():
    full_payer = rng.random() > 0.18
    n_inst = 1 if rng.random() < 0.5 else int(rng.integers(2, 4))
    amounts = [12000] if n_inst == 1 else [4000] * (n_inst - 1) + [12000 - 4000 * (n_inst - 1)]
    if not full_payer:
        amounts = amounts[:-1] if len(amounts) > 1 else [amounts[0] // 2]
    start = s["enrolled_on"] + pd.Timedelta(days=int(rng.integers(0, 20)))
    for k, amt in enumerate(amounts):
        rows.append(
            {
                "payment_id": f"P{pid:05d}",
                "student_id": s["student_id"],
                "paid_on": (start + pd.Timedelta(days=30 * k)).date().isoformat(),
                "amount": int(amt),
                "mode": rng.choice(["UPI", "UPI", "UPI", "Cash", "Card"], p=[0.4, 0.2, 0.15, 0.15, 0.1]),
            }
        )
        pid += 1

payments = pd.DataFrame(rows).sort_values("paid_on").reset_index(drop=True)

students.to_csv(HERE / "students.csv", index=False)
payments.to_csv(HERE / "payments.csv", index=False)

print(f"students.csv  {len(students)} rows, {len(students.columns)} cols")
print(f"payments.csv  {len(payments)} rows, {len(payments.columns)} cols")
print(f"unpaid students: {students.student_id.nunique() - payments.student_id.nunique()}")
