# 13. deleteOne() and deleteMany()

## Learning objectives
Delete one or multiple matching documents and distinguish deletion from dropping a collection.

## deleteOne()
Deletes the first document matching the filter.

```javascript
db.books.deleteOne({ title: "The Alchemist" })
```

If multiple documents match, only one is deleted. Use a unique filter to target a specific record.

## deleteMany()
Deletes every document matching the filter.

```javascript
db.books.deleteMany({ category: "Poetry" })
```

## Important: empty filter
```javascript
db.books.deleteMany({})
```

This deletes every document in the collection. It does not drop the collection itself. Use only when intentionally emptying the collection.

## Check before deleting
First inspect the filter:

```javascript
db.books.find({ category: "Poetry" })
```

Then, only after verifying the results:

```javascript
db.books.deleteMany({ category: "Poetry" })
```

The result includes `deletedCount`.

## Delete vs drop
Delete matching documents:

```javascript
db.books.deleteMany({ category: "Poetry" })
```

Drop the whole collection:

```javascript
db.books.drop()
```

Dropping removes the collection and its associated indexes. It is different from deleting its documents.

## Comparison

| Method | Behaviour |
|---|---|
| `deleteOne()` | Deletes at most one matching document |
| `deleteMany()` | Deletes all matching documents |

## Practical exercise
1. Find a test book by title.
2. Delete it using `deleteOne()`.
3. Find documents in a test category.
4. Delete those documents using `deleteMany()`.
5. Check `deletedCount` and inspect the remaining documents.

## Safety checklist
- Inspect the filter first.
- Be especially careful with `{}`.
- Do not confuse `deleteMany()` and `drop()`.
- Keep backups for data that matters.

## Knowledge check
1. Which method deletes at most one match?
2. Which deletes all matches?
3. What does `deleteMany({})` do?
4. Does `deleteMany()` remove the collection?
5. What does `deletedCount` report?

## Quick revision
`deleteOne()` removes one match at most; `deleteMany()` removes all matches; `drop()` removes the collection.
