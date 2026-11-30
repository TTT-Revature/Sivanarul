# Join Overview

## 1. Why Do We Need Joins?

Relational databases are designed around **normalization** — splitting data into separate, focused tables to eliminate redundancy. The result is that related information lives in different tables.

A **JOIN** is the SQL mechanism that **reassembles related rows** from two or more tables into a single combined result set, based on a matching condition (usually a Foreign Key to Primary Key relationship).

```text
CUSTOMERS table        ORDERS table
+----+--------+        +----+----------+--------+
| id | name   |        | id | cust_id  | total  |
+----+--------+        +----+----------+--------+
|  1 | Alice  |        |101 |    1     | 250.00 |
|  2 | Bob    |        |102 |    2     |  75.00 |
|  3 | Charlie|        |103 |    1     | 410.00 |
+----+--------+        +----+----------+--------+
                            ↑
                        Foreign Key references CUSTOMERS.id

JOIN Result:
+----+--------+-----+----------+--------+
| id | name   | oid | cust_id  | total  |
+----+--------+-----+----------+--------+
|  1 | Alice  | 101 |    1     | 250.00 |
|  2 | Bob    | 102 |    2     |  75.00 |
|  1 | Alice  | 103 |    1     | 410.00 |
+----+--------+-----+----------+--------+
```

---

## 2. Types of JOINs

```text
                  Table A     Table B
                 +-------+   +-------+
                 |       |   |       |
                 |  A∩B  |   |       |
                 |       |   |       |
                 +-------+   +-------+

INNER JOIN:   Only matching rows (intersection A∩B)
LEFT JOIN:    All of A + matching from B (unmatched B = NULL)
RIGHT JOIN:   All of B + matching from A (unmatched A = NULL)
FULL JOIN:    Everything from A and B (unmatched on either side = NULL)
CROSS JOIN:   Every row of A paired with every row of B (Cartesian product)
SELF JOIN:    Table joined with itself
```

---

## 3. Summary Comparison Table

| JOIN Type | Rows Returned |
|:---|:---|
| `INNER JOIN` | Only rows with a match in both tables |
| `LEFT (OUTER) JOIN` | All rows from left table + matching rows from right |
| `RIGHT (OUTER) JOIN` | All rows from right table + matching rows from left |
| `FULL (OUTER) JOIN` | All rows from both tables |
| `CROSS JOIN` | Cartesian product (n × m rows) |
| `SELF JOIN` | Rows from a table matched against itself |

---

## 4. The ON Clause: Specifying the Join Condition

```sql
-- General JOIN syntax
SELECT table1.column, table2.column
FROM table1
[JOIN_TYPE] table2
ON table1.matching_column = table2.matching_column;
```

---

## 5. Aliases for Readability

Always use **table aliases** when joining — they make queries far more readable:

```sql
-- Without aliases (verbose)
SELECT employees.first_name, departments.department_name
FROM employees
INNER JOIN departments ON employees.department_id = departments.department_id;

-- With aliases (clean)
SELECT e.first_name, d.department_name
FROM employees e
INNER JOIN departments d ON e.department_id = d.department_id;
```

---

## 6. Joining Multiple Tables

You can chain multiple JOINs:

```sql
SELECT
    c.full_name AS customer,
    o.order_id,
    p.product_name,
    oi.quantity
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
INNER JOIN order_items oi ON o.order_id = oi.order_id
INNER JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'COMPLETED'
ORDER BY o.order_id;
```

---

## 7. Common JOIN Mistakes

1. **Missing the ON clause**: Creates a Cartesian product — extremely expensive on large tables.
2. **Column ambiguity**: When both tables have a column named `id`, you must qualify it: `c.id` vs `o.id`.
3. **Using the wrong join type**: Inner join when you need left join causes "missing data" bugs.
