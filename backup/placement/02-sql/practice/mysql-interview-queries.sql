-- ============================================================
-- MySQL Interview Query Problems — Full Solutions (30+)
-- Setup tables first, then solve each problem below.
-- Test with:  mysql -u root -p placement < mysql-interview-queries.sql
-- ============================================================

DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;

CREATE TABLE departments (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    department_id INT,
    salary DECIMAL(10,2),
    manager_id INT,
    hire_date DATE
);

CREATE TABLE customers (
    id INT PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE orders (
    id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    amount DECIMAL(10,2)
);

INSERT INTO departments VALUES (1,'Engineering'),(2,'Sales'),(3,'HR');
INSERT INTO employees VALUES
 (1,'Raushan','r@x.com',1,100000,2,'2023-01-15'),
 (2,'Priya','p@x.com',1,120000,NULL,'2022-06-01'),
 (3,'Amit','a@x.com',2,90000,1,'2023-11-20'),
 (4,'Sara','s@x.com',2,80000,1,'2024-02-10'),
 (5,'John','j@x.com',3,70000,2,'2024-01-05'),
 (6,'Raushan','r@x.com',3,60000,2,'2024-03-01');
INSERT INTO customers VALUES (1,'Raushan'),(2,'Priya'),(3,'Nobody');
INSERT INTO orders VALUES
 (1,1,'2024-01-10',500),(2,1,'2024-02-15',300),
 (3,2,'2024-02-20',900),(4,1,'2024-03-05',1200),
 (5,2,'2024-03-10',150),(6,1,'2024-03-15',200);

-- ============================================================
-- Q1. 2nd highest salary
-- ============================================================
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- Alternative (Nth highest with OFFSET):
SELECT DISTINCT salary FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 1;

-- ============================================================
-- Q2. Nth highest salary with window function (modern, most asked)
-- ============================================================
SELECT salary FROM (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS rnk
    FROM employees
) ranked
WHERE rnk = 3;

-- Why DENSE_RANK not RANK: RANK skips after ties (1,1,3); DENSE_RANK doesn't (1,1,2).

-- ============================================================
-- Q3. Employees earning more than their manager (self join)
-- ============================================================
SELECT e.name AS employee, e.salary, m.name AS manager, m.salary AS manager_salary
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE e.salary > m.salary;

-- ============================================================
-- Q4. Duplicate rows by email
-- ============================================================
SELECT email, COUNT(*) AS cnt
FROM employees
GROUP BY email
HAVING COUNT(*) > 1;

-- ============================================================
-- Q5. Delete duplicates, keep smallest id
-- ============================================================
DELETE e1 FROM employees e1
JOIN employees e2
ON e1.email = e2.email AND e1.id > e2.id;

-- ============================================================
-- Q6. Departments with more than 5 employees
-- ============================================================
SELECT department_id, COUNT(*) AS emp_count
FROM employees
GROUP BY department_id
HAVING COUNT(*) > 5;

-- ============================================================
-- Q7. Employees with no department (anti-join pattern)
-- ============================================================
SELECT e.*
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id
WHERE d.id IS NULL;

-- ============================================================
-- Q8. Department with highest total salary payout
-- ============================================================
SELECT department_id, SUM(salary) AS total_salary
FROM employees
GROUP BY department_id
ORDER BY total_salary DESC
LIMIT 1;

-- ============================================================
-- Q9. Employees hired in the last 30 days
-- ============================================================
SELECT * FROM employees
WHERE hire_date >= CURDATE() - INTERVAL 30 DAY;

-- ============================================================
-- Q10. Running total per customer (window function)
-- ============================================================
SELECT customer_id, order_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total
FROM orders;

-- ============================================================
-- Q11. Customers with more than 3 orders in a single month
-- ============================================================
SELECT customer_id, DATE_FORMAT(order_date, '%Y-%m') AS month, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id, DATE_FORMAT(order_date, '%Y-%m')
HAVING COUNT(*) > 3;

-- ============================================================
-- Q12. Top 3 highest-paid employees in EACH department
-- ============================================================
SELECT * FROM (
    SELECT *, DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk
    FROM employees
) ranked
WHERE rnk <= 3;

-- ============================================================
-- Q13. 2nd most recent order for every customer
-- ============================================================
SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
    FROM orders
) ranked
WHERE rn = 2;

-- ============================================================
-- Q14. Customers who NEVER placed an order
-- ============================================================
SELECT c.* FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL;

