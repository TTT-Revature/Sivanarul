# 44. JSON Schema Validation Rules

## Learning objectives
- Enforce document structure, required fields, data types, and value ranges directly inside MongoDB using **`$jsonSchema`**.
- Attach validators at collection creation (`createCollection`) or onto existing collections (`collMod`).
- Avoid common `$jsonSchema` traps (`bsonType`, `_id`, `additionalProperties`).

## Why add schema validation in MongoDB?
MongoDB is flexible by default — it lets two documents in the same collection have completely different shapes. While helpful during early prototyping, **unvalidated production collections** easily accumulate messy data:
- Missing `price` or `title`.
- `price: "450"` stored as a string instead of a number (breaking `$gt` sorting!).
- Negative `stock: -5`.

**JSON Schema Validation** solves this at the database layer: MongoDB checks incoming writes against your rules before saving them.

---

## 1. Creating a Collection with `$jsonSchema`
Pass a `validator` object to `db.createCollection()`:

```javascript
db.createCollection("validated_books", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      title: "Book Document Validation",
      required: ["title", "category", "price", "stock"],
      properties: {
        title: {
          bsonType: "string",
          minLength: 1,
          description: "title must be a non-empty string"
        },
        category: {
          enum: ["Programming", "Database", "Fiction", "Reference"],
          description: "must be one of the allowed categories"
        },
        price: {
          bsonType: ["double", "int", "decimal"],
          minimum: 1,
          description: "price must be a positive number >= 1"
        },
        stock: {
          bsonType: "int",
          minimum: 0,
          description: "stock must be a non-negative integer"
        },
        tags: {
          bsonType: "array",
          uniqueItems: true,
          items: { bsonType: "string" }
        },
        publisher: {
          bsonType: "object",
          required: ["name"],
          properties: {
            name: { bsonType: "string" },
            year: { bsonType: "int", minimum: 1900, maximum: 2100 }
          }
        }
      }
    }
  }
})
```

---

## 2. Testing Valid vs Invalid Writes

### ✅ Valid insert succeeds
```javascript
db.validated_books.insertOne({
  title: "MongoDB Fundamentals",
  category: "Database",
  price: 499.0,
  stock: 10,
  tags: ["MongoDB", "NoSQL"],
  publisher: { name: "TechPress", year: 2026 }
})
```

### ❌ Invalid insert fails with code `121` (`Document failed validation`)
```javascript
// Fails: negative stock, invalid category, missing title
db.validated_books.insertOne({
  category: "Cooking",
  price: -50,
  stock: -2
})
```

*(In MongoDB 5.0+, validation errors include detailed `errInfo.details` explaining **exact** fields and rules that failed!)*

---

## 3. Adding or Updating Validation on an Existing Collection (`collMod`)
To attach or update `$jsonSchema` on an existing collection such as `books`:

```javascript
db.runCommand({
  collMod: "books",
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["title", "category", "price", "stock"],
      properties: {
        title: { bsonType: "string" },
        category: { enum: ["Programming", "Database", "Fiction", "Poetry", "Reference"] },
        price: { bsonType: ["double", "int", "decimal"], minimum: 0 },
        stock: { bsonType: "int", minimum: 0 }
      }
    }
  }
})
```

Inspect a collection's active validator anytime:

```javascript
db.getCollectionInfos({ name: "validated_books" })
```

---

## 4. Key `$jsonSchema` Keywords

| Keyword | Purpose | Example |
|---|---|---|
| `bsonType` | Enforces MongoDB BSON type | `"string"`, `"int"`, `"bool"`, `"array"`, `"date"`, `"objectId"`, `"number"` |
| `required` | Mandatory fields that cannot be omitted | `["title", "price"]` |
| `minimum` / `maximum` | Numeric bounds (`exclusiveMinimum` optional) | `minimum: 0` |
| `minLength` / `maxLength` | String character length bounds | `minLength: 3` |
| `pattern` | Regex pattern for strings (like email/ISBN) | `pattern: "^[A-Z0-9-]+$"` |
| `enum` | Allowed fixed set of values | `enum: ["PENDING", "COMPLETED"]` |
| `items` / `uniqueItems` | Validates every element of an array | `items: { bsonType: "string" }` |

---

## 5. Two Crucial `$jsonSchema` Traps

### Trap 1: `additionalProperties: false` without `_id`!
If you lock down extra fields using `additionalProperties: false`, **you MUST include `_id` in `properties`**, because MongoDB automatically injects `_id` on insert!

```javascript
// ✅ Must list _id inside properties when additionalProperties is false
{
  bsonType: "object",
  required: ["title"],
  additionalProperties: false,
  properties: {
    _id: {},
    title: { bsonType: "string" }
  }
}
```

### Trap 2: `"int"` vs `"double"` vs `"number"` in `mongosh`
In JavaScript (`mongosh`), `price: 450` or `price: 450.5` may be stored as `double` or `int` depending on driver/shell behavior!
- Use `bsonType: "int"` (or `Int32(10)`) for counters like `stock`.
- Use `bsonType: ["double", "int", "decimal"]` (or `bsonType: "number"`) for prices so both `450` and `450.50` pass cleanly.

## Common mistakes
- Writing `"type": "integer"` (standard JSON Schema) instead of MongoDB's **`bsonType: "int"`** (`"integer"` is rejected or doesn't distinguish BSON numeric types properly).
- Setting `additionalProperties: false` without declaring `_id` inside `properties` (blocks EVERY insert!).
- Forgetting `db.getCollectionInfos({ name: "..." })` to inspect active schema rules before debugging `Document failed validation`.

## Practical exercise
1. Create a `validated_students` collection requiring `name` (`string`, `minLength: 2`), `email` (`pattern` containing `@`), and `age` (`int`, `minimum: 16`, `maximum: 100`).
2. Test inserting one valid student and two invalid students (one missing `email`, one with `age: 10`).
3. Use `collMod` to add an optional `department` enum (`["CSE", "ECE", "IT"]`) and verify with `db.getCollectionInfos({ name: "validated_students" })`.

## Knowledge check
1. Which operator starts a MongoDB JSON schema validator?
2. Which keyword should you use in MongoDB instead of JSON Schema's `"integer"`?
3. Why does setting `additionalProperties: false` fail inserts if `_id` is omitted from `properties`?
4. What command modifies validation rules on an already existing collection?
5. How do you check what validator is currently configured on a collection?

## Quick revision
- Use `$jsonSchema` inside `createCollection` or `collMod` to enforce schema rules at write time.
- Use `bsonType`, `required`, `properties`, `enum`, `minimum`, `pattern`, and `items`.
- Always include `_id` in `properties` whenever `additionalProperties: false` is set.
