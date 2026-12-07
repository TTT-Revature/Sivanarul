# 16. Sort, Limit and Skip

## Learning objectives
- Order query results with `sort()`.
- Restrict the number of returned documents with `limit()`.
- Skip documents with `skip()` and build page-by-page pagination.
- Understand MongoDB's execution order and performance trade-offs.

## `sort()` — ordering results
`sort()` arranges returned documents by one or more fields:
- `1` → ascending (A–Z, smallest to largest, oldest to newest)
- `-1` → descending (Z–A, largest to smallest, newest to oldest)

```javascript
// Lowest price first
db.books.find().sort({ price: 1 })

// Highest price first
db.books.find().sort({ price: -1 })
```

### Multi-field sorting
Sort by `category` ascending, then within each category sort by `price` descending:

```javascript
db.books.find().sort({ category: 1, price: -1 })
```

### Sorting on embedded fields
```javascript
db.books.find().sort({ "publisher.year": -1 })
```

*(Note: When a field is missing or `null`, ascending sort places those documents first. String sorting is case-sensitive by default unless you configure a collation.)*

## `limit()` — capping results
`limit(n)` stops after returning at most `n` documents:

```javascript
// Return any 3 books
db.books.find().limit(3)

// Return the 3 cheapest books
db.books.find().sort({ price: 1 }).limit(3)
```

*(Note: `limit(0)` means no limit and returns all matching documents.)*

## `skip()` — skipping documents
`skip(n)` ignores the first `n` documents in the result set:

```javascript
// Skip the first 2 books
db.books.find().sort({ price: 1 }).skip(2)
```

## Pagination with `sort()`, `skip()` and `limit()`
Always combine `sort()` with `skip()` and `limit()` so pages stay consistent:

```javascript
// Formula: .skip((pageNumber - 1) * pageSize).limit(pageSize)

// Page 1 (3 items per page)
db.books.find({}, { _id: 0, title: 1, price: 1 })
  .sort({ price: 1 })
  .skip(0)
  .limit(3)

// Page 2 (3 items per page)
db.books.find({}, { _id: 0, title: 1, price: 1 })
  .sort({ price: 1 })
  .skip(3)
  .limit(3)
```

## Execution order (important!)
No matter what order you chain the methods in your code, MongoDB **always** applies them in this logical sequence:

```text
1. find() / filter
2. sort()
3. skip()
4. limit()
```

So these two queries produce the **exact same result**:

```javascript
db.books.find().sort({ price: -1 }).skip(2).limit(3)
db.books.find().limit(3).skip(2).sort({ price: -1 })
```

## Performance tip: large `skip()` values
For small datasets, `skip()` is fine. On collections with millions of documents, `skip(100000)` is slow because MongoDB still has to walk through and discard the first 100,000 entries.

For large datasets, **keyset (range-based) pagination** using the last seen `_id` or indexed field is much faster:

```javascript
// Page 1
db.books.find().sort({ _id: 1 }).limit(3)

// Next page (pass the last _id from Page 1)
db.books.find({ _id: { $gt: lastSeenId } }).sort({ _id: 1 }).limit(3)
```

## Comparison

| Method | Purpose | Example |
|---|---|---|
| `sort()` | Orders results (`1` asc, `-1` desc) | `.sort({ price: -1 })` |
| `limit()` | Maximum documents to return | `.limit(5)` |
| `skip()` | Number of documents to skip | `.skip(10)` |

## Common mistakes
- Using `skip()` and `limit()` without `sort()` — document order is not guaranteed, so items can repeat or disappear between pages.
- Assuming `.limit(3).sort({ price: -1 })` picks 3 random documents first and then sorts them (it actually sorts all matches first, then limits to 3).
- Using `0` instead of `1` or `-1` in `sort()`.

## Practical exercise
1. List all books sorted alphabetically by `title` ascending (`A → Z`).
2. Find the top 2 highest-priced books (show only `title` and `price`).
3. Sort books by `category` ascending and `stock` descending.
4. Retrieve Page 2 of books sorted by `title` with 3 books per page.
5. Find the 2nd and 3rd cheapest books (`sort` + `skip(1)` + `limit(2)`).

## Knowledge check
1. Which sort value sorts in descending order?
2. In what order does MongoDB execute `sort()`, `skip()`, and `limit()`?
3. Why should you always pair `skip()` and `limit()` with `sort()`?
4. What does `limit(0)` do?
5. Why can very large `skip()` values hurt performance?

## Quick revision
- `sort({ field: 1 | -1 })` orders documents.
- `skip(n)` jumps past the first `n` documents; `limit(m)` caps output to `m`.
- Execution order is always: `find()` → `sort()` → `skip()` → `limit()`.