-- ============================================================
-- Q15. Pivot rows to columns (CASE WHEN + SUM = MySQL pivot)
-- ============================================================
SELECT
    department_id,
    SUM(CASE WHEN YEAR(hire_date) = 2023 THEN salary ELSE 0 END) AS y2023,
    SUM(CASE WHEN YEAR(hire_date) = 2024 THEN salary ELSE 0 END) AS y2024
FROM employees
GROUP BY department_id;

-- ============================================================
-- Q16. Difference between consecutive order amounts (LAG)
-- ============================================================
SELECT customer_id, order_date, amount,
       amount - LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS diff_from_prev
FROM orders;

-- ============================================================
-- Q17. Names starting with 'A' and ending with 'n'
-- ============================================================
SELECT * FROM employees
WHERE name LIKE 'A%n';

-- ============================================================
-- Q18. Departments whose avg salary > company-wide average
-- ============================================================
SELECT department_id, AVG(salary) AS avg_salary
FROM employees
GROUP BY department_id
HAVING AVG(salary) > (SELECT AVG(salary) FROM employees);

-- ============================================================
-- Q19. Longest gap (days) between consecutive orders per customer
-- ============================================================
SELECT customer_id, MAX(gap_days) AS longest_gap
FROM (
    SELECT customer_id,
           DATEDIFF(order_date, LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)) AS gap_days
    FROM orders
) t
GROUP BY customer_id;

-- ============================================================
-- Q20. EXISTS instead of IN (and why)
-- ============================================================
SELECT * FROM employees e
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = e.id
);
-- EXISTS short-circuits on first match; preferred for large subqueries.

-- ============================================================
-- Q21. Median salary (no MEDIAN in MySQL)
-- ============================================================
SELECT AVG(salary) AS median_salary
FROM (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS rn,
           COUNT(*) OVER () AS total_count
    FROM employees
) t
WHERE rn IN (FLOOR((total_count + 1) / 2), CEIL((total_count + 1) / 2));

-- ============================================================
-- Q22. Employees who joined in the same month as their manager
-- ============================================================
SELECT e.name AS employee, m.name AS manager
FROM employees e
JOIN employees m ON e.manager_id = m.id
WHERE MONTH(e.hire_date) = MONTH(m.hire_date);

-- ============================================================
-- Q23. Gaps in a sequence of IDs (missing numbers)
-- ============================================================
SELECT (t1.id + 1) AS gap_start
FROM employees t1
LEFT JOIN employees t2 ON t1.id + 1 = t2.id
WHERE t2.id IS NULL AND t1.id < (SELECT MAX(id) FROM employees);

-- ============================================================
-- Q24. First and last order date per customer
-- ============================================================
SELECT customer_id, MIN(order_date) AS first_order, MAX(order_date) AS last_order
FROM orders
GROUP BY customer_id;

-- ============================================================
-- Q25. Cumulative salary rank per department (RANK vs DENSE_RANK)
-- ============================================================
SELECT name, department_id, salary,
       RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk,
       DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS dense_rnk
FROM employees;

-- ============================================================
-- Q26. Employees whose salary is above department average
-- ============================================================
SELECT e.name, e.salary, e.department_id
FROM employees e
JOIN (
    SELECT department_id, AVG(salary) AS avg_sal
    FROM employees GROUP BY department_id
) d ON e.department_id = d.department_id
WHERE e.salary > d.avg_sal;

-- ============================================================
-- Q27. Find the mode (most frequent salary)
-- ============================================================
SELECT salary FROM employees
GROUP BY salary
ORDER BY COUNT(*) DESC
LIMIT 1;

-- ============================================================
-- Q28. Movers: employees whose salary increased year over year (self join)
-- ============================================================
-- With salary_history(id, employee_id, year, salary):
-- SELECT a.employee_id FROM salary_history a
-- JOIN salary_history b ON a.employee_id = b.employee_id AND b.year = a.year + 1
-- WHERE a.salary > b.salary;

-- ============================================================
-- Q29. Recursive CTE — org hierarchy depth
-- ============================================================
WITH RECURSIVE org AS (
    SELECT id, name, manager_id, 1 AS level
    FROM employees WHERE manager_id IS NULL
    UNION ALL
    SELECT e.id, e.name, e.manager_id, org.level + 1
    FROM employees e JOIN org ON e.manager_id = org.id
)
SELECT * FROM org;

-- ============================================================
-- Q30. EXPLAIN a slow query (diagnosis workflow)
-- ============================================================
EXPLAIN SELECT * FROM employees WHERE department_id = 1;
-- Look for type: ALL (full scan, bad) vs ref/range/const (index used, good).
-- Fix: CREATE INDEX idx_emp_dept ON employees(department_id);
