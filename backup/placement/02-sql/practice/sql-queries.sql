-- SQL Practice: Tables, Inserts, and Complex Queries
-- Run with: sqlite3 practice.db < sql-queries.sql

-- ============================================================
-- SCHEMA DEFINITION
-- ============================================================

DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS assignments;
DROP TABLE IF EXISTS projects;
DROP TABLE IF EXISTS employees;
DROP TABLE IF EXISTS departments;
DROP TABLE IF EXISTS accounts;

CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    total_amount REAL NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL,
    sale_date TEXT NOT NULL,
    amount REAL NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id)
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

CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL
);

INSERT INTO departments VALUES (1, 'Engineering', 'New York');
INSERT INTO departments VALUES (2, 'Marketing', 'San Francisco');
INSERT INTO departments VALUES (3, 'Sales', 'Chicago');
INSERT INTO departments VALUES (4, 'HR', 'New York');
INSERT INTO departments VALUES (5, 'Data Science', 'San Francisco');

INSERT INTO employees VALUES (1, 'Alice', 1, 120000, '2022-03-15');
INSERT INTO employees VALUES (2, 'Bob', 1, 95000, '2023-01-10');
INSERT INTO employees VALUES (3, 'Charlie', 2, 80000, '2021-06-01');
INSERT INTO employees VALUES (4, 'Diana', 5, 135000, '2023-09-20');
INSERT INTO employees VALUES (5, 'Eve', 3, 110000, '2022-11-01');
INSERT INTO employees VALUES (6, 'Frank', 2, 72000, '2024-02-01');
INSERT INTO employees VALUES (7, 'Grace', 3, 95000, '2023-07-15');
INSERT INTO employees VALUES (8, 'Henry', 4, 65000, '2024-01-10');
INSERT INTO employees VALUES (9, 'Ivy', 5, 150000, '2021-08-01');
INSERT INTO employees VALUES (10, 'Jack', 1, 88000, '2024-03-01');

INSERT INTO customers VALUES (1, 'John Doe', 'john@email.com', 'New York');
INSERT INTO customers VALUES (2, 'Jane Smith', 'jane@email.com', 'Los Angeles');
INSERT INTO customers VALUES (3, 'Bob Wilson', 'bob@email.com', 'Chicago');
INSERT INTO customers VALUES (4, 'Alice Brown', 'alice@email.com', 'New York');
INSERT INTO customers VALUES (5, 'Charlie Davis', 'charlie@email.com', 'San Francisco');
INSERT INTO customers VALUES (6, 'No Orders', 'noorders@email.com', 'Miami');

INSERT INTO orders VALUES (1, 1, '2024-01-10', 250.00);
INSERT INTO orders VALUES (2, 2, '2024-01-15', 180.00);
INSERT INTO orders VALUES (3, 1, '2024-02-01', 450.00);
INSERT INTO orders VALUES (4, 3, '2024-02-10', 120.00);
INSERT INTO orders VALUES (5, 2, '2024-03-01', 990.00);
INSERT INTO orders VALUES (6, 4, '2024-03-15', 75.00);
INSERT INTO orders VALUES (7, 1, '2024-04-01', 320.00);
INSERT INTO orders VALUES (8, 5, '2024-04-10', 1500.00);
INSERT INTO orders VALUES (9, 3, '2024-05-01', 200.00);
INSERT INTO orders VALUES (10, 4, '2024-05-20', 110.00);
INSERT INTO orders VALUES (11, 2, '2024-06-01', 430.00);
INSERT INTO orders VALUES (12, 1, '2024-06-15', 600.00);

INSERT INTO products VALUES (1, 'Laptop', 'Electronics', 1200.00);
INSERT INTO products VALUES (2, 'Mouse', 'Electronics', 25.00);
INSERT INTO products VALUES (3, 'Keyboard', 'Electronics', 75.00);
INSERT INTO products VALUES (4, 'Desk Chair', 'Furniture', 350.00);
INSERT INTO products VALUES (5, 'Monitor', 'Electronics', 400.00);
INSERT INTO products VALUES (6, 'Notebook', 'Stationery', 5.00);
INSERT INTO products VALUES (7, 'Pen Set', 'Stationery', 12.00);
INSERT INTO products VALUES (8, 'Desk Lamp', 'Furniture', 45.00);

