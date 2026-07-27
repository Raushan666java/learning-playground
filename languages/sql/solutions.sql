-- ============================================================
-- SQL Solutions — 100 Problems
-- Schema: employees, departments, orders, customers, products,
--         order_items, sales
-- ============================================================

-- Sample data setup (run before solutions)

CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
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

INSERT INTO departments VALUES (1, 'Engineering', 'New York');
INSERT INTO departments VALUES (2, 'Marketing', 'San Francisco');
INSERT INTO departments VALUES (3, 'Sales', 'Chicago');
INSERT INTO departments VALUES (4, 'HR', 'New York');

INSERT INTO employees VALUES (1, 'Alice', 1, 120000, '2022-03-15');
INSERT INTO employees VALUES (2, 'Bob', 1, 95000, '2023-01-10');
INSERT INTO employees VALUES (3, 'Charlie', 2, 80000, '2021-06-01');
INSERT INTO employees VALUES (4, 'Diana', 1, 135000, '2023-09-20');
INSERT INTO employees VALUES (5, 'Eve', 3, 110000, '2022-11-01');
INSERT INTO employees VALUES (6, 'Frank', 2, 72000, '2024-02-01');
INSERT INTO employees VALUES (7, 'Grace', 3, 95000, '2023-07-15');
INSERT INTO employees VALUES (8, 'Henry', 4, 65000, '2024-01-10');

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

-- ============================================================
-- SECTION 1: Basic Queries (Problems 01–10)
-- ============================================================

-- Problem 1: Find all employees with salary > 50000
SELECT id, name, salary
FROM employees
WHERE salary > 50000
ORDER BY salary DESC;

-- Problem 2: List customers from 'New York' ordered by name
SELECT id, name, email
FROM customers
WHERE city = 'New York'
ORDER BY name;

-- Problem 3: Show top 5 most expensive products
SELECT id, name, price
FROM products
ORDER BY price DESC
LIMIT 5;

-- Problem 4: Find employees hired in 2023
SELECT id, name, hire_date
FROM employees
WHERE hire_date LIKE '2023%'
ORDER BY hire_date;

-- Problem 5: List all distinct cities from customers table
SELECT DISTINCT city
FROM customers
ORDER BY city;

-- Problem 6: Find orders with total_amount between 100 and 500
SELECT id, customer_id, total_amount
FROM orders
WHERE total_amount BETWEEN 100 AND 500;

-- Problem 7: Show products whose name starts with 'A'
SELECT id, name, price
FROM products
WHERE name LIKE 'A%';

-- Problem 8: Find employees with salary in top 3 using LIMIT
SELECT id, name, salary
FROM employees
ORDER BY salary DESC
LIMIT 3;

-- Problem 9: List all departments sorted by name ascending
SELECT id, name, location
FROM departments
ORDER BY name;

-- Problem 10: Find all orders placed in the last 7 days
SELECT id, order_date, total_amount
FROM orders
WHERE order_date >= DATE('now', '-7 days');

-- ============================================================
-- SECTION 2: Joins (Problems 11–25)
-- ============================================================

-- Problem 11: List employees with their department names (INNER JOIN)
SELECT e.name AS employee_name, d.name AS department_name
FROM employees e
INNER JOIN departments d ON e.department_id = d.id;

-- Problem 12: Show all departments and employees even if department has none (LEFT JOIN)
SELECT d.name AS department_name, e.name AS employee_name
FROM departments d
LEFT JOIN employees e ON d.id = e.department_id;

-- Problem 13: Find customers who have never placed an order (LEFT JOIN with NULL)
SELECT c.name, c.email
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
WHERE o.id IS NULL;

-- Problem 14: List all orders with customer details (INNER JOIN)
SELECT o.id AS order_id, c.name AS customer_name, o.total_amount
FROM orders o
INNER JOIN customers c ON o.customer_id = c.id;

-- Problem 15: Show products that have never been sold (LEFT JOIN)
SELECT p.name, p.category
FROM products p
LEFT JOIN order_items oi ON p.id = oi.product_id
WHERE oi.product_id IS NULL;

-- Problem 16: Find employees who work in the same department as 'Alice' (SELF JOIN)
SELECT e2.name, d.name AS department
FROM employees e1
JOIN employees e2 ON e1.department_id = e2.department_id
JOIN departments d ON e2.department_id = d.id
WHERE e1.name = 'Alice' AND e2.name != 'Alice';

