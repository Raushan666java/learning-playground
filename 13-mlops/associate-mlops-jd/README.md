# Associate ML Ops Engineer — JD-driven track

Built for one specific posting: *Associate - ML Ops Engineer* (Databricks, MLflow, Spark, Kafka, Flask/SQL).

Not a general MLOps curriculum. Every chapter exists because a line in that JD asked for it, and every chapter ends with something running on your machine that you can show in an interview.

---

## How to use this

1. Read the lesson (60–90 min).
2. Do the practice file until every check prints `PASS`.
3. Only then open the solution.
4. Commit. One folder per lesson, one commit per lesson.

```bash
cd 13-mlops/associate-mlops-jd/practice
python lesson01.py        # your work
```

Rules that make this work:

- **Never read a solution before 5 passing checks.** Reading feels like learning; typing does not.
- **2 hours a day beats 10 hours on Sunday.** This track is 8 weeks at 2 h/day.
- **Every lesson produces a file you keep.** By week 8 they combine into the capstone.

---

## The 8 weeks

| Week | Lesson | JD line it answers | Output |
|---|---|---|---|
| 1 | 01 pandas | "Pandas, analytical problems" | 7 verified analyses |
| 1 | 02 SQL + window functions | "Strong ability to write database queries" | 25 queries on the same data |
| 2 | 03 Python OOP + typing | "Core OOP, software engineering principles" | A `FeaturePipeline` class |
| 2 | 04 Flask/FastAPI basics | "RESTful APIs using Python frameworks" | `/predict` endpoint |
| 3 | 05 scikit-learn pipelines | "Build analytics models" | Churn model + tests |
| 3 | 06 Testing + Git/CI | "CI/CD practices" | GitHub Actions green |
| 4 | 07 MLflow tracking + registry | "Experience with MLflow" | 5 runs, `champion` alias |
| 4–5 | 08 Databricks Free Edition | "Experience with Databricks" | Bronze/silver/gold on Delta |
| 5 | 09 PySpark internals | "PySpark" | Skew + shuffle experiments |
| 6 | 10 Kafka + Structured Streaming | "Kafka streaming and batch" | Streaming ingest to Delta |
| 6 | 11 Model monitoring + drift | "Monitoring model performance" | PSI alert firing |
| 7 | 12 Docker + deployment | "Deploying models in production" | Container on a public URL |
| 7 | 13 Multiprocessing, queues, async | "Multiprocessing, async, event-driven" | Worker queue demo |
| 8 | 14 Capstone | almost every line | `mlops-demand-forecast` repo |
| 8 | 15 The assessment | — | 90-minute mock, cold |

---

## Progress

- [ ] 01 pandas — `practice/lesson01.py` all PASS
- [ ] 02 SQL + window functions — `practice/lesson02.py` all PASS
- [ ] 03 OOP + typing
- [ ] 04 API
- [ ] 05 scikit-learn
- [ ] 06 CI
- [ ] 07 MLflow
- [ ] 08 Databricks
- [ ] 09 PySpark
- [ ] 10 Kafka
- [ ] 11 monitoring
- [ ] 12 Docker
- [ ] 13 concurrency
- [ ] 14 capstone
- [ ] 15 mock assessment

---

## Honest notes on the JD

- **"1+ years experience"** is a wishlist. Freshers with a public working pipeline get interviews; freshers with certificates do not.
- **Databricks + Kafka are the real gate.** Both are free to learn: Databricks Free Edition, and Kafka in Docker. You cannot fake them in a technical round.
- **Docker is not listed but is assumed.** It appears in week 7 only because weeks 1–6 teach the things you containerise.
- **No Kubernetes.** This JD does not mention it. Skip it and put the hours into Spark.

---

## Dataset

`data/make_data.py` regenerates `students.csv` (240 rows) and `payments.csv` (383 rows) with a fixed seed. It is a coaching institute: students, batches, attendance, three tests, fees paid in instalments.

Chosen deliberately. You understand this domain without explanation, so the pandas lessons stay about pandas, and the same tables carry through to SQL, feature engineering, model training and drift detection later in the track.
