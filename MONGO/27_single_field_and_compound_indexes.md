# 27. Single Field and Compound Indexes

## Learning objectives
- Understand why indexes dramatically speed up MongoDB queries.
- Create and drop **single field** and **compound** indexes.
- Apply the **leftmost prefix rule** and understand sort directions in compound indexes.

## Why indexes matter
Without an index, MongoDB must inspect **every document** in a collection to find matches — called a **collection scan (`COLLSCAN`)**. On 10 documents that takes milliseconds; on 10 million documents it becomes painfully slow.

An **index** is a compact, sorted **B-Tree** data structure that stores the values of specific fields along with pointers to the full documents. When a query matches an index, MongoDB performs an **index scan (`IXSCAN`)** and jumps directly to the matching records.

```mermaid
flowchart LR
    Q["Query: price = 550"] --> NoIdx["No Index -> COLLSCAN: Checks every document"]
    Q --> HasIdx["Index on price -> IXSCAN: Binary search in B-Tree"]
```

Every collection automatically has a unique single-field index on `_id`:

```javascript
db.books.getIndexes()
```

---

## 1. Single Field Indexes
A single-field index indexes **one** field across documents in a collection.

```javascript
// Create an ascending index on price
db.books.createIndex({ price: 1 })
```

- `1` = ascending order, `-1` = descending order.
- For a **single-field** index, MongoDB can traverse the B-Tree forward or backward, so `{ price: 1 }` supports both `.sort({ price: 1 })` and `.sort({ price: -1 })`.

### Indexing embedded (nested) fields
Use quoted dot notation just like in queries:

```javascript
db.books.createIndex({ "publisher.name": 1 })
```

Queries on `{ "publisher.name": "TechPress" }` now use this index.

---

## 2. Compound Indexes
A **compound index** indexes **multiple fields together** inside a single B-Tree, ordered from left to right.

```javascript
// First sorted by category ascending, then within each category by price descending
db.books.createIndex({ category: 1, price: -1 })
```

This speeds up queries filtering and/or sorting on both fields:

```javascript
db.books.find({ category: "Programming" }).sort({ price: -1 })
db.books.find({ category: "Programming", price: { $lt: 600 } })
```

*(Note: A single collection can have up to **64 indexes**, though you should keep far fewer in practice.)*

---

## 3. The Leftmost Prefix Rule (Critical!)
A compound index supports queries on **prefixes** of its fields (from left to right without skipping):

Suppose you create:
```javascript
db.books.createIndex({ category: 1, price: 1, stock: 1 })
```

Its **index prefixes** are:
1. `{ category: 1 }`
2. `{ category: 1, price: 1 }`
3. `{ category: 1, price: 1, stock: 1 }`

| Query Filter | Uses `{ category: 1, price: 1, stock: 1 }`? |
|---|---|
| `{ category: "Programming" }` | **Yes** (prefix 1) |
| `{ category: "Programming", price: 500 }` | **Yes** (prefix 2) |
| `{ category: "Programming", stock: 10 }` | **Partial** (`category` only; skips `price`) |
| `{ price: 500 }` | **No** (does not start with `category`) |
| `{ stock: 10 }` | **No** (does not start with `category`) |

Because `{ category: 1 }` is already a prefix of `{ category: 1, price: 1 }`, creating a separate single-field `{ category: 1 }` index is usually redundant!

---

## 4. Sort Direction in Compound Indexes
Unlike single-field indexes, field sort directions **matter** in compound indexes. MongoDB can read a compound index either **as defined** or **completely reversed**:

If index is `{ category: 1, price: -1 }`:
- `.sort({ category: 1, price: -1 })` → **Uses index** (exact match)
- `.sort({ category: -1, price: 1 })` → **Uses index** (exact reverse)
- `.sort({ category: 1, price: 1 })` → **Cannot use index for sort** (falls back to in-memory `SORT`)
- `.sort({ category: -1, price: -1 })` → **Cannot use index for sort**

---

## 5. Managing Indexes

```javascript
// List all indexes on a collection
db.books.getIndexes()

// Create an index with a custom readable name
db.books.createIndex(
  { category: 1, price: -1 },
  { name: "idx_category_price_desc" }
)

// Drop an index by name
db.books.dropIndex("idx_category_price_desc")

// Or drop by key specification
db.books.dropIndex({ price: 1 })
```

---

## 6. Trade-offs of Indexing
Indexes are **not free**:
- **Faster reads:** Queries avoid scanning full collections.
- **Slower writes:** Every `insert`, `update`, and `delete` on indexed fields must update those B-Trees too.
- **Memory usage:** Indexes consume RAM (ideally all active indexes fit in WiredTiger memory).

## Common mistakes
- Creating `{ category: 1 }` AND `{ category: 1, price: 1 }` separately when `{ category: 1, price: 1 }` already covers `{ category: 1 }` queries.
- Querying `{ price: 500 }` and expecting `{ category: 1, price: 1 }` to serve it efficiently (violates leftmost prefix).
- Indexing every single field in a write-heavy collection.

## Practical exercise
1. Run `db.books.getIndexes()` and inspect the default `_id_` index.
2. Create a single-field index on `price` (`{ price: 1 }`).
3. Create a compound index `{ category: 1, price: -1 }`.
4. Test queries on `{ category: "Programming" }`, `{ category: "Programming", price: { $gt: 400 } }`, and `{ price: 500 }`.
5. Drop the redundant `{ price: 1 }` index by name or key spec and verify with `getIndexes()`.

## Knowledge check
1. Why is `IXSCAN` faster than `COLLSCAN`?
2. Which index exists on every standard MongoDB collection automatically?
3. Can `{ price: 1 }` handle `.sort({ price: -1 })` efficiently?
4. Given `{ a: 1, b: 1, c: 1 }`, which query prefixes can use the index?
5. If an index is `{ category: 1, price: -1 }`, which reversed sort order can still walk the index without in-memory sorting?

## Quick revision
- Single-field indexes cover one field (either sort direction works).
- Compound indexes cover multiple fields following the **leftmost prefix rule**.
- Compound sort can match the index or its exact inverse (`1, -1` or `-1, 1`).
- Every extra index speeds up matching reads at the cost of RAM and write overhead.
