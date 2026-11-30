# Subqueries

## 1. What Is a Subquery?

A **subquery** (also called a nested query or inner query) is a complete `SELECT` statement written **inside another SQL statement**. The outer query uses the results of the inner query as a filter, value, or virtual table.

```text
SELECT ...
FROM ...
WHERE column [operator] (
    SELECT ...          <-- This is the subquery
    FROM ...
    WHERE ...
)
```

---

## 2. Types of Subqueries by Return Type

| Return Type | Used With | Example Use |
|:---|:---|:---|
| **Scalar** – Returns one row, one column | `= > < <>` operators | Find employee with the highest salary |
| **Column** – Returns multiple rows, one column | `IN`, `NOT IN`, `ANY`, `ALL` | List products in a given category set |
| **Table** – Returns multiple rows and columns | `FROM` clause (derived table) | Treat query result as a virtual table |
| **Correlated** – References outer query | `EXISTS`, `NOT EXISTS`, filters | Find customers who placed at least one order |

---

## 3. Scalar Subquery (Returns One Value)

```sql
-- Find employees earning above company average
SELECT first_name, last_name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary) FROM employees
);

-- Product with the highest price
SELECT product_name, price
FROM products
WHERE price = (
    SELECT MAX(price) FROM products
);
```

---

## 4. Column Subquery with IN

```sql
-- Orders placed by customers in India
SELECT order_id, total_amount, order_date
FROM orders
WHERE customer_id IN (
    SELECT customer_id
    FROM customers
    WHERE country = 'India'
);

-- Products never ordered (NOT IN anti-join)
SELECT product_id, product_name
FROM products
WHERE product_id NOT IN (
    SELECT DISTINCT product_id FROM order_items
);
```

---

## 5. Subquery in FROM (Derived Table / Inline View)

The subquery acts as a temporary table:

```sql
-- Average salary per department, then filter departments above company avg
SELECT dept_summary.department, dept_summary.avg_sal
FROM (
    SELECT department, ROUND(AVG(salary), 2) AS avg_sal
    FROM employees
    GROUP BY department
) AS dept_summary
WHERE dept_summary.avg_sal > (
    SELECT AVG(salary) FROM employees
);
```

---

## 6. Correlated Subquery

A correlated subquery **references columns from the outer query**. It is re-executed for every row in the outer query (can be slower — often replaceable with JOINs).

```sql
-- Find each employee's salary relative to their department average
SELECT
    e.first_name,
    e.department,
    e.salary,
    (SELECT AVG(salary) FROM employees e2 WHERE e2.department = e.department) AS dept_avg
FROM employees e;

-- Employees who earn more than their department's average
SELECT first_name, last_name, salary, department
FROM employees e_outer
WHERE salary > (
    SELECT AVG(salary)
    FROM employees e_inner
    WHERE e_inner.department = e_outer.department
);
```

---

## 7. EXISTS and NOT EXISTS

`EXISTS` returns true if the subquery produces **at least one row** (more efficient than `IN` for large datasets):

```sql
-- Customers who have placed at least one order
SELECT c.customer_id, c.full_name
FROM customers c
WHERE EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id
);

-- Customers who have NEVER placed an order
SELECT c.customer_id, c.full_name
FROM customers c
WHERE NOT EXISTS (
    SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id
);
```

---

## 8. Subquery vs. JOIN Trade-offs

| Scenario | Recommended Approach |
|:---|:---|
| Filter using aggregate | Subquery (WHERE col = (SELECT MAX...)) |
| Combine columns from two tables | JOIN |
| Check existence | EXISTS subquery |
| Readable, maintainable analytics | CTE (WITH clause) preferred over deeply nested subqueries |

---

## 9. CTEs: Cleaner Alternative to Complex Subqueries

```sql
-- Without CTE: nested and hard to read
SELECT * FROM (SELECT department, AVG(salary) AS avg_sal FROM employees GROUP BY department) t WHERE t.avg_sal > 60000;

-- With CTE: clean and readable
WITH dept_averages AS (
    SELECT department, ROUND(AVG(salary), 2) AS avg_sal
    FROM employees
    GROUP BY department
)
SELECT department, avg_sal
FROM dept_averages
WHERE avg_sal > 60000
ORDER BY avg_sal DESC;
```
