# 34. `$match`, `$project` and `$group`

## Learning objectives
- Filter documents in a pipeline with `$match`.
- Reshape, rename, and calculate fields using `$project`.
- Summarize documents and calculate aggregates with `$group` and accumulator operators.

---

## 1. `$match` — Filtering Documents
`$match` filters documents using standard MongoDB query operators (`$eq`, `$gt`, `$in`, `$and`, `$or`), acting like SQL `WHERE` (or `HAVING` when placed after `$group`).

```javascript
// Filter Programming or Database books that are in stock
db.books.aggregate([
  {
    $match: {
      category: { $in: ["Programming", "Database"] },
      stock: { $gt: 0 }
    }
  }
])
```

**Golden Rule:** Place `$match` **as early as possible** in your pipeline so fewer documents move downstream and MongoDB can use collection indexes!

---

## 2. `$project` — Reshaping & Computing Fields
`$project` controls which fields pass to the next stage, renames fields, and computes new expressions:
- `1` → keep field
- `0` → exclude field (`_id: 0` suppresses `_id`)
- `newName: "$oldField"` → rename a field
- `newField: { <expression> }` → compute a derived value

```javascript
db.books.aggregate([
  {
    $project: {
      _id: 0,
      bookTitle: "$title",
      category: 1,
      unitPrice: "$price",
      inventoryValue: { $multiply: ["$price", "$stock"] },
      inStock: { $gt: ["$stock", 0] }
    }
  }
])
```

### Useful expression operators inside `$project`
- **Arithmetic:** `$add`, `$subtract`, `$multiply`, `$divide`, `$round`
- **Strings:** `$concat`, `$toUpper`, `$toLower`, `$substrCP`
- **Conditionals:** `$cond` (`if` / `then` / `else`)

```javascript
// Label each book as "In Stock" or "Out of Stock"
db.books.aggregate([
  {
    $project: {
      _id: 0,
      title: 1,
      availability: {
        $cond: {
          if: { $gt: ["$stock", 0] },
          then: "In Stock",
          else: "Out of Stock"
        }
      }
    }
  }
])
```

---

## 3. `$group` — Grouping & Aggregating
`$group` collapses multiple documents into one summary document per distinct `_id` key (similar to SQL `GROUP BY`).

### Common grouping keys
1. **Group everything together (`_id: null`)**:
```javascript
db.books.aggregate([
  {
    $group: {
      _id: null,
      totalBooks: { $sum: 1 },
      totalCopies: { $sum: "$stock" },
      avgPrice: { $avg: "$price" },
      minPrice: { $min: "$price" },
      maxPrice: { $max: "$price" }
    }
  }
])
```

2. **Group by one field (`_id: "$category"`)**:
```javascript
db.books.aggregate([
  {
    $group: {
      _id: "$category",
      count: { $sum: 1 },
      totalStock: { $sum: "$stock" },
      avgPrice: { $avg: "$price" },
      titles: { $push: "$title" }
    }
  }
])
```

3. **Group by multiple fields (compound `_id`)**:
```javascript
db.books.aggregate([
  {
    $group: {
      _id: { category: "$category", available: "$available" },
      count: { $sum: 1 }
    }
  }
])
```

### Key `$group` accumulators

| Accumulator | Purpose | Example |
|---|---|---|
| `$sum` | Count (`1`) or total numeric field (`"$stock"`) | `{ $sum: 1 }` |
| `$avg` | Average of numeric field | `{ $avg: "$price" }` |
| `$min` / `$max` | Lowest / highest value in group | `{ $max: "$price" }` |
| `$push` | Collect all values into an array (allows duplicates) | `{ $push: "$title" }` |
| `$addToSet` | Collect unique values into an array | `{ $addToSet: "$author" }` |
| `$first` / `$last` | First / last value encountered (pair with `$sort` before `$group`) | `{ $first: "$title" }` |

---

## 4. Combining `$match` + `$group` + `$match` (`HAVING`) + `$project`

```javascript
db.books.aggregate([
  // 1. SQL WHERE: Keep in-stock books only
  { $match: { stock: { $gt: 0 } } },

  // 2. SQL GROUP BY: Summarize by category
  {
    $group: {
      _id: "$category",
      bookCount: { $sum: 1 },
      avgPrice: { $avg: "$price" },
      totalStock: { $sum: "$stock" }
    }
  },

  // 3. SQL HAVING: Keep only categories with 2+ in-stock books
  { $match: { bookCount: { $gte: 2 } } },

  // 4. Clean output shape
  {
    $project: {
      _id: 0,
      category: "$_id",
      bookCount: 1,
      totalStock: 1,
      avgPrice: { $round: ["$avgPrice", 2] }
    }
  }
])
```

## Common mistakes
- Using update operators or non-aggregation syntax inside `$group`.
- Forgetting that `$group` **drops** any field not included in `_id` or an accumulator.
- Writing `_id: "category"` instead of `_id: "$category"`.
- Putting `$project` before `$group` and accidentally dropping a field needed later in `$group`.

## Practical exercise
1. Use `$match` and `$project` to return `title`, `price`, and a computed `discountedPrice` (`price * 0.90`) for `"Programming"` books.
2. Use `$group` with `_id: null` to calculate total books, minimum price, maximum price, and average price across all books.
3. Group books by `author` and collect each author's book titles using `$push` (or unique categories using `$addToSet`).
4. Group by `category`, filter categories whose `totalStock >= 10` using a second `$match`, and format `category: "$_id"` cleanly with `$project`.

## Knowledge check
1. What does `_id: null` mean inside a `$group` stage?
2. How does a `$match` placed before `$group` differ from a `$match` placed after `$group`?
3. Which accumulator counts matching documents per group?
4. What happens to fields not listed in `$project` when using inclusion projection?
5. Difference between `$push` and `$addToSet` inside `$group`?

## Quick revision
- `$match` filters documents (SQL `WHERE` before `$group`, SQL `HAVING` after `$group`).
- `$project` shapes output documents and evaluates expressions.
- `$group` aggregates documents by `_id` using `$sum`, `$avg`, `$min`, `$max`, `$push`, `$addToSet`.
