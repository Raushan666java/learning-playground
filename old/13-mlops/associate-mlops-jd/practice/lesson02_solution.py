"""Lesson 02 - solution. Run:  python lesson02_solution.py"""

from db import build_db, q

engine = build_db()

Q1 = """
SELECT batch, COUNT(*) AS students
FROM students
GROUP BY batch
ORDER BY students DESC;
"""

Q2 = """
SELECT COUNT(*) FROM students WHERE attendance_pct >= 90;
"""

Q3 = """
SELECT city, ROUND(AVG(test1), 2) AS avg_test1
FROM students
WHERE attendance_pct >= 75
GROUP BY city
ORDER BY avg_test1 DESC;
"""

Q4 = """
SELECT COUNT(*) FROM (
    SELECT student_id FROM payments GROUP BY student_id HAVING SUM(amount) >= 12000
);
"""

Q5 = """
SELECT COUNT(*) FROM (
    SELECT student_id FROM payments GROUP BY student_id HAVING SUM(amount) < 12000
);
"""

Q6 = """
SELECT substr(paid_on, 1, 7) AS month, SUM(amount) AS collected
FROM payments
GROUP BY month
ORDER BY month;
"""

# SQL has no mean(axis=1): sum the non-null values, divide by the count of
# non-null columns. COALESCE(...,0) protects the sum, the IS NOT NULL sum
# protects the denominator.
Q7 = """
WITH scored AS (
    SELECT batch, name,
        ROUND(
            (COALESCE(test1, 0) + COALESCE(test2, 0) + COALESCE(test3, 0)) * 1.0
            / ((test1 IS NOT NULL) + (test2 IS NOT NULL) + (test3 IS NOT NULL)),
        1) AS avg_test
    FROM students
),
ranked AS (
    SELECT batch, name, avg_test,
           ROW_NUMBER() OVER (PARTITION BY batch ORDER BY avg_test DESC) AS rn
    FROM scored
)
SELECT batch, name, avg_test FROM ranked WHERE rn = 1 ORDER BY batch;
"""

Q8 = """
SELECT batch, ROUND(AVG(attendance_pct), 1) AS avg_attendance
FROM students
GROUP BY batch
HAVING AVG(attendance_pct) < 70
ORDER BY avg_attendance;
"""

Q9 = """
WITH monthly AS (
    SELECT substr(paid_on, 1, 7) AS month, SUM(amount) AS collected
    FROM payments GROUP BY month
)
SELECT month, SUM(collected) OVER (ORDER BY month) AS cumulative
FROM monthly
ORDER BY month;
"""

Q10 = """
WITH paid AS (
    SELECT student_id, SUM(amount) AS total FROM payments GROUP BY student_id
),
flagged AS (
    SELECT s.batch, COALESCE(p.total, 0) AS total_paid
    FROM students s LEFT JOIN paid p ON s.student_id = p.student_id
)
SELECT batch,
       COUNT(*) AS students,
       SUM(CASE WHEN total_paid >= 12000 THEN 1 ELSE 0 END) AS fully_paid,
       ROUND(SUM(CASE WHEN total_paid >= 12000 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS rate_pct
FROM flagged
GROUP BY batch
ORDER BY rate_pct ASC;
"""

if __name__ == "__main__":
    for name, sql in [("Q1", Q1), ("Q3", Q3), ("Q6", Q6), ("Q7", Q7), ("Q9", Q9), ("Q10", Q10)]:
        print(f"\n--- {name} ---")
        for row in q(engine, sql):
            print("   ", tuple(row))
