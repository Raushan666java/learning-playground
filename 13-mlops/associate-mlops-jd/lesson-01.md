# Lesson 01 — pandas, the tool you will use every day

**Time:** 90 minutes · **Files:** `data/students.csv`, `data/payments.csv` · **Practice:** `practice/lesson01.py`

---

## Learning Objectives

- Read a CSV into a DataFrame and inspect it without guessing
- Select rows by position, by label, and by condition
- Aggregate with `groupby` — the operation that appears in almost every interview task
- Join two tables and understand what an inner join silently throws away
- Work with dates, rankings and buckets
- Recognise the five pandas mistakes that make interviewers reject candidates

---

## 1. The mental model

A **DataFrame is a table**. A **Series is a column**. Everything you can do in SQL, you can do here — usually with fewer words.

| SQL | pandas |
|---|---|
| `SELECT * FROM t WHERE x > 5` | `df[df.x > 5]` |
| `SELECT city, AVG(y) FROM t GROUP BY city` | `df.groupby("city")["y"].mean()` |
| `JOIN a ON a.id = b.id` | `a.merge(b, on="id")` |
| `ORDER BY y DESC LIMIT 3` | `df.nlargest(3, "y")` |
| `COUNT(*)` | `len(df)` |

The difference that matters: pandas holds the whole table in memory and lets you chain operations. That is why it is fast for 240 rows and dangerous for 240 million.

---

## 2. Read it, then look at it before touching it

```python
import pandas as pd

students = pd.read_csv("data/students.csv", parse_dates=["enrolled_on"])
payments = pd.read_csv("data/payments.csv", parse_dates=["paid_on"])
```

`parse_dates` at read time is not cosmetic. If `enrolled_on` stays a string, `groupby` will sort it alphabetically and `dt.month` will not exist.

Inspect in this order, every single time:

```python
students.shape          # (240, 9)   rows, columns
students.dtypes         # which columns are numbers, which are text
students.head()         # does the data look like what the header claims
students.isna().sum()   # where are the holes
students.describe()     # ranges, and outliers that hint at bad data
```

On this dataset:

```
test1    24   missing
test2    16   missing
test3    24   missing
```

24 students have no `test1` score. If you compute `sum()` instead of `mean()`, those become zeros and your average is wrong by a visible margin. **Missing is not zero.** That distinction is a real interview question.

---

## 3. Selecting rows

```python
students.iloc[0]                      # first row, by position
students.loc[0, "name"]               # row label 0, column "name"
students[students["city"] == "Patna"] # boolean mask
students.loc[students.attendance_pct >= 75, ["name", "test1"]]
```

`query()` is the readable version of a mask and worth knowing:

```python
students.query("city == 'Patna' and attendance_pct >= 75")
```

The rule that saves you hours: **assign through `.loc`, never through a chained expression.**

```python
students[students.attendance_pct < 50]["test1"] = 0   # WRONG - writes to a copy
students.loc[students.attendance_pct < 50, "test1"] = 0  # right
```

The wrong version raises `SettingWithCopyWarning` — or worse, silently does nothing. In pandas 2.x with copy-on-write it simply does nothing. Your code "runs" and your data is unchanged.

---

## 4. groupby — the one operation you must own

The pattern is always: **split → apply → combine.**

```python
students.groupby("batch").size().sort_values(ascending=False)
```

```
B1-Morning    58
B3-Evening    45
B2-Morning    43
B4-Evening    37
B5-Weekend    34
B6-Weekend    23
```

Two aggregations at once, with named output columns:

```python
by_batch = students.groupby("batch").agg(
    students=("student_id", "count"),
    avg_attendance=("attendance_pct", "mean"),
    avg_test1=("test1", "mean"),
)
```

That `name=("column", "function")` form — **named aggregation** — is what you should write in an interview. It produces a clean DataFrame instead of a MultiIndex you then have to flatten.

Filter before you group when the question says "only":

```python
good = students[students.attendance_pct >= 75]
good.groupby("city")["test1"].mean().sort_values(ascending=False)
```

```
Patna          77.81
Darbhanga      77.57
Gaya           76.66
Muzaffarpur    71.96
Bhagalpur      67.96
```

Only 94 of 240 students survive that filter. Always report the denominator — "Patna is best" means nothing if Patna has 3 students.

---

## 5. merge — and the rows it eats

`payments` has 383 rows for 240 students: most students paid in instalments. To answer "how much has each student paid", collapse it first:

```python
paid = payments.groupby("student_id")["amount"].sum()
merged = students.merge(paid, on="student_id", how="left")
```

