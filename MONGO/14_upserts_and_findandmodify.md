# 14. Upserts and findAndModify

## Learning objectives
- Understand upsert.
- Use `upsert: true`.
- Understand `findAndModify` and modern `findOneAnd...` methods.

## What is an upsert?
Upsert means update + insert:
- If a matching document exists, update it.
- If no document matches, insert a new document based on the filter and update.

## Upsert with updateOne()

```javascript
db.books.updateOne(
  { title: "MongoDB Basics" },
  {
    $set: {
      author: "Ravi",
      price: 500,
      stock: 10
    }
  },
  { upsert: true }
)
```

If a matching title exists, it is updated. Otherwise, MongoDB inserts a document. The result can include `upsertedId` when an insert occurs.

## $setOnInsert
`$setOnInsert` applies fields only when the upsert inserts a new document.

```javascript
db.books.updateOne(
  { title: "MongoDB Basics" },
  {
    $set: { price: 550 },
    $setOnInsert: {
      author: "Ravi",
      stock: 10,
      createdAt: new Date()
    }
  },
  { upsert: true }
)
```

If a document already exists, only `price` is set. If a new document is inserted, the `$setOnInsert` fields are also applied.

## What is findAndModify?
`findAndModify` is a MongoDB command that finds a document and can update or remove it, with options to return a document. Modern shell and driver APIs commonly use:
- `findOneAndUpdate()`
- `findOneAndReplace()`
- `findOneAndDelete()`

## findOneAndUpdate()

```javascript
db.books.findOneAndUpdate(
  { title: "MongoDB Basics" },
  { $inc: { stock: -1 } },
  { returnDocument: "after" }
)
```

This updates one matching document and returns the updated version because `returnDocument` is `"after"`. Use `"before"` to request the pre-update version. Specify the option rather than relying on defaults.

## findOneAndUpdate() with upsert

```javascript
db.books.findOneAndUpdate(
  { title: "New Database Guide" },
  {
    $set: { author: "Meena", price: 450 },
    $setOnInsert: { stock: 5 }
  },
  { upsert: true, returnDocument: "after" }
)
```

## Other findOneAnd... methods

Replace one and return a document:

```javascript
db.books.findOneAndReplace(
  { title: "Old Guide" },
  { title: "New Guide", author: "Kumar", price: 600 },
  { returnDocument: "after" }
)
```

Delete one and return the deleted document:

```javascript
db.books.findOneAndDelete({ title: "Temporary Book" })
```

## Comparison

| Operation | Purpose |
|---|---|
| `updateOne()` | Update one matching document |
| `updateOne(..., { upsert: true })` | Update or insert if not found |
| `findOneAndUpdate()` | Update one and return a document |
| `findOneAndReplace()` | Replace one and return a document |
| `findOneAndDelete()` | Delete one and return the deleted document |

## Real-world example: reduce stock for a purchase

```javascript
db.books.findOneAndUpdate(
  {
    title: "MongoDB Basics",
    stock: { $gt: 0 }
  },
  { $inc: { stock: -1 } },
  { returnDocument: "after" }
)
```

The filter prevents a stock decrement when stock is zero. The single-document update is atomic. A real order workflow must also handle the case where no document matches and consider the wider transaction/business requirements.

## Practical exercise
1. Upsert a title that does not exist.
2. Run the same upsert again with a different price.
3. Confirm it updates rather than inserting another matching title.
4. Use `$setOnInsert` for `createdAt`.
5. Use `findOneAndUpdate()` with `returnDocument: "after"`.
6. Try a non-matching filter without upsert.

## Common mistakes
- Forgetting `upsert: true`.
- Assuming upsert always inserts; it updates when a match exists.
- Assuming `$setOnInsert` runs on every update.
- Not requesting the post-update document when needed.
- Assuming one atomic document update makes a multi-document workflow atomic.

## Knowledge check
1. What does upsert mean?
2. What happens if a match exists?
3. What happens if no match exists?
4. What is `$setOnInsert` for?
5. What does `returnDocument: "after"` request?

## Quick revision
Upsert updates or inserts. `$setOnInsert` applies only on insertion. `findOneAndUpdate()` updates one document and can return its before/after version.
