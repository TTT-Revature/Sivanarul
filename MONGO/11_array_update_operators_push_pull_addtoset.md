# 11. Array Update Operators — $push, $pull and $addToSet

## Learning objectives
Understand arrays and add/remove elements using MongoDB update operators.

## Array field
An array stores multiple values in one field.

```javascript
{
  title: "Python Programming",
  tags: ["Python", "Beginner", "Programming"]
}
```

## $push — add an element
`$push` appends a value, even if the same value is already present.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $push: { tags: "Backend" } }
)
```

Add multiple separate elements with `$each`:

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $push: { tags: { $each: ["API", "MongoDB"] } } }
)
```

## $pull — remove matching elements
`$pull` removes all array elements matching a value or condition.

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $pull: { tags: "Beginner" } }
)
```

For an array of embedded review documents:

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $pull: { reviews: { rating: { $lt: 3 } } } }
)
```

This removes all review elements whose rating is below 3.

## $addToSet — add only if an equal value is absent
```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $addToSet: { tags: "MongoDB" } }
)
```

If an equal value already exists, it is not added again. `$each` can add several values while avoiding equal duplicates:

```javascript
db.books.updateOne(
  { title: "Python Programming" },
  { $addToSet: { tags: { $each: ["FastAPI", "Backend"] } } }
)
```

For embedded documents, equality compares the whole document, not just a chosen property.

## Comparison

| Operator | Action |
|---|---|
| `$push` | Adds an element; duplicates allowed |
| `$pull` | Removes all matching elements |
| `$addToSet` | Adds only if an equal value is absent |

## Practical exercise
Start with:

```javascript
{
  title: "Python Programming",
  tags: ["Python", "Beginner"]
}
```

1. Add `Backend` using `$push`.
2. Push `Python` again and observe the duplicate.
3. Remove `Beginner` using `$pull`.
4. Add `MongoDB` using `$addToSet`.
5. Add `MongoDB` again and verify no equal duplicate is added.

## Knowledge check
1. Which operator permits duplicates?
2. Which operator removes all matching elements?
3. Which operator avoids adding an equal existing value?
4. What does `$each` do?
5. Does `$addToSet` enforce uniqueness by one selected field in an embedded document?

## Quick revision
`$push` adds; `$pull` removes matches; `$addToSet` adds only if an equal value is absent.