INSERT INTO order_items VALUES (1, 1, 1);
INSERT INTO order_items VALUES (1, 2, 2);
INSERT INTO order_items VALUES (2, 3, 1);
INSERT INTO order_items VALUES (2, 6, 5);
INSERT INTO order_items VALUES (3, 4, 1);
INSERT INTO order_items VALUES (3, 8, 2);
INSERT INTO order_items VALUES (4, 7, 3);
INSERT INTO order_items VALUES (5, 1, 1);
INSERT INTO order_items VALUES (5, 5, 2);
INSERT INTO order_items VALUES (6, 2, 1);
INSERT INTO order_items VALUES (7, 4, 1);
INSERT INTO order_items VALUES (8, 1, 2);
INSERT INTO order_items VALUES (8, 5, 1);
INSERT INTO order_items VALUES (9, 6, 10);
INSERT INTO order_items VALUES (10, 7, 2);
INSERT INTO order_items VALUES (11, 3, 2);
INSERT INTO order_items VALUES (11, 2, 3);
INSERT INTO order_items VALUES (12, 4, 2);

INSERT INTO sales VALUES (1, 1, '2024-01-05', 1200.00);
INSERT INTO sales VALUES (2, 2, '2024-01-06', 50.00);
INSERT INTO sales VALUES (3, 1, '2024-01-15', 2400.00);
INSERT INTO sales VALUES (4, 3, '2024-02-01', 150.00);
INSERT INTO sales VALUES (5, 4, '2024-02-10', 350.00);
INSERT INTO sales VALUES (6, 5, '2024-02-20', 800.00);
INSERT INTO sales VALUES (7, 1, '2024-03-01', 1200.00);
INSERT INTO sales VALUES (8, 2, '2024-03-05', 75.00);
INSERT INTO sales VALUES (9, 3, '2024-03-15', 225.00);
INSERT INTO sales VALUES (10, 4, '2024-04-01', 700.00);
INSERT INTO sales VALUES (11, 5, '2024-04-10', 400.00);
INSERT INTO sales VALUES (12, 1, '2024-04-20', 3600.00);
INSERT INTO sales VALUES (13, 6, '2024-05-01', 50.00);
INSERT INTO sales VALUES (14, 7, '2024-05-15', 24.00);
INSERT INTO sales VALUES (15, 8, '2024-06-01', 90.00);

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

INSERT INTO accounts VALUES (1, 'Alice', 5000);
INSERT INTO accounts VALUES (2, 'Bob', 3000);

-- ============================================================
-- 1. BASIC QUERIES
-- ============================================================

-- Employees with salary > 100000
SELECT emp_id, name, salary FROM employees WHERE salary > 100000 ORDER BY salary DESC;

-- Customers from New York or Chicago
SELECT id, name, city FROM customers WHERE city IN ('New York', 'Chicago') ORDER BY name;

-- Top 3 most expensive products
SELECT id, name, price FROM products ORDER BY price DESC LIMIT 3;

-- Employees hired in 2023 sorted by hire date
SELECT name, hire_date FROM employees WHERE hire_date LIKE '2023%' ORDER BY hire_date;

-- Orders with total_amount between 200 and 500
SELECT id, customer_id, total_amount FROM orders WHERE total_amount BETWEEN 200 AND 500;

-- Products whose name contains 'book'
SELECT id, name, price FROM products WHERE name LIKE '%ook%';

-- ============================================================
-- 2. JOINS
-- ============================================================

-- Employees with their department names
SELECT e.name, d.name AS department FROM employees e JOIN departments d ON e.department_id = d.id;

-- All departments with employee count (LEFT JOIN)
SELECT d.name, COUNT(e.emp_id) AS emp_count FROM departments d LEFT JOIN employees e ON d.id = e.department_id GROUP BY d.id, d.name;

-- Customers with no orders
SELECT c.name, c.email FROM customers c LEFT JOIN orders o ON c.id = o.customer_id WHERE o.id IS NULL;

