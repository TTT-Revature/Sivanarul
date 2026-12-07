# 12. updateOne(), updateMany() and replaceOne()

## Learning objectives
Update one document, update all matching documents, and replace a document's contents.

## updateOne()
Updates the first document matching the filter.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $set: { price: 599 } }
)
```

If several documents match, only one is updated. Use a unique filter when you need a specific document.

## updateMany()
Updates every document matching the filter.

```javascript
db.books.updateMany(
  { category: "Programming" },
  { $set: { available: true } }
)
```

Increase stock for all Database books:

```javascript
db.books.updateMany(
  { category: "Database" },
  { $inc: { stock: 5 } }
)
```

An empty filter `{}` matches every document, so use it carefully.

## replaceOne()
Replaces the contents of one matching document.

```javascript
db.books.replaceOne(
  { title: "Python Programming" },
  {
    title: "Advanced Python",
    author: "Anand",
    price: 700,
    stock: 12,
    category: "Programming"
  }
)
```

Fields omitted from the replacement are removed. MongoDB preserves the existing `_id` if the replacement does not supply a different one. An existing `_id` cannot be changed.

## Update vs replacement

Original:

```javascript
{
  _id: 1,
  title: "Python",
  price: 500,
  stock: 10,
  category: "Programming"
}
```

A `$set` update changes only selected fields:

```javascript
db.books.updateOne({ _id: 1 }, { $set: { price: 550 } })
```

A replacement:

```javascript
db.books.replaceOne(
  { _id: 1 },
  { title: "Python", price: 550 }
)
```

The replacement removes the old `stock` and `category` fields.

## Comparison

| Method | Behaviour |
|---|---|
| `updateOne()` | Updates one match |
| `updateMany()` | Updates every match |
| `replaceOne()` | Replaces one document's contents |

Update results can include `matchedCount`, `modifiedCount`, `upsertedCount` and `upsertedId`.

## Practical exercise
1. Change one book's price using `updateOne()`.
2. Set `available: true` for all Fiction books using `updateMany()`.
3. Increase all Programming books' stock by 2.
4. Use `replaceOne()` on a test document.
5. Compare its fields before and after replacement.

## Knowledge check
1. Which method updates one match?
2. Which updates all matches?
3. Which replaces document contents?
4. What happens to omitted fields during replacement?
5. What does `matchedCount` report?

## Quick revision
`updateOne()` = one; `updateMany()` = all matches; `replaceOne()` = replace one document's contents.