-- Problem 17: List each product with its category and total quantity sold (JOINs + GROUP BY)
SELECT p.name, p.category, COALESCE(SUM(oi.quantity), 0) AS total_qty_sold
FROM products p
LEFT JOIN order_items oi ON p.id = oi.product_id
GROUP BY p.id, p.name, p.category;

-- Problem 18: Show all possible employee–project combinations (CROSS JOIN)
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
INSERT INTO projects VALUES (1, 'Project Alpha'), (2, 'Project Beta');

SELECT e.name AS employee_name, p.name AS project_name
FROM employees e
CROSS JOIN projects p;

-- Problem 19: Find pairs of employees in the same department (SELF JOIN, different id)
SELECT e1.name AS emp1, e2.name AS emp2, d.name AS department
FROM employees e1
JOIN employees e2 ON e1.department_id = e2.department_id AND e1.id < e2.id
JOIN departments d ON e1.department_id = d.id;

-- Problem 20: List all orders, including those with missing customer references (RIGHT JOIN)
SELECT o.id AS order_id, c.name AS customer_name
FROM customers c
RIGHT JOIN orders o ON c.id = o.customer_id;

-- Problem 21: Find employees whose salary is above their department average (SELF JOIN + subquery)
SELECT e.name, e.salary, dept_avg.avg_salary
FROM employees e
JOIN (
    SELECT department_id, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department_id
) dept_avg ON e.department_id = dept_avg.department_id
WHERE e.salary > dept_avg.avg_salary;

-- Problem 22: Show full employee–department mapping even when either side may miss (FULL JOIN)
-- SQLite does not support FULL JOIN; simulate with LEFT + RIGHT
SELECT e.name AS emp_name, d.name AS dept_name
FROM employees e
LEFT JOIN departments d ON e.department_id = d.id
UNION
SELECT e.name, d.name
FROM departments d
LEFT JOIN employees e ON d.id = e.department_id;

-- Problem 23: Find the highest-paid employee in each department (JOIN + subquery)
SELECT d.name AS department, e.name, e.salary
FROM employees e
JOIN departments d ON e.department_id = d.id
WHERE e.salary = (
    SELECT MAX(salary)
    FROM employees e2
    WHERE e2.department_id = e.department_id
);

-- Problem 24: List departments with more than 1 employee (JOIN + GROUP BY + HAVING)
SELECT d.name, COUNT(e.id) AS employee_count
FROM departments d
JOIN employees e ON d.id = e.department_id
GROUP BY d.id, d.name
HAVING COUNT(e.id) > 1;

-- Problem 25: Show customers along with their most recent order date (LEFT JOIN + aggregate)
SELECT c.name, MAX(o.order_date) AS last_order_date
FROM customers c
LEFT JOIN orders o ON c.id = o.customer_id
GROUP BY c.id, c.name;

-- ============================================================
-- SECTION 3: Aggregate Functions (Problems 26–35)
-- ============================================================

-- Problem 26: Count total number of employees
SELECT COUNT(*) AS total_employees FROM employees;

-- Problem 27: Find average salary across all employees
SELECT AVG(salary) AS avg_salary FROM employees;

-- Problem 28: Find max and min product price
SELECT MAX(price) AS max_price, MIN(price) AS min_price FROM products;

-- Problem 29: Count number of orders per customer
SELECT customer_id, COUNT(*) AS order_count
FROM orders
GROUP BY customer_id;

-- Problem 30: Find total revenue (SUM of total_amount) from all orders
SELECT SUM(total_amount) AS total_revenue FROM orders;

-- Problem 31: Find average order amount per customer
SELECT customer_id, AVG(total_amount) AS avg_order_amount
FROM orders
GROUP BY customer_id;

-- Problem 32: Find departments with average salary > 80000
SELECT d.name, AVG(e.salary) AS avg_salary
FROM employees e
JOIN departments d ON e.department_id = d.id
GROUP BY d.id, d.name
HAVING AVG(e.salary) > 80000;

-- Problem 33: Count products per category with price > 50
SELECT category, COUNT(*) AS product_count
FROM products
WHERE price > 50
GROUP BY category;

-- Problem 34: Find total sales amount per product
SELECT p.name, SUM(s.amount) AS total_sales
FROM products p
JOIN sales s ON p.id = s.product_id
GROUP BY p.id, p.name;

