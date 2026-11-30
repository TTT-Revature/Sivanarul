# INNER JOIN

## 1. What Is an INNER JOIN?

An `INNER JOIN` returns **only the rows where there is a matching value in both tables** according to the join condition.

Rows from either table that do not have a match in the other table are **completely excluded** from the result.

```text
Students          Enrollments
+----+--------+   +----+----------+---------+
| id | name   |   | id | student_id| course  |
+----+--------+   +----+----------+---------+
|  1 | Alice  |   |  1 |     1     | Math    |
|  2 | Bob    |   |  2 |     1     | Science |
|  3 | Charlie|   |  3 |     2     | Math    |
+----+--------+   +----+----------+---------+

INNER JOIN on students.id = enrollments.student_id:
+----+--------+----------+---------+
| id | name   | student_id| course |
+----+--------+----------+---------+
|  1 | Alice  |     1    | Math    |
|  1 | Alice  |     1    | Science |
|  2 | Bob    |     2    | Math    |
+----+--------+----------+---------+

Note: Charlie (id=3) has NO enrollments → excluded from result.
```

---

## 2. Syntax

```sql
SELECT columns
FROM table1
INNER JOIN table2 ON table1.key = table2.key;

-- INNER is optional — JOIN alone defaults to INNER JOIN
SELECT columns
FROM table1
JOIN table2 ON table1.key = table2.key;
```

---

## 3. Practical Examples

### Example A: Employees with Their Departments
```sql
-- Only employees who belong to a valid department are returned
SELECT
    e.employee_id,
    e.first_name,
    e.last_name,
    d.department_name,
    e.salary
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id
ORDER BY d.department_name, e.last_name;
```

### Example B: Orders with Customer Details
```sql
SELECT
    o.order_id,
    c.full_name AS customer_name,
    c.email,
    o.order_date,
    o.total_amount
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_date >= '2026-01-01'
ORDER BY o.order_date DESC;
```

### Example C: Three-Table INNER JOIN
```sql
-- Full order details: who ordered what
SELECT
    c.full_name AS customer,
    o.order_id,
    o.order_date,
    p.product_name,
    oi.quantity,
    oi.unit_price,
    ROUND(oi.quantity * oi.unit_price, 2) AS line_total
FROM customers c
INNER JOIN orders o      ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p    ON oi.product_id = p.product_id
ORDER BY o.order_id, p.product_name;
```

---

## 4. INNER JOIN with Aggregation

```sql
-- Total revenue by department
SELECT
    d.department_name,
    COUNT(e.employee_id) AS headcount,
    SUM(e.salary) AS department_payroll,
    ROUND(AVG(e.salary), 2) AS avg_salary
FROM departments d
INNER JOIN employees e ON d.department_id = e.department_id
GROUP BY d.department_id, d.department_name
ORDER BY department_payroll DESC;
```

---

## 5. When to Use INNER JOIN

Use `INNER JOIN` when:
- You only want rows where both sides have matching data.
- Orphaned rows (rows with no match) are irrelevant or should be excluded.
- **Example**: Show customers who actually placed orders (exclude customers who registered but never bought anything).

---

## 6. Key Takeaways

1. `INNER JOIN` = Intersection of two sets based on the ON condition.
2. No match → Row is silently excluded.
3. `JOIN` without a qualifier defaults to `INNER JOIN`.
