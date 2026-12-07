# 18. Querying Embedded Documents

## Learning objectives
- Model and read nested (embedded) documents in MongoDB.
- Understand the critical difference between exact subdocument matching and dot notation.
- Filter, sort, and project nested fields reliably.

## What is an embedded document?
MongoDB lets you nest one document inside another instead of splitting related info into separate tables.

For example, add embedded `publisher` and `details` objects to a book:

```javascript
db.books.insertOne({
  title: "MongoDB Design Patterns",
  author: "Siva",
  category: "Database",
  price: 620,
  stock: 12,
  publisher: {
    name: "TechPress",
    country: "India",
    year: 2025,
    address: {
      city: "Chennai",
      pincode: "600001"
    }
  },
  details: {
    pages: 340,
    language: "English"
  }
})
```

## Method 1: Dot notation (recommended for querying fields)
Dot notation accesses fields inside an embedded document using quotes around the path: `"parent.child"`.

```javascript
// Find books published by TechPress
db.books.find({ "publisher.name": "TechPress" })

// Multi-level nesting: books published in Chennai
db.books.find({ "publisher.address.city": "Chennai" })
```

Dot notation matches documents regardless of what other fields exist inside `publisher` or in what order they were stored.

## Method 2: Exact embedded document match (use carefully!)
Passing an object directly checks for an **exact structural match** — every field, value, **and key order** must match identically:

```javascript
// ❌ Does NOT match our document because "year" and "address" are missing
db.books.find({
  publisher: { name: "TechPress", country: "India" }
})

// ❌ Also fails if field order differs from what is stored:
db.books.find({
  details: { language: "English", pages: 340 }
})

// ✅ Matches ONLY when all fields and exact order match:
db.books.find({
  details: { pages: 340, language: "English" }
})
```

Because exact matching is brittle, **prefer dot notation** whenever filtering on nested fields.

## Combining operators with embedded fields
All comparison and logical operators work normally with dot notation:

```javascript
// Books published from 2024 onward with > 300 pages
db.books.find({
  "publisher.year": { $gte: 2024 },
  "details.pages": { $gt: 300 }
})

// Books from India OR printed in English
db.books.find({
  $or: [
    { "publisher.country": "India" },
    { "details.language": "English" }
  ]
})
```

## Checking if an embedded field exists (`$exists`)
Not every document in `db.books` has a `publisher` object. Use `$exists` to find documents with or without nested fields:

```javascript
// Books that have publisher information
db.books.find({ publisher: { $exists: true } })

// Books missing publisher.year
db.books.find({ "publisher.year": { $exists: false } })
```

## Projecting and sorting embedded fields
```javascript
// Return only title and publisher city, sorted by publication year descending
db.books.find(
  { publisher: { $exists: true } },
  { _id: 0, title: 1, "publisher.name": 1, "publisher.address.city": 1 }
).sort({ "publisher.year": -1 })
```

## Updating embedded fields
Use dot notation with `$set` so only the targeted nested field changes (instead of overwriting the whole `publisher` object):

```javascript
db.books.updateOne(
  { title: "MongoDB Design Patterns" },
  { $set: { "publisher.year": 2026 } }
)
```

## Comparison

| Approach | Behaviour | When to use |
|---|---|---|
| Dot notation (`"publisher.name"`) | Matches specific nested field(s) | Almost always |
| Whole object (`publisher: { ... }`) | Exact match (all fields & exact order) | Only when comparing entire exact value objects |

## Common mistakes
- Forgetting quotes around dot notation: `{ publisher.name: "TechPress" }` causes a JavaScript syntax error! Always write `{ "publisher.name": "TechPress" }`.
- Using whole-object matching `{ details: { pages: 340 } }` when `details` also contains `language` — it will return 0 matches.
- Updating `{ $set: { publisher: { year: 2026 } } }` instead of `{ $set: { "publisher.year": 2026 } }` — the first one **overwrites and deletes** `name`, `country`, and `address`!

## Practical exercise
1. Insert the `"MongoDB Design Patterns"` document above (or update an existing book with a `publisher` object).
2. Query books where `"publisher.country"` is `"India"`.
3. Query books where `"publisher.address.city"` is `"Chennai"`.
4. Query books with `"details.pages"` greater than `300`.
5. Test an exact object match `{ details: { pages: 340 } }` and confirm why it returns empty.
6. Project only `title` and `"publisher.name"`.

## Knowledge check
1. Why are quotes mandatory around `"publisher.name"` in `mongosh`?
2. What two conditions must be true for `{ details: { ... } }` exact matching to succeed?
3. How do you query a field three levels deep?
4. How do you find documents that do not have a `publisher` field?
5. What happens if you run `$set: { publisher: { year: 2026 } }` instead of `$set: { "publisher.year": 2026 }`?

## Quick revision
- Use **dot notation** in quotes (`"parent.child"`) to query, sort, project, and update nested fields.
- Avoid exact embedded document matching unless you explicitly want all fields in exact order.
- Use `$exists` when embedded objects are optional across documents.