-- Problem 35: Find months with total order amount > 10000
-- Note: In SQLite, strftime extracts month
SELECT strftime('%Y-%m', order_date) AS month, SUM(total_amount) AS total_revenue
FROM orders
GROUP BY month
HAVING SUM(total_amount) > 10000;

-- ============================================================
-- SECTION 4: Subqueries (Problems 36–45)
-- ============================================================

-- Problem 36: Find employees whose department is in 'New York' location (subquery with IN)
SELECT e.name, d.name AS department
FROM employees e
JOIN departments d ON e.department_id = d.id
WHERE d.id IN (
    SELECT id FROM departments WHERE location = 'New York'
);

-- Problem 37: Find customers who have placed at least one order (EXISTS)
SELECT c.name, c.email
FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.id
);

-- Problem 38: Find employees earning more than the average salary (scalar subquery)
SELECT name, salary
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- Problem 39: Find the most expensive product in each category (correlated subquery)
SELECT p1.category, p1.name, p1.price
FROM products p1
WHERE p1.price = (
    SELECT MAX(p2.price)
    FROM products p2
    WHERE p2.category = p1.category
);

-- Problem 40: Find departments that have no employees (NOT EXISTS)
SELECT d.name
FROM departments d
WHERE NOT EXISTS (
    SELECT 1 FROM employees e WHERE e.department_id = d.id
);

-- Problem 41: Find products whose price is above the category average (correlated)
SELECT p1.name, p1.category, p1.price,
    (SELECT AVG(p2.price) FROM products p2 WHERE p2.category = p1.category) AS category_avg
FROM products p1
WHERE p1.price > (
    SELECT AVG(p2.price) FROM products p2 WHERE p2.category = p1.category
);

-- Problem 42: Find the third highest salary (subquery with DISTINCT + LIMIT + OFFSET)
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET 2;

-- Problem 43: Find employees whose salary is in the top 3 of their department (correlated)
SELECT d.name AS department, e.name, e.salary
FROM employees e
JOIN departments d ON e.department_id = d.id
WHERE (
    SELECT COUNT(DISTINCT e2.salary)
    FROM employees e2
    WHERE e2.department_id = e.department_id AND e2.salary > e.salary
) < 3
ORDER BY d.name, e.salary DESC;

-- Problem 44: Find products that have never been ordered (NOT IN subquery)
SELECT id, name
FROM products
WHERE id NOT IN (
    SELECT DISTINCT product_id FROM order_items
);

-- Problem 45: Find customers who have spent more than the average customer spend
SELECT c.name, SUM(o.total_amount) AS total_spent
FROM customers c
JOIN orders o ON c.id = o.customer_id
GROUP BY c.id, c.name
HAVING SUM(o.total_amount) > (
    SELECT AVG(customer_total)
    FROM (
        SELECT SUM(o2.total_amount) AS customer_total
        FROM orders o2
        GROUP BY o2.customer_id
    )
);

-- ============================================================
-- SECTION 5: Window Functions (Problems 46–60)
-- ============================================================

-- Problem 46: Assign row numbers to employees ordered by salary descending
SELECT ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num,
       name, salary
FROM employees;

-- Problem 47: Rank employees by salary within each department (RANK)
SELECT name,
       d.name AS department,
       salary,
       RANK() OVER (PARTITION BY e.department_id ORDER BY salary DESC) AS dept_rank
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- Problem 48: Use DENSE_RANK to find top 3 salaries without gaps
SELECT name, salary,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank
FROM employees
ORDER BY dense_rank
LIMIT 5;

-- Problem 49: Divide employees into 4 salary quartiles (NTILE)
SELECT name, salary,
       NTILE(4) OVER (ORDER BY salary) AS quartile
FROM employees;

-- Problem 50: Show each employee's salary alongside the previous employee's salary (LAG)
SELECT name, salary,
       LAG(salary) OVER (ORDER BY salary) AS prev_salary
FROM employees;

-- Problem 51: Show each employee's salary alongside the next employee's salary (LEAD)
SELECT name, salary,
       LEAD(salary) OVER (ORDER BY salary) AS next_salary
FROM employees;

-- Problem 52: Running total of order amounts per customer (SUM OVER)
SELECT customer_id, order_date, total_amount,
       SUM(total_amount) OVER (PARTITION BY customer_id ORDER BY order_date) AS running_total
FROM orders;

