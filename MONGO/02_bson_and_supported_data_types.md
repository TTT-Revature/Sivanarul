# 02. BSON and Supported Data Types

## 1. Learning objectives

By the end of this topic, you should be able to:

- Explain what BSON means.
- Understand the difference between JSON and BSON.
- Recognise common MongoDB data types.
- Read basic BSON-style document examples.

## 2. What is BSON?

**BSON** stands for **Binary JSON**. It is a binary-encoded format that MongoDB uses to store documents.

Developers often write MongoDB documents using JSON-like syntax, but MongoDB stores documents internally using BSON.

BSON supports familiar values such as strings, numbers, arrays and objects. It also supports additional types such as dates, ObjectId, binary data and 64-bit integers.

## 3. JSON vs BSON

| JSON | BSON |
|---|---|
| Text-based data format | Binary-encoded data format |
| Commonly used for exchanging data | Used by MongoDB to represent stored documents |
| Has a small set of basic types | Supports additional types such as ObjectId and Date |
| Human-readable | Not intended to be read as plain text |

Think of JSON as a human-readable way to write down information. BSON is a structured binary representation that MongoDB can store and process.

## 4. Common BSON data types

### String

Used to store text.

```javascript
{
  name: "Arun",
  city: "Chennai"
}
```

### Double

Used for floating-point numbers.

```javascript
{
  temperature: 36.5
}
```

### Int32 and Int64

Used for integer values with different storage ranges.

```javascript
{
  age: NumberInt(27),
  population: NumberLong("9000000000")
}
```

### Boolean

Stores `true` or `false`.

```javascript
{
  is_active: true,
  is_verified: false
}
```

### Object

Stores a nested document.

```javascript
{
  name: "Arun",
  address: {
    city: "Chennai",
    pincode: 600001
  }
}
```

### Array

Stores an ordered list of values.

```javascript
{
  skills: ["Python", "MongoDB", "FastAPI"]
}
```

### ObjectId

A commonly used unique identifier type for MongoDB documents.

```javascript
{
  _id: ObjectId("507f1f77bcf86cd799439011")
}
```

### Date

Stores a date and time as milliseconds since the Unix epoch in BSON's date representation.

```javascript
{
  created_at: ISODate("2026-12-01T09:00:00Z")
}
```

The displayed time may be converted to local time by a client. Be aware of UTC and time-zone differences.

### Null

Represents an absent or unknown value explicitly.

```javascript
{
  middle_name: null
}
```

### Binary

Stores binary data such as bytes. In applications, files are often stored using object storage or GridFS rather than putting large file contents directly into an ordinary document.

### Regular expression

Can represent a regular expression pattern.

```javascript
{
  pattern: /^arun/i
}
```

Other BSON types include Decimal128, Timestamp, MinKey, MaxKey, JavaScript, JavaScript-with-scope and Symbol (deprecated for most new application designs).

## 5. A mixed document example

```javascript
{
  _id: ObjectId("507f1f77bcf86cd799439011"),
  name: "Arun",
  age: NumberInt(27),
  salary: NumberDecimal("45000.50"),
  is_active: true,
  skills: ["Python", "MongoDB"],
  address: {
    city: "Chennai",
    pincode: 600001
  },
  joined_at: ISODate("2026-12-01T09:00:00Z"),
  middle_name: null
}
```

This document demonstrates strings, integers, Decimal128, Boolean, arrays, nested documents, dates, ObjectId and null.

## 6. Visual understanding

```mermaid
flowchart TD
    A[MongoDB document] --> B[String]
    A --> C[Number]
    A --> D[Boolean]
    A --> E[Array]
    A --> F[Nested document]
    A --> G[Date]
    A --> H[ObjectId]
    A --> I[Null]
```

## 7. Why does BSON matter?

- It provides a typed representation of document values.
- It supports data types beyond standard JSON.
- It is the storage representation used by MongoDB.
- It helps drivers preserve types such as dates and ObjectIds.

BSON documents have a maximum document size of **16 MiB**. For large files, consider GridFS or external object storage, depending on the application.

## 8. Practical exercise

Create a document for an employee with:

- Name as a string.
- Age as an integer.
- Salary as Decimal128.
- Active status as a Boolean.
- Skills as an array.
- Address as a nested document.
- Joining date as a Date.

Try identifying the BSON type of every field.

## 9. Knowledge check

1. What does BSON stand for?
2. Does MongoDB store documents as ordinary JSON text?
3. Which BSON type can represent a date?
4. What is the difference between an array and a nested document?
5. Which type is commonly used for MongoDB document identifiers?
6. What is the maximum BSON document size?

## 10. Quick revision

- BSON = Binary JSON.
- MongoDB stores documents in BSON format.
- Common types include String, Int32, Int64, Double, Decimal128, Boolean, Object, Array, ObjectId, Date, Binary and Null.
- JSON is text-based; BSON is binary-encoded.
- A BSON document has a 16 MiB size limit.