-- Orders with customer info
SELECT o.id, c.name, o.total_amount, o.order_date FROM orders o JOIN customers c ON o.customer_id = c.id;

-- Products that have never been ordered
SELECT p.name, p.category FROM products p LEFT JOIN order_items oi ON p.id = oi.product_id WHERE oi.product_id IS NULL;

-- Employees in same department as Alice (SELF JOIN)
SELECT e2.name, d.name AS department FROM employees e1 JOIN employees e2 ON e1.department_id = e2.department_id AND e1.emp_id <> e2.emp_id JOIN departments d ON e2.department_id = d.id WHERE e1.name = 'Alice';

-- Pairs of employees in same department
SELECT e1.name AS emp1, e2.name AS emp2, d.name FROM employees e1 JOIN employees e2 ON e1.department_id = e2.department_id AND e1.emp_id < e2.emp_id JOIN departments d ON e1.department_id = d.id;

-- Employees with salary above department average
SELECT e.name, e.salary, d.name, dept_avg.avg_salary FROM employees e JOIN departments d ON e.department_id = d.id JOIN (SELECT department_id, AVG(salary) AS avg_salary FROM employees GROUP BY department_id) dept_avg ON e.department_id = dept_avg.department_id WHERE e.salary > dept_avg.avg_salary;

-- Total salary cost per department
SELECT d.name, ROUND(SUM(e.salary), 2) AS total_salary, COUNT(*) AS emp_count FROM employees e JOIN departments d ON e.department_id = d.id GROUP BY d.id, d.name ORDER BY total_salary DESC;

-- Employees with their active projects
SELECT e.name, p.name AS project, a.role, a.hours_worked FROM employees e JOIN assignments a ON e.emp_id = a.emp_id JOIN projects p ON a.project_id = p.project_id WHERE p.end_date IS NULL ORDER BY a.hours_worked DESC;

-- ============================================================
-- 3. AGGREGATE FUNCTIONS
-- ============================================================

-- Total employees
SELECT COUNT(*) AS total_employees FROM employees;

-- Average, max, min salary
SELECT AVG(salary) AS avg_salary, MAX(salary) AS max_salary, MIN(salary) AS min_salary FROM employees;

-- Total revenue from all orders
SELECT SUM(total_amount) AS total_revenue FROM orders;

-- Order count per customer
SELECT customer_id, COUNT(*) AS order_count FROM orders GROUP BY customer_id;

-- Average order amount per customer
SELECT customer_id, AVG(total_amount) AS avg_amount FROM orders GROUP BY customer_id;

-- Departments with avg salary > 90000
SELECT d.name, AVG(e.salary) AS avg_salary FROM employees e JOIN departments d ON e.department_id = d.id GROUP BY d.id, d.name HAVING AVG(e.salary) > 90000;

-- Products per category with price > 50
SELECT category, COUNT(*) AS count FROM products WHERE price > 50 GROUP BY category;

-- Total sales per product
SELECT p.name, SUM(s.amount) AS total_sales FROM products p JOIN sales s ON p.id = s.product_id GROUP BY p.id, p.name ORDER BY total_sales DESC;

-- ============================================================
-- 4. SUBQUERIES
-- ============================================================

-- Employees whose department is in New York
SELECT e.name FROM employees e WHERE e.department_id IN (SELECT id FROM departments WHERE location = 'New York');

-- Customers who placed at least one order
SELECT c.name, c.email FROM customers c WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id);

-- Employees earning more than average
SELECT name, salary FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);

-- Most expensive product per category
SELECT p1.category, p1.name, p1.price FROM products p1 WHERE p1.price = (SELECT MAX(p2.price) FROM products p2 WHERE p2.category = p1.category);

-- Departments with no employees
SELECT name FROM departments d WHERE NOT EXISTS (SELECT 1 FROM employees e WHERE e.department_id = d.id);

-- Third highest salary
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 2;

-- Products never ordered
SELECT id, name FROM products WHERE id NOT IN (SELECT DISTINCT product_id FROM order_items);

-- ============================================================
-- 5. WINDOW FUNCTIONS
-- ============================================================

-- Row number by salary descending
SELECT ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num, name, salary FROM employees;