-- Problem 53: Moving average of salary over 3 employees ordered by hire_date (AVG OVER)
SELECT name, hire_date, salary,
       AVG(salary) OVER (ORDER BY hire_date ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS moving_avg
FROM employees;

-- Problem 54: Find first and last salary in each department (FIRST_VALUE / LAST_VALUE)
SELECT DISTINCT d.name AS department,
       FIRST_VALUE(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary) AS first_salary,
       LAST_VALUE(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary
           RANGE BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS last_salary
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- Problem 55: Rank products by price within each category (ROW_NUMBER)
SELECT category, name, price,
       ROW_NUMBER() OVER (PARTITION BY category ORDER BY price DESC) AS rank_in_category
FROM products;

-- Problem 56: Show salary difference from department average
SELECT e.name, d.name AS department, e.salary,
       AVG(e.salary) OVER (PARTITION BY e.department_id) AS dept_avg,
       e.salary - AVG(e.salary) OVER (PARTITION BY e.department_id) AS diff_from_avg
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- Problem 57: Find employees whose salary is higher than the previous by department (LAG)
SELECT e.name, d.name AS department, e.salary,
       LAG(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary) AS prev_salary
FROM employees e
JOIN departments d ON e.department_id = d.id
WHERE e.salary > LAG(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary);

-- Problem 58: Calculate running total of sales per product over time
SELECT product_id, sale_date, amount,
       SUM(amount) OVER (PARTITION BY product_id ORDER BY sale_date) AS running_total
FROM sales
ORDER BY product_id, sale_date;

-- Problem 59: Find the salary gap between consecutive employees in same department
SELECT d.name AS department, e.name, e.salary,
       LEAD(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary) AS next_salary,
       LEAD(e.salary) OVER (PARTITION BY e.department_id ORDER BY e.salary) - e.salary AS salary_gap
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- Problem 60: Assign dense rank to orders by total_amount per customer, find top 2 per customer
WITH ranked_orders AS (
    SELECT customer_id, id AS order_id, total_amount,
           DENSE_RANK() OVER (PARTITION BY customer_id ORDER BY total_amount DESC) AS order_rank
    FROM orders
)
SELECT customer_id, order_id, total_amount, order_rank
FROM ranked_orders
WHERE order_rank <= 2;

-- ============================================================
-- SECTION 6: CTEs (Problems 61–70)
-- ============================================================

-- Problem 61: Use a CTE to find employees with salary above average
WITH avg_salary AS (
    SELECT AVG(salary) AS avg_val FROM employees
)
SELECT e.name, e.salary
FROM employees e, avg_salary
WHERE e.salary > avg_salary.avg_val;

-- Problem 62: Use a CTE to compute department salary stats and join back
WITH dept_stats AS (
    SELECT department_id,
           AVG(salary) AS avg_salary,
           MAX(salary) AS max_salary
    FROM employees
    GROUP BY department_id
)
SELECT d.name, ds.avg_salary, ds.max_salary
FROM dept_stats ds
JOIN departments d ON ds.department_id = d.id;

-- Problem 63: Use a recursive CTE to generate a sequence of numbers 1 to 10
WITH RECURSIVE numbers(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM numbers WHERE n < 10
)
SELECT n FROM numbers;

-- Problem 64: Use a recursive CTE to generate dates for a calendar month
WITH RECURSIVE dates(d) AS (
    SELECT DATE('2024-01-01')
    UNION ALL
    SELECT DATE(d, '+1 day') FROM dates WHERE d < '2024-01-31'
)
SELECT d AS date_value, strftime('%w', d) AS day_of_week
FROM dates;

-- Problem 65: Use a CTE to find the top 3 products by sales amount
WITH product_sales AS (
    SELECT p.name, SUM(s.amount) AS total_sales
    FROM products p
    JOIN sales s ON p.id = s.product_id
    GROUP BY p.id, p.name
)
SELECT name, total_sales
FROM product_sales
ORDER BY total_sales DESC
LIMIT 3;

-- Problem 66: Use a recursive CTE to build an employee org chart hierarchy
CREATE TABLE IF NOT EXISTS org_chart (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    manager_id INTEGER
);
INSERT INTO org_chart VALUES (1, 'CEO', NULL);
INSERT INTO org_chart VALUES (2, 'VP Eng', 1);
INSERT INTO org_chart VALUES (3, 'VP Mkt', 1);
INSERT INTO org_chart VALUES (4, 'Dir Eng', 2);
INSERT INTO org_chart VALUES (5, 'Dev', 4);

WITH RECURSIVE org_tree AS (
    SELECT id, name, manager_id, 0 AS level
    FROM org_chart
    WHERE manager_id IS NULL
    UNION ALL
    SELECT e.id, e.name, e.manager_id, ot.level + 1
    FROM org_chart e
    JOIN org_tree ot ON e.manager_id = ot.id
)
SELECT name,
       (SELECT name FROM org_chart WHERE id = org_tree.manager_id) AS manager_name,
       level
FROM org_tree
ORDER BY level, name;

-- Problem 67: Use multiple CTEs to find customers with above-average order frequency
WITH order_counts AS (
    SELECT customer_id, COUNT(*) AS order_count
    FROM orders
    GROUP BY customer_id
),
avg_freq AS (
    SELECT AVG(order_count) AS avg_orders FROM order_counts
)
SELECT c.name, oc.order_count
FROM order_counts oc
JOIN customers c ON oc.customer_id = c.id, avg_freq
WHERE oc.order_count > avg_freq.avg_orders;

-- Problem 68: Use a CTE with window function to find department salary rankings
WITH ranked AS (
    SELECT e.name, d.name AS department, e.salary,
           RANK() OVER (PARTITION BY e.department_id ORDER BY e.salary DESC) AS dept_rank
    FROM employees e
    JOIN departments d ON e.department_id = d.id
)
SELECT department, name, salary, dept_rank
FROM ranked
WHERE dept_rank <= 3;

-- Problem 69: Use a recursive CTE to find all possible paths in a flight route graph
CREATE TABLE IF NOT EXISTS flights (
    origin TEXT NOT NULL,
    destination TEXT NOT NULL
);
INSERT INTO flights VALUES ('NYC', 'CHI'), ('CHI', 'LAX'), ('NYC', 'MIA'), ('MIA', 'LAX');

WITH RECURSIVE flight_paths AS (
    SELECT origin, destination, 0 AS stops, CAST(origin || '->' || destination AS TEXT) AS path
    FROM flights
    UNION ALL
    SELECT fp.origin, f.destination, fp.stops + 1,
           fp.path || '->' || f.destination
    FROM flight_paths fp
    JOIN flights f ON fp.destination = f.origin
    WHERE fp.stops < 3
)
SELECT origin, destination, stops, path
FROM flight_paths
ORDER BY origin, stops;

-- Problem 70: Use a CTE to deduplicate rows with row_number and keep only first
WITH dedup AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn
    FROM customers
)
SELECT id, name, email
FROM dedup
WHERE rn = 1;

-- ============================================================
-- SECTION 7: Indexes & Performance (Problems 71–75)
-- ============================================================

-- Problem 71: Write a query to find employees by department and salary range, add a composite index
CREATE INDEX IF NOT EXISTS idx_emp_dept_salary ON employees(department_id, salary);

SELECT id, name, salary
FROM employees
WHERE department_id = 1 AND salary BETWEEN 80000 AND 130000;

-- Problem 72: Use EXPLAIN to analyze a slow query on orders by customer_id and order_date
EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 1 ORDER BY order_date;

CREATE INDEX IF NOT EXISTS idx_orders_customer_date ON orders(customer_id, order_date);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 1 ORDER BY order_date;

-- Problem 73: Create a partial index on high-value orders (> 1000)
CREATE INDEX IF NOT EXISTS idx_high_value_orders ON orders(total_amount)
    WHERE total_amount > 1000;

-- Problem 74: Rewrite a slow query using EXISTS instead of IN for better performance
-- BEFORE (slow with IN on large dataset):
SELECT name FROM customers
WHERE id IN (SELECT customer_id FROM orders WHERE total_amount > 500);

-- AFTER (faster with EXISTS):
SELECT c.name
FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o
    WHERE o.customer_id = c.id AND o.total_amount > 500
);