**`how="left"` is not optional.** The default is `how="inner"`, which keeps only students who appear in `payments`. If someone has paid nothing, an inner join deletes them from your analysis — and those are exactly the students you were hired to find.

Then the business answer:

```python
merged["fully_paid"] = merged["total_paid"] >= 12_000
merged.groupby("batch")["fully_paid"].mean()
```

```
B5-Weekend    0.618
B3-Evening    0.778
B6-Weekend    0.783
B4-Evening    0.784
B1-Morning    0.793
B2-Morning    0.837
```

185 of 240 students have paid in full. Outstanding: **₹3,24,000**. One `groupby` and one `merge` turned a spreadsheet into a decision — chase the weekend batches first.

This is the shape of most "analyse this data" interview tasks. Learn it until you can write it without thinking.

---

## 6. Dates, ranks, buckets

Dates:

```python
payments.groupby(payments.paid_on.dt.to_period("M"))["amount"].sum()
```

`dt.to_period("M")` gives `2026-03`. `dt.month` gives `3` and loses the year — a bug that hides for a year and then bites.

Ranks **inside a group**:

```python
students["avg_test"] = students[["test1", "test2", "test3"]].mean(axis=1)
students["rank_in_batch"] = students.groupby("batch")["avg_test"].rank(ascending=False)
```

`axis=1` means "across columns, per row". `mean` skips NaN by default, so a student missing one test is averaged over two — correct here, and something you should say out loud in an interview.

Buckets:

```python
pd.cut(students.attendance_pct, bins=[0, 50, 75, 100], labels=["<50", "50-74", "75+"])
```

```
<50      22 students   avg 56.80
50-74   125 students   avg 66.73
75+      93 students   avg 74.72
```

A clean monotonic relationship: attendance predicts scores. That is the first sentence of any model you build later — and the reason `attendance_pct` will be your strongest feature in lesson 05.

---

## 7. The five mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Chained assignment | Silent no-op, or a warning | `df.loc[mask, "col"] = value` |
| `inner` merge by default | Rows vanish, especially the interesting ones | Always pass `how=` |
| `sum()` over missing data | NaN becomes 0, averages drift | `mean(skipna=True)` or fill deliberately |
| `apply` with a Python function | 100× slower than vectorised ops | Use built-in ops, `np.where`, or `map` |
| Dates left as strings | Wrong sort order, no `.dt` accessor | `parse_dates` at read time |

---

## 8. Practice

Open `practice/lesson01.py`. Seven tasks, each with a check that tells you if you are right. Run it as often as you like:

```bash
cd 13-mlops/associate-mlops-jd/practice
python lesson01.py
```

Do not open `lesson01_solution.py` until you have passed at least five checks. Reading a solution feels like learning and is not.

Expected answers to aim for:

| Task | Check |
|---|---|
| 1 | `students.shape == (240, 9)`, `test1` has 24 missing |
| 2 | `B1-Morning` has 58 students |
| 3 | Top city (attendance ≥ 75) is `Patna` at 77.81 |
| 4 | 185 students fully paid |
| 5 | Best month is `2026-03` with ₹3,62,000 |
| 6 | 18 rows in the top-3-per-batch table |
| 7 | Bucket means increase: 56.80 → 66.73 → 74.72 |

---

## 9. Why this is lesson one for an MLOps job

The JD asks for pandas, PySpark, SQL and feature pipelines. All four are the same three operations: **filter, group, join** — at different scales. If you can do them fluently on 240 rows, Spark is the same code with a cluster attached, and SQL is the same code with different punctuation.

You cannot monitor a model you cannot join to its predictions. You cannot build features you cannot group. Lesson 02 (scikit-learn) assumes every line here is automatic.

---

## Summary

- DataFrame = table, Series = column; `groupby` = split-apply-combine
- Inspect before computing: shape, dtypes, `isna().sum()`
- `how="inner"` is the default and it is usually wrong
- Missing is not zero
- Assign through `.loc`, rank with `groupby().rank()`, bucket with `pd.cut`
- Report the denominator whenever you filter

## Practical Takeaways

1. Call `parse_dates=` on every date column at read time
2. Write named aggregations — `agg(students=("id", "count"))`
3. After every merge, assert the row count you expected
4. When a number matters, print the count next to the mean
5. If you are writing a `for` loop over rows, stop and find the vectorised version

## Exercises

1. Which batch has the widest spread in `attendance_pct`? (`std`)
2. How many students paid in exactly one instalment?
3. What share of each city's students has never missed a test? (all three non-null)
4. Which payment `mode` collects the most money per transaction?
5. Build a table: batch × city, count of fully-paid students. Where is the worst cell with at least 5 students?