-- Rank within department
SELECT name, d.name AS department, salary, RANK() OVER (PARTITION BY e.department_id ORDER BY salary DESC) AS dept_rank FROM employees e JOIN departments d ON e.department_id = d.id;

-- Dense rank for top salaries
SELECT name, salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank FROM employees;

-- Salary quartiles
SELECT name, salary, NTILE(4) OVER (ORDER BY salary) AS quartile FROM employees;

-- LAG and LEAD salary comparison
SELECT name, salary, LAG(salary) OVER (ORDER BY salary) AS prev_salary, LEAD(salary) OVER (ORDER BY salary) AS next_salary FROM employees;

-- Running total of orders per customer
SELECT customer_id, order_date, total_amount, SUM(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total FROM orders;

-- Moving average of salary
SELECT name, hire_date, salary, AVG(salary) OVER (ORDER BY hire_date ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS moving_avg FROM employees;

-- Rank products within category
SELECT category, name, price, ROW_NUMBER() OVER (PARTITION BY category ORDER BY price DESC) AS rank_in_cat FROM products;

-- Employee rank by salary within department
SELECT name, department, salary, RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank FROM (SELECT e.name, d.name AS department, e.salary FROM employees e JOIN departments d ON e.department_id = d.id);

-- ============================================================
-- 6. CTEs
-- ============================================================

-- Employees above average salary
WITH avg_sal AS (SELECT AVG(salary) AS val FROM employees) SELECT e.name, e.salary FROM employees e, avg_sal WHERE e.salary > avg_sal.val;

-- Department salary stats
WITH dept_stats AS (SELECT department_id, AVG(salary) AS avg_sal, MAX(salary) AS max_sal FROM employees GROUP BY department_id) SELECT d.name, ds.avg_sal, ds.max_sal FROM dept_stats ds JOIN departments d ON ds.department_id = d.id;

-- Generate numbers 1 to 5
WITH RECURSIVE nums(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM nums WHERE n < 5) SELECT n FROM nums;

-- Top 3 products by sales
WITH product_sales AS (SELECT p.name, SUM(s.amount) AS total FROM products p JOIN sales s ON p.id = s.product_id GROUP BY p.id) SELECT name, total FROM product_sales ORDER BY total DESC LIMIT 3;

-- ============================================================
-- 7. INDEXES & PERFORMANCE
-- ============================================================

-- Composite index on employees for department + salary lookups
CREATE INDEX IF NOT EXISTS idx_emp_dept_sal ON employees(department_id, salary);

-- Index on orders for customer + date lookups
CREATE INDEX IF NOT EXISTS idx_orders_cust_date ON orders(customer_id, order_date);

-- Explain a query
EXPLAIN QUERY PLAN SELECT * FROM employees WHERE department_id = 1 AND salary > 90000;

-- ============================================================
-- 8. NORMALIZATION (conceptual examples)
-- ============================================================

-- 1NF: atomic columns, no repeating groups
-- 2NF: no partial dependencies (all non-key cols depend on full PK)
-- 3NF: no transitive dependencies (non-key cols depend only on PK)

-- ============================================================
-- 9. VIEWS & TRANSACTIONS
-- ============================================================

-- Employee details view
CREATE VIEW IF NOT EXISTS v_emp_dept AS SELECT e.emp_id, e.name, e.salary, d.name AS dept, d.location FROM employees e JOIN departments d ON e.department_id = d.id;

-- Monthly sales summary view
CREATE VIEW IF NOT EXISTS v_monthly_sales AS SELECT strftime('%Y-%m', sale_date) AS month, SUM(amount) AS total FROM sales GROUP BY month;

-- Transaction: fund transfer
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 200 WHERE id = 1;
UPDATE accounts SET balance = balance + 200 WHERE id = 2;
COMMIT;

-- ============================================================
-- 10. ADVANCED SCENARIOS
-- ============================================================

-- Pagination: orders 5-8 sorted by date
SELECT id, customer_id, total_amount, order_date FROM orders ORDER BY order_date LIMIT 4 OFFSET 4;

-- Weekend orders
SELECT id, order_date, CASE CAST(strftime('%w', order_date) AS INTEGER) WHEN 0 THEN 'Sunday' WHEN 6 THEN 'Saturday' END AS day FROM orders WHERE CAST(strftime('%w', order_date) AS INTEGER) IN (0, 6);

-- Monthly revenue
SELECT strftime('%Y-%m', order_date) AS month, SUM(total_amount) AS revenue, COUNT(*) AS orders FROM orders GROUP BY month ORDER BY month;

-- Employees hired in last 6 months from a reference date
SELECT name, hire_date FROM employees WHERE hire_date >= DATE('2024-06-01', '-6 months');

-- Products with total quantity sold
SELECT p.name, p.category, COALESCE(SUM(oi.quantity), 0) AS total_qty FROM products p LEFT JOIN order_items oi ON p.id = oi.product_id GROUP BY p.id ORDER BY total_qty DESC;

-- Highest paid employee per department
SELECT d.name, e.name, e.salary FROM employees e JOIN departments d ON e.department_id = d.id WHERE e.salary = (SELECT MAX(e2.salary) FROM employees e2 WHERE e2.department_id = e.department_id);

-- Customers with total spend > 500
SELECT c.name, SUM(o.total_amount) AS total_spent FROM customers c JOIN orders o ON c.id = o.customer_id GROUP BY c.id HAVING total_spent > 500 ORDER BY total_spent DESC;

-- Products that are above their category average price
SELECT p1.name, p1.category, p1.price FROM products p1 WHERE p1.price > (SELECT AVG(p2.price) FROM products p2 WHERE p2.category = p1.category);

-- Running 30-day sales total
SELECT product_id, sale_date, amount, SUM(amount) OVER (PARTITION BY product_id ORDER BY sale_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total FROM sales;

-- Median salary
WITH ordered AS (SELECT salary, ROW_NUMBER() OVER (ORDER BY salary) AS rn, COUNT(*) OVER () AS cnt FROM employees) SELECT AVG(salary) AS median FROM ordered WHERE rn IN ((cnt + 1) / 2, (cnt + 2) / 2);

-- Projects over budget (hours * $100/hr)
SELECT p.name, p.budget, ROUND(SUM(a.hours_worked) * 100, 2) AS estimated_cost, CASE WHEN SUM(a.hours_worked) * 100 > p.budget THEN 'OVER BUDGET' ELSE 'ON TRACK' END AS status FROM projects p JOIN assignments a ON p.project_id = a.project_id GROUP BY p.project_id;

-- Employees working on more than one project
SELECT e.name, COUNT(a.project_id) AS project_count, ROUND(SUM(a.hours_worked), 0) AS total_hours FROM employees e JOIN assignments a ON e.emp_id = a.emp_id GROUP BY e.emp_id HAVING COUNT(a.project_id) > 1 ORDER BY total_hours DESC;

-- Monthly budget burn rate for active projects
SELECT p.name, p.budget, ROUND(SUM(a.hours_worked) * 100.0 / p.budget, 2) AS burn_pct FROM projects p JOIN assignments a ON p.project_id = a.project_id WHERE p.end_date IS NULL GROUP BY p.project_id ORDER BY burn_pct DESC;

-- Duplicate email check
SELECT email, COUNT(*) AS count FROM customers GROUP BY email HAVING COUNT(*) > 1;

-- Top selling product category
SELECT category, SUM(s.amount) AS total_sales FROM products p JOIN sales s ON p.id = s.product_id GROUP BY category ORDER BY total_sales DESC;

-- Customers per city
SELECT city, COUNT(*) AS customer_count FROM customers GROUP BY city ORDER BY customer_count DESC;

-- Employees with salary difference from department average
SELECT e.name, e.salary, AVG(e.salary) OVER (PARTITION BY e.department_id) AS dept_avg, e.salary - AVG(e.salary) OVER (PARTITION BY e.department_id) AS diff FROM employees e;

-- Year-over-year comparison using LAG
SELECT strftime('%Y', sale_date) AS year, SUM(amount) AS total, LAG(SUM(amount)) OVER (ORDER BY strftime('%Y', sale_date)) AS prev_year_total FROM sales GROUP BY year;