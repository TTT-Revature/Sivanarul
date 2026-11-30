# Views in SQL

## 1. What Is a View?

A **View** is a **named, saved SQL query** stored in the database that behaves like a virtual table. When you query a view, the database executes the underlying SELECT statement and returns the result.

```text
+-------------------------------------+
|           DATABASE                  |
|  +------+   +--------+   +-------+  |
|  | emp  |   |  dept  |   | ...   |  |  <-- Base Tables (physical storage)
|  +------+   +--------+   +-------+  |
|                 ↑                   |
|          +-------------+            |
|          |  VIEW: emp_ |            |  <-- Virtual Table (no physical storage)
|          |  details    |            |      Defined as a SELECT query
|          +-------------+            |
+-------------------------------------+

User queries VIEW → DB executes underlying SELECT → returns results
```

---

## 2. Creating a View

```sql
CREATE VIEW view_name AS
SELECT ...
FROM ...
WHERE ...;
```

### Example: Employee Summary View
```sql
CREATE VIEW employee_summary AS
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    d.department_name,
    e.salary,
    e.hire_date,
    EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hire_date)) AS years_at_company
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
WHERE e.status = 'ACTIVE';
```

---

## 3. Using a View

After creation, a view is queried exactly like a table:

```sql
-- Simple query on the view
SELECT * FROM employee_summary;

-- Apply additional filters on top of the view
SELECT first_name, last_name, salary
FROM employee_summary
WHERE department_name = 'Engineering'
ORDER BY salary DESC;

-- Aggregate on top of the view
SELECT department_name, COUNT(*) AS headcount, AVG(salary) AS avg_salary
FROM employee_summary
GROUP BY department_name;
```

---

## 4. Modifying and Dropping Views

```sql
-- Replace a view with an updated definition
CREATE OR REPLACE VIEW employee_summary AS
SELECT
    e.employee_id,
    e.first_name || ' ' || e.last_name AS full_name,
    d.department_name,
    e.salary,
    e.hire_date
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id;

-- Delete the view (does not affect base tables)
DROP VIEW employee_summary;

-- Drop only if it exists (prevents error if view is missing)
DROP VIEW IF EXISTS employee_summary;
```

---

## 5. Benefits of Views

| Benefit | Explanation |
|:---|:---|
| **Simplicity** | Complex multi-table joins become simple `SELECT * FROM view_name` |
| **Security** | Expose only specific columns/rows to users (hide salary, PII) |
| **Reusability** | Write once, query many times across applications |
| **Abstraction** | Decouple application code from underlying schema changes |
| **Consistency** | Business logic (e.g., "active users") defined once, used everywhere |

---

## 6. Security Use Case: Column-Level Access Control

```sql
-- Base table has sensitive data
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    salary NUMERIC(10,2),
    ssn VARCHAR(11),   -- Social Security Number (sensitive!)
    performance_rating INT
);

-- Public view: Hides salary and SSN from HR assistants
CREATE VIEW public_employee_info AS
SELECT employee_id, first_name, last_name
FROM employees;

-- Management view: Shows salary but not SSN
CREATE VIEW management_employee_view AS
SELECT employee_id, first_name, last_name, salary, performance_rating
FROM employees;
```

---

## 7. Updatable Views

Simple views (single table, no GROUP BY, no DISTINCT, no aggregates) can support `INSERT`, `UPDATE`, and `DELETE`:

```sql
-- Simple updatable view
CREATE VIEW it_employees AS
SELECT * FROM employees WHERE department = 'IT';

-- Update through view
UPDATE it_employees SET salary = salary * 1.05 WHERE employee_id = 101;
```

---

## 8. Materialized Views (Advanced — PostgreSQL)

A **Materialized View** physically stores the result of the query on disk and refreshes it on demand. It trades up-to-date results for dramatically faster query performance on expensive aggregations:

```sql
CREATE MATERIALIZED VIEW monthly_sales_summary AS
SELECT
    DATE_TRUNC('month', order_date) AS month,
    SUM(total_amount) AS revenue,
    COUNT(order_id) AS order_count
FROM orders
WHERE status = 'COMPLETED'
GROUP BY DATE_TRUNC('month', order_date);

-- Refresh with fresh data
REFRESH MATERIALIZED VIEW monthly_sales_summary;
```

---

## 9. Regular View vs. Materialized View

| Feature | Regular View | Materialized View |
|:---|:---|:---|
| **Storage** | No physical storage | Stored on disk |
| **Data Freshness** | Always current | Stale until manually refreshed |
| **Query Speed** | Depends on base tables | Very fast (pre-computed) |
| **Best For** | Small/simple joins, security masks | Heavy analytics, reporting dashboards |
