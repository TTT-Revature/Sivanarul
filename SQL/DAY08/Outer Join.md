# OUTER JOIN (LEFT, RIGHT, FULL)

## 1. What Is an OUTER JOIN?

An OUTER JOIN includes rows from one or both tables **even when there is no matching row** in the other table. Columns from the non-matching side are filled with `NULL`.

```text
Customers         Orders
+----+----------+  +----+----------+-------+
| id | name     |  | id | cust_id  | total |
+----+----------+  +----+----------+-------+
|  1 | Alice    |  | 101|    1     | 250   |
|  2 | Bob      |  | 102|    1     | 410   |
|  3 | Charlie  |  +----+----------+-------+
+----+----------+
(Charlie has no orders)

LEFT JOIN customers → orders:
+----+----------+------+--------+
| id | name     | o.id | total  |
+----+----------+------+--------+
|  1 | Alice    |  101 | 250    |
|  1 | Alice    |  102 | 410    |
|  2 | Bob      | NULL | NULL   |   ← No match; NULLs for order columns
|  3 | Charlie  | NULL | NULL   |   ← No match; NULLs for order columns
+----+----------+------+--------+
```

---

## 2. LEFT (OUTER) JOIN

Returns **all rows from the LEFT table** and matching rows from the right table.
Unmatched right-side columns become `NULL`.

```sql
-- All customers, with order info if they placed one
SELECT
    c.customer_id,
    c.full_name,
    o.order_id,
    o.total_amount
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
ORDER BY c.customer_id;
```

### Finding Non-Matching Rows (Anti-Join Pattern)
```sql
-- Customers who have NEVER placed an order
SELECT c.customer_id, c.full_name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;    -- The NULL check identifies "no match"
```

---

## 3. RIGHT (OUTER) JOIN

Returns **all rows from the RIGHT table** and matching rows from the left table.
Practically equivalent to swapping the table order in a LEFT JOIN. Most developers prefer to always rewrite RIGHT JOINs as LEFT JOINs for consistency.

```sql
-- All orders, with customer details (even if customer was deleted)
SELECT
    o.order_id,
    o.total_amount,
    c.full_name
FROM customers c
RIGHT JOIN orders o ON c.customer_id = o.customer_id;

-- Equivalent LEFT JOIN (preferred):
SELECT
    o.order_id,
    o.total_amount,
    c.full_name
FROM orders o
LEFT JOIN customers c ON o.customer_id = c.customer_id;
```

---

## 4. FULL (OUTER) JOIN

Returns **all rows from both tables**. Where there's no match on either side, the missing columns show `NULL`.

```sql
-- All employees AND all departments (including unassigned ones)
SELECT
    e.first_name,
    e.last_name,
    d.department_name
FROM employees e
FULL OUTER JOIN departments d ON e.department_id = d.department_id;
```

Result includes:
- Employees with assigned departments ✅
- Employees with no department (NULL dept) ✅
- Departments with no employees (NULL emp) ✅

```sql
-- Find gaps on BOTH sides
SELECT
    e.first_name,
    d.department_name,
    CASE
        WHEN e.department_id IS NULL THEN 'Employee has no department'
        WHEN d.department_id IS NULL THEN 'Department has no employees'
        ELSE 'Matched'
    END AS status
FROM employees e
FULL OUTER JOIN departments d ON e.department_id = d.department_id
WHERE e.department_id IS NULL OR d.department_id IS NULL;
```

---

## 5. OUTER JOIN Comparison

| Feature | LEFT JOIN | RIGHT JOIN | FULL JOIN |
|:---|:---|:---|:---|
| All left table rows | ✅ Yes | ❌ Matching only | ✅ Yes |
| All right table rows | ❌ Matching only | ✅ Yes | ✅ Yes |
| NULL for no match | Right side = NULL | Left side = NULL | Both sides |
| Most common usage | Very common | Rarely used | Less common |

---

## 6. Best Practice

Always prefer **LEFT JOIN** over RIGHT JOIN for readability. If you need a RIGHT JOIN, just swap the table names and use LEFT JOIN:

```sql
-- Right join (harder to read)
FROM a RIGHT JOIN b ON a.id = b.a_id

-- Equivalent left join (cleaner)
FROM b LEFT JOIN a ON b.a_id = a.id
```
