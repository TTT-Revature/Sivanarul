# 33. Aggregation Pipeline Concepts

## Learning objectives
- Understand what the **MongoDB Aggregation Pipeline** is and when to use it instead of `find()`.
- Learn how documents flow sequentially through **stages**.
- Understand field path expressions (`"$fieldName"`) and accumulator expressions.

## What is an aggregation pipeline?
While `find()` is great for filtering, sorting, and returning existing documents, applications frequently need to **transform**, **group**, **calculate totals**, or **join** data across collections (like SQL `GROUP BY`, `SUM`, `AVG`, and `JOIN`).

MongoDB's **Aggregation Pipeline** processes documents through an ordered sequence of **stages**, where the output of each stage becomes the input to the next stage:

```mermaid
flowchart LR
    Col["Collection: db.books"] --> S1["Stage 1: $match (filter)"]
    S1 --> S2["Stage 2: $group (summarize)"]
    S2 --> S3["Stage 3: $sort (order)"]
    S3 --> Out["Final Aggregated Results"]
```

### Syntax
Pass an array of stage objects to `db.collection.aggregate([...])`:

```javascript
db.books.aggregate([
  { $match: { stock: { $gt: 0 } } },
  { $group: { _id: "$category", totalBooks: { $sum: 1 }, avgPrice: { $avg: "$price" } } },
  { $sort: { totalBooks: -1 } }
])
```

---

## `find()` vs `aggregate()`

| Feature | `find()` | `aggregate()` |
|---|---|---|
| **Primary purpose** | Retrieve & filter individual documents | Transform, group, join, and analyze data |
| **Multi-step processing** | Fixed (`filter` → `sort` → `skip` → `limit`) | Flexible sequence of stages (`[$match, $group, $lookup, ...]`) |
| **Grouping & totals (`COUNT`, `SUM`, `AVG`)** | Not supported | Supported (`$group`, `$count`, `$bucket`) |
| **Collection joins** | Not supported | Supported (`$lookup`) |
| **Array flattening** | Not supported | Supported (`$unwind`) |

---

## Understanding stage syntax and expressions

### 1. Stage operators (`$match`, `$group`, `$project`, `$sort`, etc.)
Each object in the pipeline array has **one** top-level stage key starting with `$`. The same stage type can even appear multiple times in one pipeline (for example, `$match` before `$group`, and another `$match` after `$group`).

### 2. Field paths (`"$field"` vs `"field"`)
A critical rule in aggregation expressions:
- When a string starts with **`$`** inside a value position (like `"$price"`), MongoDB treats it as **"read the value of the `price` field from the current document"**.
- Without `$`, it is treated as a **literal string** (`"price"`).

```javascript
// "$category" reads the document's category value ("Programming", "Fiction", ...)
{ $group: { _id: "$category", totalStock: { $sum: "$stock" } } }

// ⚠️ Bug: groups ALL documents under the literal string "_id": "category"!
{ $group: { _id: "category", totalStock: { $sum: "$stock" } } }
```

### 3. Saving pipeline output (`$out` and `$merge`)
By default, `aggregate()` returns a cursor of results to the client without modifying stored data. If you want to save aggregated results into a collection:
- **`$merge`**: Updates or inserts summary results into an existing collection incrementally (recommended).
- **`$out`**: Completely replaces a target collection with the pipeline output.

---

## End-to-end example on `bookstore.books`
Calculate total inventory value per category for in-stock books, ranked highest to lowest:

```javascript
db.books.aggregate([
  // Stage 1: Keep only in-stock books
  { $match: { stock: { $gt: 0 } } },

  // Stage 2: Compute line inventory value per book
  {
    $addFields: {
      inventoryValue: { $multiply: ["$price", "$stock"] }
    }
  },

  // Stage 3: Group by category
  {
    $group: {
      _id: "$category",
      bookCount: { $sum: 1 },
      totalCopies: { $sum: "$stock" },
      totalValue: { $sum: "$inventoryValue" }
    }
  },

  // Stage 4: Sort highest inventory value first
  { $sort: { totalValue: -1 } }
])
```

## Common mistakes
- Passing multiple stage keys inside one object (`[{ $match: ..., $sort: ... }]`) instead of separate stage objects (`[{ $match: ... }, { $sort: ... }]`).
- Forgetting `$` when referencing field values (`_id: "category"` instead of `_id: "$category"`).
- Putting `$sort` or `$limit` without realizing stages run strictly in array order.

## Practical exercise
1. Write a basic aggregation pipeline that filters books with `price >= 300`, groups them by `category`, and counts how many books belong to each category.
2. Check what happens if you accidentally write `_id: "category"` instead of `_id: "$category"`.
3. Add a `$sort` stage to rank categories from highest book count to lowest.

## Knowledge check
1. How do stages in an aggregation pipeline pass data to one another?
2. What does `db.books.aggregate([])` (an empty pipeline) return?
3. Explain the difference between `"$price"` and `"price"` inside `$group`.
4. Can the same stage (like `$match`) appear more than once in a single pipeline?
5. What is the difference between `$merge` and `$out`?

## Quick revision
- `aggregate([stage1, stage2, ...])` transforms documents step by step.
- Each stage receives documents from the previous stage and outputs transformed documents to the next.
- Always prefix field references inside expressions with `$` (`"$price"`).