-- Problem 75: Identify a missing index by analyzing a query plan for customer-city lookup
EXPLAIN QUERY PLAN
SELECT * FROM customers WHERE city = 'New York';

CREATE INDEX IF NOT EXISTS idx_customers_city ON customers(city);

EXPLAIN QUERY PLAN
SELECT * FROM customers WHERE city = 'New York';

-- ============================================================
-- SECTION 8: Normalization & Schema Design (Problems 76–80)
-- ============================================================

-- Problem 76: Identify and fix a 1NF violation (multiple phone numbers in one column)
-- BEFORE (violates 1NF — multi-valued column):
-- CREATE TABLE customer_contacts (
--     id INT, name TEXT, phones TEXT  -- stores "555-0100,555-0200"
-- );

-- AFTER (1NF compliant):
CREATE TABLE IF NOT EXISTS customer_phones (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    phone TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

-- Insert each phone as a separate row (example):
INSERT INTO customer_phones VALUES (1, 1, '555-0100');
INSERT INTO customer_phones VALUES (2, 1, '555-0200');

-- Problem 77: Normalize a table to 2NF (remove partial dependencies)
-- BEFORE (1NF, but partial dependency: project_name depends only on project_id, not on (emp_id, project_id)):
-- CREATE TABLE emp_projects (
--     emp_id INT, project_id INT, emp_name TEXT, project_name TEXT,
--     hours REAL, PRIMARY KEY (emp_id, project_id)
-- );

-- AFTER (2NF):
CREATE TABLE IF NOT EXISTS emp_projects_2nf_employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS emp_projects_2nf_projects (
    project_id INTEGER PRIMARY KEY,
    project_name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS emp_projects_2nf_assignments (
    emp_id INTEGER NOT NULL,
    project_id INTEGER NOT NULL,
    hours REAL DEFAULT 0,
    PRIMARY KEY (emp_id, project_id),
    FOREIGN KEY (emp_id) REFERENCES emp_projects_2nf_employees(emp_id),
    FOREIGN KEY (project_id) REFERENCES emp_projects_2nf_projects(project_id)
);

-- Problem 78: Normalize a table to 3NF (remove transitive dependencies)
-- BEFORE (2NF, but transitive dependency: location depends on dept_id, not on emp_id):
-- CREATE TABLE emp_dept (
--     emp_id INT PRIMARY KEY, emp_name TEXT, dept_id INT, dept_name TEXT, location TEXT
-- );

-- AFTER (3NF):
CREATE TABLE IF NOT EXISTS emp_dept_3nf_departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL,
    location TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS emp_dept_3nf_employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL,
    dept_id INTEGER NOT NULL,
    FOREIGN KEY (dept_id) REFERENCES emp_dept_3nf_departments(dept_id)
);

-- Problem 79: Given an unnormalized orders table, produce 3NF schema
-- BEFORE (unnormalized):
-- orders_denormalized (order_id, customer_name, customer_email, product_name, product_category,
--                      product_price, quantity, order_date)

-- AFTER (3NF):
-- customers(customer_id PK, name, email)
-- products(product_id PK, name, category, price)
-- orders(order_id PK, customer_id FK, order_date)
-- order_items(order_id FK, product_id FK, quantity, PRIMARY KEY(order_id, product_id))

-- Problem 80: Design a denormalized schema for a reporting dashboard to avoid JOINs
CREATE TABLE IF NOT EXISTS sales_dashboard (
    sale_date TEXT NOT NULL,
    product_name TEXT NOT NULL,
    product_category TEXT NOT NULL,
    customer_city TEXT NOT NULL,
    quantity_sold INTEGER NOT NULL,
    revenue REAL NOT NULL
);

-- Populated via ETL job:
INSERT INTO sales_dashboard
SELECT s.sale_date, p.name, p.category, c.city, oi.quantity, (oi.quantity * p.price)
FROM sales s
JOIN products p ON s.product_id = p.id
JOIN order_items oi ON p.id = oi.product_id
JOIN orders o ON oi.order_id = o.id
JOIN customers c ON o.customer_id = c.id;

-- ============================================================
-- SECTION 9: Views, Transactions, Stored Procedures (Problems 81–85)
-- ============================================================

-- Problem 81: Create a view showing employee details with department name
CREATE VIEW IF NOT EXISTS v_employee_details AS
SELECT e.id, e.name, e.salary, e.hire_date, d.name AS department, d.location
FROM employees e
JOIN departments d ON e.department_id = d.id;

-- Problem 82: Create a view for monthly sales summary
CREATE VIEW IF NOT EXISTS v_monthly_sales AS
SELECT strftime('%Y-%m', s.sale_date) AS year_month,
       p.category,
       SUM(s.amount) AS total_sales,
       COUNT(*) AS transaction_count
FROM sales s
JOIN products p ON s.product_id = p.id
GROUP BY year_month, p.category;

-- Problem 83: Write a transaction to safely transfer funds between two accounts
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    balance REAL NOT NULL
);
INSERT INTO accounts VALUES (1, 'Alice', 5000), (2, 'Bob', 3000);

BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;
UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;

-- Problem 84: Write a transaction with ROLLBACK on error
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 1000 WHERE id = 1;
-- Simulate error check: if balance would go negative, rollback
SELECT CASE WHEN (SELECT balance FROM accounts WHERE id = 1) < 0 THEN RAISE(ABORT, 'Insufficient funds') ELSE 1 END;
COMMIT;

-- Problem 85: Create a stored procedure to get employees by department with pagination
-- SQLite does not support stored procedures; use a parameterized query instead
-- Simulated with a prepared statement pattern:
-- PREPARE get_employees_by_dept AS
--     SELECT id, name, salary
--     FROM employees
--     WHERE department_id = ?
--     ORDER BY name
--     LIMIT ? OFFSET ?;
-- EXECUTE get_employees_by_dept(1, 5, 0);

-- Portable version using variables (MySQL/PostgreSQL style):
-- CREATE PROCEDURE GetEmployeesByDept(IN dept_id INT, IN page_size INT, IN page_num INT)
-- BEGIN
--     DECLARE offset_val INT DEFAULT (page_num - 1) * page_size;
--     SELECT id, name, salary
--     FROM employees
--     WHERE department_id = dept_id
--     ORDER BY name
--     LIMIT page_size OFFSET offset_val;
-- END;

