# The INSERT Statement

## 1. Overview of INSERT

The `INSERT INTO` statement is the primary DML command used to add new rows of data into an existing database table.

---

## 2. Common INSERT Variations

### Variation A: Inserting Full Rows (Positional)
Specifying values for every column in the exact positional sequence of the table definition:
```sql
INSERT INTO customers 
VALUES (101, 'Liam', 'Smith', 'liam@example.com', CURRENT_DATE);
```
*(Caution: Strongly discouraged in production code because adding or rearranging columns in migrations will instantly break positional queries).*

### Variation B: Inserting with Explicit Column Lists (Best Practice)
Explicitly naming the target columns:
```sql
INSERT INTO customers (first_name, last_name, email)
VALUES ('Sophia', 'Martinez', 'sophia.m@example.com');
```
Columns omitted from the list will automatically receive their configured `DEFAULT` value, auto-incremented identity, or `NULL`.

### Variation C: Multi-Row Bulk Insert (High Performance)
Inserting multiple records in a single network round-trip significantly reduces transaction overhead:
```sql
INSERT INTO customers (first_name, last_name, email)
VALUES 
    ('Alexander', 'Wright', 'alex.w@example.com'),
    ('Emma', 'Johnson', 'emma.j@example.com'),
    ('Noah', 'Brown', 'noah.b@example.com');
```

### Variation D: Inserting from Another Table (`INSERT INTO ... SELECT`)
Copying or migrating data dynamically from one table to another:
```sql
INSERT INTO archived_customers (customer_id, full_name, email, archived_date)
SELECT customer_id, CONCAT(first_name, ' ', last_name), email, CURRENT_DATE
FROM customers
WHERE is_active = FALSE;
```

---

## 3. Handling Conflicts / Upserts

When inserting rows with primary keys or unique columns that might already exist, modern databases provide **Upsert (Update or Insert)** capabilities:

### PostgreSQL & SQLite Syntax: `ON CONFLICT`
```sql
INSERT INTO user_preferences (user_id, theme, notifications_enabled)
VALUES (42, 'dark', TRUE)
ON CONFLICT (user_id) 
DO UPDATE SET 
    theme = EXCLUDED.theme,
    notifications_enabled = EXCLUDED.notifications_enabled;
```
- `DO NOTHING`: Silently ignores duplicate conflicts without raising an exception.
- `DO UPDATE`: Updates existing conflicting records with the new incoming values.

### MySQL Syntax: `ON DUPLICATE KEY UPDATE`
```sql
INSERT INTO user_preferences (user_id, theme, notifications_enabled)
VALUES (42, 'dark', 1)
ON DUPLICATE KEY UPDATE 
    theme = VALUES(theme),
    notifications_enabled = VALUES(notifications_enabled);
```

---

## 4. Returning Inserted Data

In modern PostgreSQL, SQLite 3.35+, and MariaDB, you can return newly generated IDs or columns immediately without a second query using the **`RETURNING`** clause:

```sql
INSERT INTO orders (customer_id, total_amount)
VALUES (105, 249.99)
RETURNING order_id, created_at;
```

---

## 5. Summary & Best Practices

1. **Always specify explicit column lists** to protect against schema changes.
2. Use **bulk inserts** instead of row-by-row loops in application code.
3. Leverage **`RETURNING`** clauses to retrieve auto-generated IDs efficiently.
