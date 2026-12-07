# 09. Comparison and Logical Query Operators

## Learning objectives
Use comparison operators to compare values and logical operators to combine conditions.

## Comparison operators

| Operator | Meaning |
|---|---|
| `$eq` | Equal |
| `$ne` | Not equal |
| `$gt` | Greater than |
| `$gte` | Greater than or equal |
| `$lt` | Less than |
| `$lte` | Less than or equal |
| `$in` | Matches any value in an array |
| `$nin` | Matches none of the values in an array |

Examples:

```javascript
db.books.find({ price: { $eq: 550 } })
db.books.find({ category: { $ne: "Fiction" } })
db.books.find({ price: { $gt: 500 } })
db.books.find({ price: { $gte: 500 } })
db.books.find({ price: { $lt: 500 } })
db.books.find({ price: { $lte: 500 } })
db.books.find({ category: { $in: ["Programming", "Database"] } })
db.books.find({ category: { $nin: ["Fiction", "Poetry"] } })
```

## Logical operators

| Operator | Meaning |
|---|---|
| `$and` | Every condition must match |
| `$or` | At least one condition must match |
| `$not` | Negates an operator expression |
| `$nor` | None of the listed conditions may match |

### $and

```javascript
db.books.find({
  $and: [
    { price: { $gt: 300 } },
    { stock: { $gt: 5 } }
  ]
})
```

For different fields, an implicit AND is often simpler:

```javascript
db.books.find({ price: { $gt: 300 }, stock: { $gt: 5 } })
```

### $or

```javascript
db.books.find({
  $or: [
    { category: "Programming" },
    { category: "Database" }
  ]
})
```

### $not

```javascript
db.books.find({ price: { $not: { $gt: 500 } } })
```

Note: `$not` can also match documents where the field is missing.

### $nor

```javascript
db.books.find({
  $nor: [
    { category: "Fiction" },
    { category: "Poetry" }
  ]
})
```

## Combined example

Find books with stock available and either Programming or Database category:

```javascript
db.books.find({
  stock: { $gt: 0 },
  $or: [
    { category: "Programming" },
    { category: "Database" }
  ]
})
```

## Practical exercise
1. Find books costing more than 400.
2. Find books costing 500 or less.
3. Find Programming or Database books.
4. Find books with stock greater than zero and price below 700.
5. Find books that are neither Fiction nor Poetry.
6. Find books whose category is not Programming.

## Knowledge check
1. Which operator means greater than or equal?
2. Difference between `$and` and `$or`?
3. Which operator matches values from a list?
4. What does `$nor` mean?
5. What should you check when querying numeric fields?

## Quick revision
Comparison operators compare values; logical operators combine or negate conditions. `$gt`, `$gte`, `$lt`, `$lte`, `$eq`, `$ne`, `$in`, `$nin`, `$and`, `$or`, `$not`, `$nor`.