-- SQLite-compatible inline version:
SELECT id, name, salary
FROM employees
WHERE department_id = 1
ORDER BY name
LIMIT 5 OFFSET 0;

-- ============================================================
-- SECTION 10: Advanced Scenarios (Problems 86–100)
-- ============================================================

-- Problem 86: Implement pagination: show orders 11–20 sorted by date
SELECT id, customer_id, order_date, total_amount
FROM orders
ORDER BY order_date
LIMIT 10 OFFSET 10;

-- Problem 87: Deduplicate customers by email, keeping the latest entry
WITH dedup AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY email ORDER BY id DESC) AS rn
    FROM customers
)
SELECT id, name, email
FROM dedup
WHERE rn = 1;

-- Problem 88: Find gaps in employee IDs (missing IDs in sequence)
-- Assumes id is sequential
WITH all_ids AS (
    SELECT MIN(id) AS start_id, MAX(id) AS end_id FROM employees
),
number_series AS (
    SELECT start_id AS n FROM all_ids
    UNION ALL
    SELECT n + 1 FROM number_series, all_ids WHERE n < end_id
)
SELECT ns.n AS missing_id
FROM number_series ns
LEFT JOIN employees e ON ns.n = e.id
WHERE e.id IS NULL
ORDER BY ns.n;

-- Problem 89: Find date islands — consecutive days where sales > 1000
WITH daily_sales AS (
    SELECT sale_date, SUM(amount) AS total
    FROM sales
    GROUP BY sale_date
    HAVING SUM(amount) > 1000
),
island_start AS (
    SELECT sale_date, total,
           CASE WHEN DATE(sale_date, '-1 day') NOT IN (SELECT sale_date FROM daily_sales)
                THEN 1 ELSE 0 END AS is_start
    FROM daily_sales
),
island_groups AS (
    SELECT sale_date, total,
           SUM(is_start) OVER (ORDER BY sale_date) AS group_id
    FROM island_start
)
SELECT MIN(sale_date) AS island_start, MAX(sale_date) AS island_end, SUM(total) AS total_sales
FROM island_groups
GROUP BY group_id
ORDER BY island_start;

-- Problem 90: Find employees hired in the last 6 months
SELECT name, hire_date
FROM employees
WHERE hire_date >= DATE('now', '-6 months');

-- Problem 91: Calculate age of employees in years as of today
SELECT name, hire_date,
       CAST(julianday('now') - julianday(hire_date) AS INTEGER) / 365 AS years_employed
FROM employees;

-- Problem 92: Find orders placed on weekends (Saturday or Sunday)
SELECT id, order_date,
       CASE CAST(strftime('%w', order_date) AS INTEGER)
           WHEN 0 THEN 'Sunday'
           WHEN 6 THEN 'Saturday'
       END AS day_name
FROM orders
WHERE CAST(strftime('%w', order_date) AS INTEGER) IN (0, 6);

