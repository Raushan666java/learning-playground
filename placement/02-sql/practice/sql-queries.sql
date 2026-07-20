-- SQL Practice: Tables, Inserts, and Complex Queries
-- Run with: sqlite3 practice.db < sql-queries.sql

CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS projects (
    project_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    budget REAL NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT
);

CREATE TABLE IF NOT EXISTS assignments (
    assignment_id INTEGER PRIMARY KEY,
    emp_id INTEGER NOT NULL,
    project_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    hours_worked REAL DEFAULT 0,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id),
    FOREIGN KEY (project_id) REFERENCES projects(project_id)
);

INSERT INTO employees VALUES (1, 'Alice', 'Engineering', 120000, '2022-03-15');
INSERT INTO employees VALUES (2, 'Bob', 'Engineering', 95000, '2023-01-10');
INSERT INTO employees VALUES (3, 'Charlie', 'Marketing', 80000, '2021-06-01');
INSERT INTO employees VALUES (4, 'Diana', 'Data Science', 135000, '2023-09-20');
INSERT INTO employees VALUES (5, 'Eve', 'Engineering', 110000, '2022-11-01');

INSERT INTO projects VALUES (1, 'AI Platform', 500000, '2024-01-01', NULL);
INSERT INTO projects VALUES (2, 'Data Migration', 200000, '2023-06-01', '2024-03-01');
INSERT INTO projects VALUES (3, 'Marketing Site', 75000, '2024-02-15', '2024-08-30');
INSERT INTO projects VALUES (4, 'ML Pipeline', 350000, '2024-04-01', NULL);

INSERT INTO assignments VALUES (1, 1, 1, 'Lead', 480);
INSERT INTO assignments VALUES (2, 2, 1, 'Developer', 320);
INSERT INTO assignments VALUES (3, 4, 4, 'Lead', 200);
INSERT INTO assignments VALUES (4, 5, 1, 'Developer', 160);
INSERT INTO assignments VALUES (5, 3, 3, 'Manager', 120);
INSERT INTO assignments VALUES (6, 4, 1, 'Consultant', 80);
INSERT INTO assignments VALUES (7, 1, 4, 'Consultant', 40);

-- Total salary cost per department
SELECT department, ROUND(SUM(salary), 2) AS total_salary, COUNT(*) AS emp_count
FROM employees
GROUP BY department
ORDER BY total_salary DESC;

-- Employees with their active projects (LEFT JOIN)
SELECT e.name, p.name AS project, a.role, a.hours_worked
FROM employees e
JOIN assignments a ON e.emp_id = a.emp_id
JOIN projects p ON a.project_id = p.project_id
WHERE p.end_date IS NULL
ORDER BY a.hours_worked DESC;

-- Employees working on more than one project
SELECT e.name, COUNT(a.project_id) AS project_count, ROUND(SUM(a.hours_worked), 0) AS total_hours
FROM employees e
JOIN assignments a ON e.emp_id = a.emp_id
GROUP BY e.emp_id
HAVING COUNT(a.project_id) > 1
ORDER BY total_hours DESC;

-- Monthly budget burn rate for active projects
SELECT p.name, p.budget, ROUND(SUM(a.hours_worked) * 100.0 / p.budget, 2) AS burn_pct
FROM projects p
JOIN assignments a ON p.project_id = a.project_id
WHERE p.end_date IS NULL
GROUP BY p.project_id
ORDER BY burn_pct DESC;

-- Employee rank by salary within department
SELECT name, department, salary,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank
FROM employees;

-- Projects over budget estimate (hours * $100/hr)
SELECT p.name, p.budget,
    ROUND(SUM(a.hours_worked) * 100, 2) AS estimated_cost,
    CASE WHEN SUM(a.hours_worked) * 100 > p.budget THEN 'OVER BUDGET' ELSE 'ON TRACK' END AS status
FROM projects p
JOIN assignments a ON p.project_id = a.project_id
GROUP BY p.project_id;
