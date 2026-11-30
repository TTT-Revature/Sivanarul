# UPDATE and DELETE Statements

## 1. UPDATE Statement

`UPDATE` modifies existing column values in one or more rows that match a `WHERE` condition.

### Basic Syntax

```sql
UPDATE table_name
SET column1 = value1,
    column2 = value2
WHERE condition;
```

### Single Column Update
```sql
UPDATE employees
SET salary = 75000
WHERE employee_id = 101;
```

### Multiple Columns at Once
```sql
UPDATE employees
SET salary = 80000,
    department = 'Senior Engineering',
    updated_at = CURRENT_TIMESTAMP
WHERE employee_id = 101;
```

### Expression-Based Update (Calculate New Value)
```sql
-- Give everyone in IT a 10% raise
UPDATE employees
SET salary = salary * 1.10
WHERE department = 'IT';
```

### Update Using a Subquery
```sql
-- Set each product's price to match the latest supplier quote
UPDATE products
SET unit_price = (
    SELECT latest_price
    FROM supplier_quotes sq
    WHERE sq.product_id = products.product_id
    ORDER BY quote_date DESC
    LIMIT 1
)
WHERE product_id IN (101, 102, 103);
```

---

## 2. DELETE Statement

`DELETE` removes rows from a table that satisfy the `WHERE` condition.

### Basic Syntax

```sql
DELETE FROM table_name
WHERE condition;
```

### Delete a Single Row
```sql
DELETE FROM customers
WHERE customer_id = 42;
```

### Delete Multiple Rows with a Condition
```sql
-- Remove all cancelled orders older than 1 year
DELETE FROM orders
WHERE status = 'CANCELLED'
  AND order_date < CURRENT_DATE - INTERVAL '1 year';
```

### Delete Using a Subquery
```sql
-- Delete all orders belonging to inactive customers
DELETE FROM orders
WHERE customer_id IN (
    SELECT customer_id
    FROM customers
    WHERE is_active = FALSE
);
```

---

## 3. The Most Dangerous Mistake: Forgetting WHERE

```sql
-- ⚠️ DANGER: Updates ALL rows in the table
UPDATE employees SET salary = 50000;

-- ⚠️ DANGER: Deletes ALL rows in the table (but keeps structure)
DELETE FROM employees;
```

**Best Practice**: Always test with a `SELECT` using the same `WHERE` clause before running `UPDATE` or `DELETE`:

```sql
-- Step 1: Preview affected rows
SELECT * FROM employees WHERE department = 'Temp';

-- Step 2: If satisfied, run DELETE
DELETE FROM employees WHERE department = 'Temp';
```

---

## 4. UPDATE vs DELETE vs TRUNCATE

| Feature | UPDATE | DELETE | TRUNCATE |
|:---|:---|:---|:---|
| **Purpose** | Modify values in rows | Remove specific rows | Remove ALL rows instantly |
| **WHERE Clause** | ✅ Supported | ✅ Supported | ❌ Not supported |
| **Rollback-able** | ✅ Yes | ✅ Yes | ⚠️ Depends on DBMS |
| **Triggers Fire** | ✅ Yes | ✅ Yes | ❌ Bypasses triggers |
| **Performance** | Medium | Medium | Very fast |

---

## 5. Using RETURNING to Confirm Changes (PostgreSQL)

```sql
-- See which rows were updated
UPDATE employees
SET status = 'PROMOTED'
WHERE performance_rating >= 9.0
RETURNING employee_id, first_name, last_name, status;

-- See which rows were deleted
DELETE FROM sessions
WHERE expires_at < CURRENT_TIMESTAMP
RETURNING session_token, user_id;
```

---

## 6. Best Practices

1. **Wrap in a transaction** for safety:
```sql
BEGIN;
DELETE FROM orders WHERE order_id = 500;
-- Review results, then:
COMMIT;
-- Or if something seems wrong:
ROLLBACK;
```

2. Test your `WHERE` clause with `SELECT` first.
3. Take a backup before bulk `DELETE` or `UPDATE` operations on production.