-- Problem 93: Extract month and year from order_date and aggregate sales
SELECT strftime('%Y-%m', order_date) AS year_month,
       SUM(total_amount) AS total_revenue,
       COUNT(*) AS order_count
FROM orders
GROUP BY year_month
ORDER BY year_month;

-- Problem 94: Find the longest consecutive streak of daily sales > 0
WITH daily_flag AS (
    SELECT sale_date,
           CASE WHEN SUM(amount) > 0 THEN 1 ELSE 0 END AS has_sales
    FROM sales
    GROUP BY sale_date
),
streak_groups AS (
    SELECT sale_date, has_sales,
           ROW_NUMBER() OVER (ORDER BY sale_date) -
           ROW_NUMBER() OVER (PARTITION BY has_sales ORDER BY sale_date) AS grp
    FROM daily_flag
    WHERE has_sales = 1
)
SELECT MIN(sale_date) AS streak_start, MAX(sale_date) AS streak_end,
       COUNT(*) AS streak_length
FROM streak_groups
GROUP BY grp
ORDER BY streak_length DESC
LIMIT 1;

-- Problem 95: Find products whose price increased over time
CREATE TABLE IF NOT EXISTS price_history (
    product_id INTEGER NOT NULL,
    price REAL NOT NULL,
    effective_date TEXT NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id)
);
INSERT INTO price_history VALUES (1, 1100.00, '2023-01-01');
INSERT INTO price_history VALUES (1, 1200.00, '2024-01-01');

SELECT p.name, ph1.price AS old_price, ph2.price AS new_price, ph2.effective_date AS change_date
FROM price_history ph1
JOIN price_history ph2 ON ph1.product_id = ph2.product_id
    AND ph2.effective_date > ph1.effective_date
JOIN products p ON ph1.product_id = p.id
WHERE ph1.price < ph2.price
  AND ph2.effective_date = (
      SELECT MIN(ph3.effective_date)
      FROM price_history ph3
      WHERE ph3.product_id = ph1.product_id AND ph3.effective_date > ph1.effective_date
  );

-- Problem 96: Generate a date spine for the year 2024 with daily sales
WITH RECURSIVE date_spine(d) AS (
    SELECT DATE('2024-01-01')
    UNION ALL
    SELECT DATE(d, '+1 day') FROM date_spine WHERE d < '2024-12-31'
)
SELECT ds.d AS date, COALESCE(SUM(s.amount), 0) AS daily_sales
FROM date_spine ds
LEFT JOIN sales s ON ds.d = s.sale_date
GROUP BY ds.d
ORDER BY ds.d;

-- Problem 97: Find the median salary of all employees (using NTILE)
-- Approach: use NTILE(2) or manual median calculation
WITH ordered AS (
    SELECT salary,
           ROW_NUMBER() OVER (ORDER BY salary) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM employees
)
SELECT AVG(salary) AS median_salary
FROM ordered
WHERE row_num IN ((total_count + 1) / 2, (total_count + 2) / 2);

-- Problem 98: Identify duplicate orders (same customer_id, same date, same amount)
WITH dup_check AS (
    SELECT customer_id, order_date, total_amount, COUNT(*) AS duplicate_count
    FROM orders
    GROUP BY customer_id, order_date, total_amount
    HAVING COUNT(*) > 1
)
SELECT c.name, d.customer_id, d.order_date, d.total_amount, d.duplicate_count
FROM dup_check d
JOIN customers c ON d.customer_id = c.id;

-- Problem 99: Find the top-selling product category each month
WITH monthly_category_sales AS (
    SELECT strftime('%Y-%m', s.sale_date) AS year_month,
           p.category,
           SUM(s.amount) AS total_sales
    FROM sales s
    JOIN products p ON s.product_id = p.id
    GROUP BY year_month, p.category
),
ranked AS (
    SELECT year_month, category, total_sales,
           ROW_NUMBER() OVER (PARTITION BY year_month ORDER BY total_sales DESC) AS rn
    FROM monthly_category_sales
)
SELECT year_month, category, total_sales
FROM ranked
WHERE rn = 1
ORDER BY year_month;

-- Problem 100: Calculate running 30-day total sales for each product
SELECT product_id, sale_date, amount,
       SUM(amount) OVER (
           PARTITION BY product_id
           ORDER BY sale_date
           RANGE BETWEEN INTERVAL '30' DAY PRECEDING AND CURRENT ROW
       ) AS running_30d
FROM sales
ORDER BY product_id, sale_date;