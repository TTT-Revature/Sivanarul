# 15. Projection of Fields

## Learning objectives
- Return only the fields you need from a query.
- Understand inclusion (`1`), exclusion (`0`), and the special `_id` rule.
- Project embedded document fields and slice/filter array fields.

## What is projection?
By default, `find()` and `findOne()` return **every field** in matching documents. **Projection** selects which fields MongoDB should include or exclude in the returned documents.

Why use projection?
- Reduces network traffic and memory usage.
- Hides sensitive fields (such as passwords, internal notes, or tokens).
- Keeps output clean and readable in `mongosh`.

Projection is passed as the **second argument** to `find()` or `findOne()`:

```javascript
db.books.find(filter, projection)
```

## Inclusion projection (`1`)
Use `1` to keep only specific fields:

```javascript
db.books.find(
  { category: "Programming" },
  { title: 1, author: 1, price: 1 }
)
```

Output documents contain `title`, `author`, `price`, **and `_id`** (because `_id` is always included by default).

### Excluding `_id`
To hide `_id`, explicitly set `_id: 0`:

```javascript
db.books.find(
  {},
  { _id: 0, title: 1, price: 1 }
)
```

## Exclusion projection (`0`)
Use `0` to return all fields **except** the listed ones:

```javascript
db.books.find(
  {},
  { reviews: 0, tags: 0 }
)
```

This returns everything except `reviews` and `tags`.

## Important rule: do not mix `1` and `0`
You cannot mix inclusion and exclusion in the same projection — **except** for `_id`:

```javascript
// Valid: include title & price, exclude _id
db.books.find({}, { _id: 0, title: 1, price: 1 })

// Invalid: raises a projection error
db.books.find({}, { title: 1, stock: 0 })
```

## Projecting embedded document fields
Use dot notation (with quotes around the field path) to include or exclude fields inside nested objects:

```javascript
// Include only title and publisher's name
db.books.find({}, { _id: 0, title: 1, "publisher.name": 1 })

// Exclude only publisher's country while returning other fields
db.books.find({}, { "publisher.country": 0 })
```

## Array projection operators

### `$slice` — return a subset of array elements
```javascript
// First 2 tags only
db.books.find(
  { title: "Python Programming" },
  { _id: 0, title: 1, tags: { $slice: 2 } }
)

// Last tag only
db.books.find(
  { title: "Python Programming" },
  { _id: 0, title: 1, tags: { $slice: -1 } }
)

// Skip 1, then take 2 tags
db.books.find(
  { title: "Python Programming" },
  { _id: 0, title: 1, tags: { $slice: [1, 2] } }
)
```

### `$elemMatch` in projection — return only the first matching array element
```javascript
// Return only the first review with rating >= 4
db.books.find(
  { title: "Python Programming" },
  { _id: 0, title: 1, reviews: { $elemMatch: { rating: { $gte: 4 } } } }
)
```

## Comparison

| Projection | Behaviour |
|---|---|
| `{ title: 1, price: 1 }` | Returns `_id`, `title`, and `price` |
| `{ _id: 0, title: 1, price: 1 }` | Returns `title` and `price` only |
| `{ reviews: 0 }` | Returns all fields except `reviews` |
| `{ title: 1, stock: 0 }` | Invalid (cannot mix `1` and `0` except `_id`) |

## Common mistakes
- Putting projection fields inside the filter object:
  - Wrong: `db.books.find({ category: "Programming", title: 1 })`
  - Right: `db.books.find({ category: "Programming" }, { title: 1 })`
- Forgetting `{}` as the first argument when you want to project across all documents:
  - `db.books.find({}, { _id: 0, title: 1 })`
- Mixing inclusion (`1`) and exclusion (`0`) for fields other than `_id`.

## Practical exercise
1. Display only `title` and `price` for all books (keep `_id`).
2. Display only `title` and `category` without `_id`.
3. Display all fields except `tags` and `reviews` for Programming books.
4. Display `title` and only the first tag using `$slice`.
5. Use `findOne()` with projection to fetch only `title` and `stock` for `"Python Programming"`.

## Knowledge check
1. Which argument position in `find()` holds the projection document?
2. Is `_id` included or excluded by default in an inclusion projection?
3. Can you write `{ title: 1, stock: 0 }` in a single projection?
4. What does `{ tags: { $slice: -1 } }` return?
5. Why does projection improve application performance?

## Quick revision
- Projection selects returned fields (`find(filter, projection)`).
- `1` includes, `0` excludes, and `_id` is included unless set to `0`.
- Do not mix `1` and `0` (except `_id: 0`).
- Use dot notation for embedded fields and `$slice` / `$elemMatch` for arrays.
