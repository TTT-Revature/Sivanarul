# 10. Update Operators — $set, $inc and $unset

## Learning objectives
- Change or create fields with `$set`.
- Adjust numeric values with `$inc`.
- Remove fields with `$unset`.

## What are update operators?
They describe changes to fields in an existing document. The filter selects the document; the update document specifies the change.

## $set
Assigns a value to a field. If the field does not exist, it is created.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $set: { price: 600, available: true } }
)
```

## $inc
Increases or decreases a numeric field.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $inc: { stock: 5 } }
)
```

Decrease stock:

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $inc: { stock: -2 } }
)
```

If the field does not exist, `$inc` creates it with the specified value. If the existing field is not numeric, the update fails.

## $unset
Removes a field from a document.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $unset: { available: "" } }
)
```

`$unset` removes the field; it does not set it to `null`. Its supplied value is ignored.

## Comparison

| Operator | Purpose |
|---|---|
| `$set` | Assign/create a field |
| `$inc` | Add a numeric amount |
| `$unset` | Remove a field |

Verify an update:

```javascript
db.books.findOne({ title: "Python Programming" })
```

Check result fields such as `matchedCount` and `modifiedCount`. A match may produce no modification if the value was already the same.

## Practical exercise
1. Set a book price to 499.
2. Add a `publisher` field.
3. Increase stock by 10.
4. Decrease stock by 3.
5. Remove a temporary field.
6. Read the document after each update.

## Knowledge check
1. Which operator assigns a value?
2. Which operator increases stock?
3. Which operator removes a field?
4. Does `$unset` set a field to null?
5. What could `matchedCount: 0` mean?

## Quick revision
`$set` changes/creates; `$inc` adjusts numbers; `$unset` removes fields.
