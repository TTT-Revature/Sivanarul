# 28. Multikey Indexes on Arrays

## Learning objectives
- Understand how MongoDB indexes array fields using **multikey indexes**.
- Create single-field and compound multikey indexes on scalar arrays and embedded document arrays.
- Know the key limitations of multikey indexes (parallel arrays rule, shard keys, covered queries).

## What is a multikey index?
When you create an index on a field that holds an **array**, MongoDB automatically builds a **multikey index**. You do not pass any special flag — `createIndex()` handles it automatically whenever any document contains an array in that field.

For each document, MongoDB creates **one index entry for every element** in the array, all pointing to the same document:

```javascript
// Document in db.books
{
  _id: "T01",
  title: "Python Programming",
  tags: ["Python", "Backend", "API"]
}
```

Index `{ tags: 1 }` creates three B-Tree entries pointing to `"T01"`:
- `"API"` → `"T01"`
- `"Backend"` → `"T01"`
- `"Python"` → `"T01"`

---

## 1. Creating Multikey Indexes

### A. On a simple array of values
```javascript
db.books.createIndex({ tags: 1 })

// Now fast via IXSCAN:
db.books.find({ tags: "Python" })
db.books.find({ tags: { $in: ["Python", "MongoDB"] } })
```

### B. On an array of embedded documents
Suppose books store an array of `reviews`:

```javascript
{
  title: "Python Programming",
  reviews: [
    { user: "Arun", rating: 5, comment: "Clear examples" },
    { user: "Kavin", rating: 2, comment: "Needs more exercises" }
  ]
}
```

Index nested fields inside the array:

```javascript
// Single field inside embedded array
db.books.createIndex({ "reviews.rating": -1 })

// Compound multikey index (both fields inside reviews + non-array field)
db.books.createIndex({ category: 1, "reviews.rating": -1 })
```

Query using `$elemMatch` or dot notation:

```javascript
db.books.find({
  reviews: { $elemMatch: { user: "Arun", rating: { $gte: 4 } } }
})
```

---

## 2. Crucial Multikey Limitations

### Limitation 1: Cannot index two array fields in one compound index!
In a single compound index, **at most ONE indexed field may be an array** in any document.

```javascript
// Document has TWO arrays: tags and scores
{
  title: "Python Programming",
  tags: ["Python", "Backend"],
  scores: [70, 88, 95]
}

// ❌ FAILS when inserting/indexing both arrays in one compound index!
db.books.createIndex({ tags: 1, scores: 1 })
// Error: cannot index parallel arrays [scores] [tags]
```

**Why does MongoDB block this?**
If a document had 100 tags and 100 scores, indexing the pairs would require `100 × 100 = 10,000` index entries for just one document — exploding storage and slowing writes!

**✅ Workaround:** Create two separate indexes instead:
```javascript
db.books.createIndex({ tags: 1 })
db.books.createIndex({ scores: 1 })
```

*(Note: Multiple fields from the **same** embedded object array like `{ "reviews.user": 1, "reviews.rating": 1 }` are allowed only when indexing paths inside that single array, not parallel top-level arrays.)*

### Limitation 2: Multikey indexes cannot cover queries on the array field
A **covered query** answers a query strictly from the index (`totalDocsExamined: 0`). Because a multikey index only stores individual element values (not the whole original array structure), MongoDB still has to fetch the document when projecting or returning that array field.

### Limitation 3: Other restrictions
- Multikey indexes **cannot** be `hashed` indexes.
- An array field **cannot** be used as a **shard key**.

---

## 3. Spotting a Multikey Index in `explain()`
When you inspect a query plan:

```javascript
db.books.find({ tags: "Python" }).explain("executionStats")
```

Inside the `IXSCAN` stage, MongoDB displays:

```javascript
"isMultiKey": true,
"multiKeyPaths": { "tags": ["tags"] }
```

*(Notice `isMultiKey` stays `false` until at least one document in the collection actually has an array stored in that field!)*

---

## 4. Performance Tip: Bounded Arrays
Because MongoDB inserts one index key per array element:
- A 5-element `tags` array adds 5 index keys on insert.
- A 10,000-element array forces 10,000 index insertions/deletions whenever updated!
Always keep indexed arrays reasonably sized (**1-to-Few** or **bounded**).

## Common mistakes
- Trying to create `{ tags: 1, scores: 1 }` when documents contain arrays in both fields.
- Indexing massive unbounded arrays, causing slow updates and bloated indexes.
- Assuming a `createIndex({ tags: 1 })` behaves differently from normal indexes — MongoDB converts it to multikey automatically as soon as an array document arrives.

## Practical exercise
1. Create a multikey index on `tags` (`db.books.createIndex({ tags: 1 })`).
2. Run `db.books.find({ tags: "MongoDB" }).explain("executionStats")` and verify `stage: "IXSCAN"` and `isMultiKey: true`.
3. Create an index on `"reviews.rating"` and query `{ "reviews.rating": { $gte: 4 } }`.
4. Attempt `db.books.createIndex({ tags: 1, scores: 1 })` on documents with both `tags` and `scores` arrays and observe the parallel-array error.

## Knowledge check
1. Do you need a special option to make an index "multikey"?
2. How many index entries does an array of 6 tags add for one document?
3. Why does MongoDB forbid indexing two separate array fields in the same compound index?
4. Can a multikey index be a hashed index?
5. How can you verify in `explain()` whether an index scan is multikey?

## Quick revision
- Multikey indexes automatically index every element of an array field.
- Great for `tags`, categories, and nested `reviews` arrays.
- Rule: **Never** combine two parallel array fields inside the same compound index.
- Keep indexed arrays small so writes and index trees stay fast.
