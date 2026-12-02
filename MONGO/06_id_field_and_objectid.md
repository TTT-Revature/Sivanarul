# 06. The `_id` Field and ObjectId

## 1. Learning objectives

By the end of this topic, you should be able to:

- Explain the purpose of `_id`.
- Understand ObjectId.
- Identify the parts of an ObjectId at a high level.
- Insert, retrieve and query documents using `_id`.

## 2. What is the `_id` field?

Every standard MongoDB document stored in a collection must have a unique `_id` field.

It acts as the document's primary identifier within that collection.

Example:

```javascript
{
  _id: 101,
  name: "Arun",
  department: "CSE"
}
```

Here, `_id` is `101`.

If you insert a document without `_id`, MongoDB's driver or server normally generates an ObjectId value for it.

## 3. What is ObjectId?

`ObjectId` is a BSON type commonly used as the default value for MongoDB's `_id` field.

Example:

```javascript
{
  _id: ObjectId("507f1f77bcf86cd799439011"),
  name: "Arun"
}
```

An ObjectId is 12 bytes long and is commonly displayed as 24 hexadecimal characters.

## 4. How is an ObjectId structured?

An ObjectId contains:

- 4 bytes representing a timestamp in seconds since the Unix epoch.
- 5 bytes of process-unique random data.
- 3 bytes of an incrementing counter.

```mermaid
flowchart LR
    A["4 bytes: timestamp"] --> B["5 bytes: random/process data"]
    B --> C["3 bytes: counter"]
```

The timestamp portion allows the creation time to be approximately derived. It does not make ObjectId a guaranteed precise chronological sequence across all machines or processes.

## 5. Automatic ObjectId generation

Insert a document without specifying `_id`:

```javascript
db.students.insertOne({
  name: "Arun",
  age: 27
})
```

MongoDB creates an `_id` value if one was not provided by the client.

Read the document:

```javascript
db.students.findOne({ name: "Arun" })
```

The result will contain an `_id` field, commonly an ObjectId.

## 6. Use a custom `_id`

You can supply your own unique `_id` value.

```javascript
db.students.insertOne({
  _id: 101,
  name: "Priya",
  age: 25
})
```

You can use values such as strings or integers as `_id`, not only ObjectId.

The value must be unique within that collection. Attempting to insert another document with the same `_id` results in a duplicate-key error.

## 7. Find a document using ObjectId

First, inspect a document:

```javascript
db.students.findOne({ name: "Arun" })
```

Suppose its `_id` is:

```text
ObjectId("507f1f77bcf86cd799439011")
```

Find it using the ObjectId value:

```javascript
db.students.findOne({
  _id: ObjectId("507f1f77bcf86cd799439011")
})
```

Important: ObjectId is a specific BSON type. A string containing the same 24 characters is not the same value as an ObjectId.

For example, this is a string:

```javascript
"507f1f77bcf86cd799439011"
```

This is an ObjectId:

```javascript
ObjectId("507f1f77bcf86cd799439011")
```

## 8. Generate an ObjectId manually

Inside `mongosh`:

```javascript
ObjectId()
```

To get its timestamp portion as a date:

```javascript
ObjectId("507f1f77bcf86cd799439011").getTimestamp()
```

Use an actual ObjectId value from your own document when testing.

## 9. Important rules

- `_id` is required for each standard MongoDB document.
- `_id` values must be unique within a collection.
- MongoDB normally generates an ObjectId if the client does not provide `_id`.
- You may provide a custom `_id` value.
- `_id` is immutable after the document is inserted; it cannot be changed using a normal update.
- ObjectId is not a secret, password or authentication token.
- ObjectId's timestamp is not a substitute for a dedicated business timestamp such as `created_at`.

## 10. Practical exercise

1. Insert a student without `_id`.
2. Read the student and identify its generated `_id`.
3. Find the student using that ObjectId.
4. Insert another student with a custom integer `_id`.
5. Try inserting a second document with the same custom `_id` and observe the duplicate-key error.
6. Explain why an ObjectId and a string containing the same characters are different BSON values.

## 11. Knowledge check

1. Why does every MongoDB document need `_id`?
2. What is the default type commonly used for `_id`?
3. How many bytes are in an ObjectId?
4. What are the three main parts of an ObjectId?
5. Can two documents in the same collection have the same `_id`?
6. Can `_id` be changed after insertion?
7. Is an ObjectId the same as a string containing its hexadecimal characters?

## 12. Quick revision

- `_id` uniquely identifies a document within its collection.
- ObjectId is the common automatically generated `_id` type.
- ObjectId = 12 bytes = 24 hexadecimal characters when displayed.
- Its components include timestamp, random/process data and counter.
- Custom `_id` values are allowed if unique.
- `_id` cannot be changed after insertion.
