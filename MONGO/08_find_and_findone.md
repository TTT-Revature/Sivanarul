# 08. find() and findOne()

## Learning objectives
- Retrieve documents and filter results.
- Understand cursors, single-document results and projections.

## find()

`find()` returns a cursor for all documents matching a filter.

```javascript
db.books.find()
db.books.find({ category: "Programming" })
db.books.find({ author: "John Smith" })
```

## findOne()

`findOne()` returns one matching document, or `null` if none matches.

```javascript
db.books.findOne({ title: "Python Programming" })
```

If several documents match, it returns one; without sorting, do not assume which one.

## Comparison

| Feature | `find()` | `findOne()` |
|---|---|---|
| Result | Cursor of matching documents | One document or `null` |
| Multiple matches | Can return all | Returns one |
| No match | Empty cursor | `null` |

## Projection

Projection chooses which fields are returned.

```javascript
db.books.find(
  { category: "Programming" },
  { title: 1, author: 1, price: 1 }
)
```

`1` includes a field and `0` excludes it. `_id` is included by default unless excluded:

```javascript
db.books.find({}, { _id: 0, title: 1, price: 1 })
```

Do not mix inclusion and exclusion in one projection, except for `_id`.

## Sort and limit

```javascript
db.books.find().sort({ price: 1 })   // ascending
db.books.find().sort({ price: -1 })  // descending
db.books.find().limit(3)
db.books.find().sort({ price: 1 }).limit(3)
```

In mongosh, `find()` uses a cursor; results are displayed in batches.

## Practical exercise
1. Display all books.
2. Find books by one author.
3. Find one book in the Fiction category.
4. Display only title and price.
5. Sort by price descending.
6. Display the first two results.

## Knowledge check
1. What does `find()` return?
2. What does `findOne()` return if nothing matches?
3. What does `{ title: 1, price: 1 }` mean in a projection?
4. Which sort value means ascending?
5. Is `_id` included by default in an inclusion projection?

## Quick revision
- `find()` retrieves matching documents through a cursor.
- `findOne()` retrieves one matching document or `null`.
- Projection selects returned fields; sort and limit shape the results.
