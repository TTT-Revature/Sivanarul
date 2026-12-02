# 03. Databases, Collections and Documents

## 1. Learning objectives

By the end of this topic, you should be able to:

- Explain the hierarchy of a MongoDB database.
- Understand databases, collections and documents.
- Create and inspect a database and collection using mongosh.
- Insert and read documents.

## 2. MongoDB hierarchy

MongoDB organises data using this hierarchy:

1. MongoDB deployment/server
2. Database
3. Collection
4. Document
5. Fields and values

Real-world analogy:

- Database → a college's record system.
- Collection → the student records section.
- Document → one student's record.
- Fields → name, department and email.

```mermaid
flowchart TD
    A[MongoDB deployment] --> B[College database]
    B --> C[students collection]
    B --> D[teachers collection]
    C --> E[Student document 1]
    C --> F[Student document 2]
    E --> G["_id: 101"]
    E --> H["name: Arun"]
    E --> I["department: CSE"]
```

## 3. What is a database?

A database is a container for collections. A MongoDB deployment can contain multiple databases.

Examples:

- `college`
- `bookstore`
- `company`
- `ecommerce`

Each database can contain collections for different types of information.

## 4. What is a collection?

A collection is a group of MongoDB documents.

It is broadly similar to a table in a relational database, but documents in a collection do not have to contain exactly the same fields.

Example collection: `students`

```javascript
{ _id: 1, name: "Arun", department: "CSE" }
{ _id: 2, name: "Priya", department: "ECE" }
{ _id: 3, name: "Kavin", department: "IT", year: 3 }
```

The third document has an additional `year` field. MongoDB allows this flexible structure, although consistent application design and validation remain important.

## 5. What is a document?

A document is an individual record stored in a collection. It contains field-value pairs.

```javascript
{
  _id: 101,
  name: "Arun",
  age: 27,
  department: "CSE"
}
```

- `_id` → identifier.
- `name` → field.
- `"Arun"` → value.
- The complete object → document.

## 6. Create and use a database with mongosh

Open the MongoDB Shell (`mongosh`) and run:

```javascript
show dbs
```

This lists databases that contain data visible to the current user.

Select or switch to a database:

```javascript
use college
```

`use college` switches the current database context. It does not necessarily create a database immediately. MongoDB generally creates it when data is first stored or a collection is explicitly created.

Check the current database:

```javascript
db
```

## 7. Create a collection

```javascript
db.createCollection("students")
```

List collections:

```javascript
show collections
```

MongoDB can also create a collection automatically when you first insert a document into a collection that does not yet exist.

## 8. Insert documents

Insert one document:

```javascript
db.students.insertOne({
  name: "Arun",
  age: 27,
  department: "CSE"
})
```

Insert multiple documents:

```javascript
db.students.insertMany([
  { name: "Priya", age: 25, department: "ECE" },
  { name: "Kavin", age: 23, department: "IT" }
])
```

If `_id` is not supplied, MongoDB normally generates an ObjectId for it.

## 9. Read documents

Read all documents:

```javascript
db.students.find()
```

Read one matching document:

```javascript
db.students.findOne({ name: "Arun" })
```

Filter by a field:

```javascript
db.students.find({ department: "CSE" })
```

## 10. Update and delete basics

Update a document:

```javascript
db.students.updateOne(
  { name: "Arun" },
  { $set: { age: 28 } }
)
```

Delete a matching document:

```javascript
db.students.deleteOne({ name: "Kavin" })
```

Be careful with delete operations. Always verify the filter before executing them.

## 11. End-to-end workflow

```mermaid
flowchart TD
    A[Open mongosh] --> B[use college]
    B --> C[Create students collection]
    C --> D[Insert documents]
    D --> E[Find documents]
    E --> F[Update a document]
    F --> G[Delete a document]
```

## 12. Important commands

| Command | Purpose |
|---|---|
| `show dbs` | List databases |
| `use college` | Switch to a database |
| `db` | Show current database |
| `show collections` | List collections in current database |
| `db.createCollection("students")` | Create a collection |
| `db.students.insertOne({...})` | Insert one document |
| `db.students.insertMany([...])` | Insert multiple documents |
| `db.students.find()` | Read matching documents |

## 13. Practical exercise

Create a `bookstore` database and a `books` collection.

Insert at least three books. Each book should contain:

- `title`
- `author`
- `price`
- `available`

Then:

1. Display all books.
2. Find books by one author.
3. Update the price of one book.
4. Delete one book after checking the filter.

## 14. Knowledge check

1. What is a database in MongoDB?
2. What is a collection?
3. What is a document?
4. Does `use bookstore` always create a database immediately?
5. What happens if you insert a document without `_id`?
6. Which method reads all matching documents?

## 15. Quick revision

- Database contains collections.
- Collection contains documents.
- Document contains fields and values.
- `use` switches the current database.
- A collection can be created explicitly or created during insertion.
- `find()` reads documents; `insertOne()` inserts one document.
