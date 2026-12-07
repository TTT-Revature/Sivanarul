# 36. `$lookup` for Joining Collections

## Learning objectives
- Combine related documents across two collections using `$lookup`.
- Understand that `$lookup` behaves as a **left outer join** and outputs an array.
- Use **pipeline `$lookup`** (`let` + `pipeline`) to filter or project joined documents efficiently.

---

## 1. What is `$lookup`?
When you use **referencing** across collections (for example, `orders` referencing `customers`, or `enrollments` referencing `courses`), `$lookup` performs a **left outer join** to bring matching documents from another collection in the **same database**.

```mermaid
flowchart LR
    Left["orders (customerId)"] --> Join["$lookup from customers"]
    Right["customers (_id)"] --> Join
    Join --> Out["Order doc + customerInfo: [...]"]
```

---

## 2. Basic `$lookup` Syntax (Equality Match)

```javascript
{
  $lookup: {
    from: "<foreign collection>",
    localField: "<field from input docs>",
    foreignField: "<field from foreign collection>",
    as: "<output array field name>"
  }
}
```

### Example: Join `orders` with `customers`
Suppose `customers` and `orders` look like:

```javascript
// customers
{ _id: 101, name: "Arun", city: "Chennai" }

// orders
{ _id: 4001, customerId: 101, grandTotal: 570 }
{ _id: 4002, customerId: 999, grandTotal: 250 } // no matching customer
```

Run `$lookup`:

```javascript
db.orders.aggregate([
  {
    $lookup: {
      from: "customers",
      localField: "customerId",
      foreignField: "_id",
      as: "customerDetails"
    }
  }
])
```

### What does the output look like?
- For order `4001`: `customerDetails: [{ _id: 101, name: "Arun", city: "Chennai" }]`
- For order `4002`: `customerDetails: []` (**left outer join** keeps order `4002` with an empty array!)

---

## 3. Flattening 1:1 Join Results with `$unwind`
Since `as` always produces an array, combine `$lookup` with `$unwind` (`preserveNullAndEmptyArrays: true`) to flatten 1:1 / parent lookups cleanly:

```javascript
db.orders.aggregate([
  {
    $lookup: {
      from: "customers",
      localField: "customerId",
      foreignField: "_id",
      as: "customer"
    }
  },
  {
    $unwind: {
      path: "$customer",
      preserveNullAndEmptyArrays: true
    }
  },
  {
    $project: {
      _id: 1,
      grandTotal: 1,
      customerName: "$customer.name",
      city: "$customer.city"
    }
  }
])
```

---

## 4. Joining When `localField` Is an Array
If `localField` is an array of IDs (e.g., `students.courseIds: ["CS101", "DB201"]`), `$lookup` automatically matches **every ID** in the array against `courses._id`:

```javascript
db.students.aggregate([
  { $match: { _id: 101 } },
  {
    $lookup: {
      from: "courses",
      localField: "courseIds",
      foreignField: "_id",
      as: "enrolledCourses"
    }
  }
])
```

---

## 5. Advanced: Pipeline `$lookup` (`let` + `pipeline`)
Basic `$lookup` only checks equality (`localField == foreignField`) and returns **all fields** of every matched foreign document.

When you want **extra filtering**, **sorting**, **limiting**, or **projection** on the joined collection, use a sub-pipeline:

```javascript
// For each book, join ONLY its 2 highest-rated reviews (not all 5,000!)
db.books.aggregate([
  {
    $lookup: {
      from: "all_reviews",
      let: { bookCode: "$_id" },
      pipeline: [
        {
          $match: {
            $expr: {
              $and: [
                { $eq: ["$bookId", "$$bookCode"] },
                { $gte: ["$rating", 4] }
              ]
            }
          }
        },
        { $sort: { rating: -1 } },
        { $limit: 2 },
        { $project: { _id: 0, user: 1, rating: 1, comment: 1 } }
      ],
      as: "topReviews"
    }
  }
])
```

- Single `$` (`"$bookId"`) = field on the foreign collection (`all_reviews`).
- Double `$$` (`"$$bookCode"`) = variable defined in `let` from the input collection (`books`).

*(Note: In MongoDB 5.0+, you can also combine `localField`/`foreignField` directly with `pipeline` for concise indexed equality + sub-filtering!)*

---

## 6. Performance Tips for `$lookup`
1. **Always index `foreignField`** in the `from` collection! Without an index, every single left document triggers a full `COLLSCAN` on the joined collection. (`_id` is already indexed automatically.)
2. **Filter left documents first** with `$match` before running `$lookup`.
3. **Avoid excessive `$lookup` joins:** If you join the same collections on almost every page load, consider embedding or using the **Extended Reference** pattern.

## Common mistakes
- Forgetting that `$lookup` outputs an **array**, then trying to access `"$customer.name"` directly (actually works via array field extraction in projections, or becomes a 1-element array instead of scalar — `$unwind` makes it a clean object!).
- Using `$unwind` without `preserveNullAndEmptyArrays: true`, accidentally deleting unmatched left documents.
- Joining on an unindexed `foreignField` across large collections.

## Practical exercise
1. Create `authors` (`_id`, `name`, `country`) and `books` (`title`, `authorId`, `price`) in `mongosh`.
2. Join `books` with `authors` using `$lookup` and flatten with `$unwind` (`preserveNullAndEmptyArrays: true`).
3. Create an index on `books.authorId` and run a reverse `$lookup` from `authors` to list every author alongside an array of their books (with `price >= 400` using `let` + `pipeline`).

## Knowledge check
1. What kind of SQL join is `$lookup` equivalent to?
2. What type of value does the `as` output field always hold?
3. What are the 4 required parameters in a basic equality `$lookup`?
4. When do you need `let` and `pipeline` inside `$lookup`?
5. Why is indexing `foreignField` critical for `$lookup` speed?

## Quick revision
- `$lookup` performs a left outer join (`from`, `localField`, `foreignField`, `as`).
- Outputs an array; pair with `$unwind` (`preserveNullAndEmptyArrays: true`) to flatten 1:1 matches.
- Use `let` + `pipeline` to filter, sort, limit, or shape joined documents, and always index `foreignField`.
