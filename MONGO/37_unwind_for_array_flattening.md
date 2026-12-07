# 37. `$unwind` for Array Flattening

## Learning objectives
- Deconstruct arrays into separate documents using `$unwind`.
- Preserve documents with empty or missing arrays using `preserveNullAndEmptyArrays`.
- Track array positions with `includeArrayIndex` and aggregate flattened items cleanly.

## What does `$unwind` do?
`$unwind` takes an array field and produces **one output document for each element** in that array, copying all other fields onto every emitted document.

```text
Input (1 document):
{ _id: "T01", title: "Python Programming", tags: ["Python", "Backend"] }

                  │  $unwind: "$tags"
                  ▼

Output (2 documents):
{ _id: "T01", title: "Python Programming", tags: "Python" }
{ _id: "T01", title: "Python Programming", tags: "Backend" }
```

This is essential whenever you want to `$group`, `$sort`, or `$match` individual items inside an array (such as counting books per tag or revenue per order item).

---

## 1. Basic `$unwind` Example: Count Books per Tag
```javascript
db.books.aggregate([
  { $unwind: "$tags" },
  {
    $group: {
      _id: "$tags",
      bookCount: { $sum: 1 },
      books: { $push: "$title" }
    }
  },
  { $sort: { bookCount: -1 } }
])
```

---

## 2. Handling Empty or Missing Arrays (`preserveNullAndEmptyArrays`)

### The default trap
By default, if a document has:
- `tags: []` (empty array)
- `tags: null`
- no `tags` field at all

`$unwind: "$tags"` **silently drops that document** from the pipeline!

### The solution
Use the expanded object syntax with `preserveNullAndEmptyArrays: true`:

```javascript
db.books.aggregate([
  {
    $unwind: {
      path: "$tags",
      preserveNullAndEmptyArrays: true
    }
  }
])
```

Now documents with missing, `null`, or empty `tags` still stay in the stream (with `tags` missing or `null`).

---

## 3. Preserving Element Order with `includeArrayIndex`
If an array's element position matters (such as 1st tag vs 2nd tag, or rank in a list):

```javascript
db.books.aggregate([
  {
    $unwind: {
      path: "$tags",
      includeArrayIndex: "tagPosition",
      preserveNullAndEmptyArrays: true
    }
  },
  { $project: { _id: 0, title: 1, tag: "$tags", tagPosition: 1 } }
])
```

`tagPosition` receives `0`, `1`, `2`, ... (or `null` when preserved from an empty/missing array).

---

## 4. Real-World Example: Sales Breakdown from Embedded Order Items
Suppose orders look like:

```javascript
{
  _id: 4001,
  status: "COMPLETED",
  items: [
    { code: "T01", name: "Python Programming", qty: 1, unitPrice: 450 },
    { code: "B01", name: "Ruled Notebook 200pg", qty: 2, unitPrice: 60 }
  ]
}
```

Calculate total copies sold and revenue per item across all completed orders:

```javascript
db.orders.aggregate([
  // 1. Filter BEFORE unwinding!
  { $match: { status: "COMPLETED" } },

  // 2. Flatten items array
  { $unwind: "$items" },

  // 3. Aggregate per item code
  {
    $group: {
      _id: "$items.code",
      itemName: { $first: "$items.name" },
      totalQtySold: { $sum: "$items.qty" },
      totalRevenue: {
        $sum: { $multiply: ["$items.qty", "$items.unitPrice"] }
      }
    }
  },

  // 4. Best sellers first
  { $sort: { totalQtySold: -1 } }
])
```

---

## 5. Rebuilding an Array After Filtering (`$unwind` → `$match` → `$group`)
Sometimes you want to filter elements inside an embedded array and re-group back by `_id`:

```javascript
// Re-group books containing only reviews with rating >= 4
db.books.aggregate([
  { $unwind: "$reviews" },
  { $match: { "reviews.rating": { $gte: 4 } } },
  {
    $group: {
      _id: "$_id",
      title: { $first: "$title" },
      positiveReviews: { $push: "$reviews" }
    }
  }
])
```

*(Tip: For simply filtering array elements per document without `$group`ing across documents, `$filter` inside `$project` / `$addFields` is even faster because it avoids exploding and re-grouping!)*

## Common mistakes
- Writing `{ $unwind: "tags" }` instead of `{ $unwind: "$tags" }` (forgetting the `$` prefix raises an error).
- Dropping records unintentionally because `preserveNullAndEmptyArrays: true` wasn't specified.
- Unwinding **before** filtering with `$match` (multiplies document volume unnecessarily).

## Practical exercise
1. Run `{ $unwind: "$tags" }` on `db.books` and verify how many documents come out compared to `db.books.countDocuments()`.
2. Insert one book with `tags: []` and another without a `tags` field; compare `{ $unwind: "$tags" }` vs `{ $unwind: { path: "$tags", preserveNullAndEmptyArrays: true } }`.
3. Include `tagPosition` using `includeArrayIndex`.
4. Group flattened `tags` to find the top 3 most common tags across all books.

## Knowledge check
1. If 1 document has 4 elements in `tags`, how many documents does `$unwind: "$tags"` emit?
2. What happens by default when a document has an empty `tags: []` array?
3. Which option keeps documents with empty or missing arrays during `$unwind`?
4. What does `includeArrayIndex` add to each unwound document?
5. Why should `$match` on non-array fields generally come *before* `$unwind`?

## Quick revision
- `$unwind: "$arrayField"` splits an array into one document per element.
- Use `preserveNullAndEmptyArrays: true` to keep documents with missing/empty arrays.
- Use `includeArrayIndex` to record original zero-based positions.
- Always `$match` before `$unwind` whenever possible to minimize pipeline work.
