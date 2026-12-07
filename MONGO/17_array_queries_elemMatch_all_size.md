# 17. Array Queries — `$elemMatch`, `$all` and `$size`

## Learning objectives
- Query documents based on values inside array fields.
- Match all required elements regardless of order with `$all`.
- Filter arrays by length using `$size`.
- Combine multiple conditions on a single array object using `$elemMatch`.

## Sample document structure
Consider books containing simple arrays (`tags`) and arrays of embedded objects (`reviews`):

```javascript
{
  title: "Python Programming",
  tags: ["Python", "Beginner"],
  reviews: [
    { user: "Arun", rating: 5, comment: "Clear examples" },
    { user: "Kavin", rating: 2, comment: "Needs more exercises" }
  ]
}
```

## Basic array matching

### Match any element in the array
If `tags` contains `"Python"`, the document matches:

```javascript
db.books.find({ tags: "Python" })
```

### Exact array match
Supplying an array checks for an **exact match** — same elements in the **same order**:

```javascript
// Matches ONLY if tags is ["Python", "Beginner"] in that exact order
db.books.find({ tags: ["Python", "Beginner"] })
```

### Query by array position (dot notation)
Use the zero-based index to match a specific slot:

```javascript
// Matches books where the first tag is "Python"
db.books.find({ "tags.0": "Python" })
```

## `$all` — match multiple elements in any order
`$all` matches documents whose array contains **every** specified element, regardless of position or extra elements:

```javascript
// Matches even if "Beginner" comes before "Python" or other tags exist
db.books.find({
  tags: { $all: ["Beginner", "Python"] }
})
```

| Query | Matches `["Python", "Beginner", "API"]`? |
|---|---|
| `{ tags: ["Beginner", "Python"] }` | No (order & length differ) |
| `{ tags: { $all: ["Beginner", "Python"] } }` | **Yes** |

## `$size` — match array length
`$size` matches documents where the array has an exact number of elements:

```javascript
// Books with exactly 2 tags
db.books.find({ tags: { $size: 2 } })
```

Important limitation: `$size` only accepts a fixed number (not `$gt` or `$lt`).
To check if an array has **at least 3 elements**, test whether index `2` exists:

```javascript
// Books with 3 or more tags (index 0, 1, 2 exist)
db.books.find({ "tags.2": { $exists: true } })
```

## `$elemMatch` — match multiple criteria on ONE array element

### The problem without `$elemMatch`
Suppose you run this query on `reviews`:

```javascript
// ⚠️ Caution: checks across ALL reviews independently
db.books.find({
  "reviews.user": "Arun",
  "reviews.rating": { $lt: 3 }
})
```

Our sample document **matches** even though Arun gave a rating of `5`! Why? Because one review has `user: "Arun"` and a *different* review (`Kavin`) has `rating: 2`.

### The solution with `$elemMatch`
`$elemMatch` requires that **at least one single array element** satisfies **all** conditions at the same time:

```javascript
// Checks if the SAME review has user "Arun" AND rating >= 4
db.books.find({
  reviews: {
    $elemMatch: {
      user: "Arun",
      rating: { $gte: 4 }
    }
  }
})
```

And if you run `$elemMatch` with `user: "Arun"` and `rating: { $lt: 3 }`, the sample document does **not** match because no single review meets both conditions.

`$elemMatch` also works on arrays of numbers (e.g., `scores: [70, 95]`):

```javascript
// At least one score between 80 and 90
db.books.find({
  scores: { $elemMatch: { $gte: 80, $lte: 90 } }
})
```

## Comparison

| Operator / Syntax | Purpose |
|---|---|
| `{ tags: "Python" }` | Array contains `"Python"` |
| `{ tags: ["A", "B"] }` | Exact array match (same elements & order) |
| `{ tags: { $all: ["A", "B"] } }` | Array contains both `"A"` and `"B"` in any order |
| `{ tags: { $size: 3 } }` | Array has exactly 3 elements |
| `{ reviews: { $elemMatch: { ... } } }` | One single element matches all conditions |

## Common mistakes
- Writing `{ tags: ["A", "B"] }` when you meant `$all` — exact matching fails if extra elements exist or the order differs.
- Trying `{ tags: { $size: { $gt: 2 } } }` — `$size` does not accept comparison operators directly.
- Querying embedded arrays with dot notation for multiple conditions (`"reviews.user": ..., "reviews.rating": ...`) when both must match the **same** array element — always use `$elemMatch` for that.

## Practical exercise
1. Find all books that have `"Python"` in `tags`.
2. Find books containing both `"Python"` and `"Beginner"` using `$all`.
3. Find books that have exactly 2 items in `tags` using `$size`.
4. Find books where the first tag (`tags.0`) is `"MongoDB"`.
5. Find books where at least one review has `user: "Arun"` AND `rating: 5` using `$elemMatch`.
6. Contrast the result of querying `"reviews.user": "Arun", "reviews.rating": { $lt: 3 }` with and without `$elemMatch`.

## Knowledge check
1. How does `{ tags: { $all: ["A", "B"] } }` differ from `{ tags: ["A", "B"] }`?
2. Can `$size` be used with `$gte` directly?
3. When is `$elemMatch` necessary for querying arrays of embedded documents?
4. How do you match the first element of an array using dot notation?
5. How can you find documents whose `tags` array has at least 3 items?

## Quick revision
- `{ array: value }` matches any element; `{ array: [...] }` checks exact order & contents.
- `$all` requires all listed values in any order.
- `$size` checks exact array length.
- `$elemMatch` forces all conditions to match within the **same** array element.
