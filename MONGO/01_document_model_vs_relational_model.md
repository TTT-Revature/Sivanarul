# 01. Document Model vs Relational Model

## 1. Learning objectives

By the end of this topic, you should be able to:

- Explain how relational databases and MongoDB's document model store data.
- Understand rows, columns, tables, documents and collections.
- Compare embedding and referencing at a basic level.
- Identify situations where each model is useful.

## 2. What is a database data model?

A **data model** describes how information is organised, stored and related inside a database.

Think about a college system. It may need to store students, courses, teachers and marks. A database model decides how these pieces of information are represented and connected.

Two common approaches are:

1. Relational model — organises data into tables.
2. Document model — organises data into documents, usually grouped into collections.

## 3. Relational model

A relational database stores data in tables. Each table contains rows and columns.

Example: a `students` table.

| student_id | name | department |
|---|---|---|
| 101 | Arun | CSE |
| 102 | Priya | ECE |
| 103 | Kavin | IT |

- Table: a collection of related records.
- Row: one record.
- Column: one attribute or property.
- Primary key: uniquely identifies a row.
- Foreign key: connects a row to a record in another table.

A student's course enrolments may be stored in a separate table and connected using `student_id`.

### Relational structure

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLMENT : has
    COURSE ||--o{ ENROLLMENT : includes
    STUDENT {
        int student_id PK
        string name
    }
    COURSE {
        int course_id PK
        string course_name
    }
    ENROLLMENT {
        int enrollment_id PK
        int student_id FK
        int course_id FK
    }
```

This structure avoids repeating the same student and course information in every enrolment row.

## 4. Document model

MongoDB uses a document-oriented data model. It stores information as BSON documents inside collections.

A document is made up of field-value pairs, similar to a JSON object.

Example:

```javascript
{
  _id: 101,
  name: "Arun",
  department: "CSE",
  courses: ["Python", "MongoDB"]
}
```

Here:

- `_id`, `name`, `department` and `courses` are fields.
- `101`, `"Arun"`, `"CSE"` and the array are values.
- The complete object is one document.

A document can contain nested documents and arrays. Related information can sometimes be stored together.

### Document structure

```mermaid
flowchart TD
    A[MongoDB database] --> B[students collection]
    B --> C[Document 1]
    B --> D[Document 2]
    C --> E["_id: 101"]
    C --> F["name: Arun"]
    C --> G["courses: array"]
    G --> H["Python"]
    G --> I["MongoDB"]
```

## 5. Same information in both models

Relational representation:

**students**

| student_id | name |
|---|---|
| 101 | Arun |

**courses**

| course_id | course_name |
|---|---|
| 1 | Python |
| 2 | MongoDB |

**enrollments**

| student_id | course_id |
|---|---|
| 101 | 1 |
| 101 | 2 |

Document representation:

```javascript
{
  _id: 101,
  name: "Arun",
  courses: [
    { course_id: 1, course_name: "Python" },
    { course_id: 2, course_name: "MongoDB" }
  ]
}
```

The document model can keep data that is commonly read together in one document. The relational model commonly separates entities into tables and connects them with keys.

## 6. Embedding and referencing

MongoDB supports two common ways to represent relationships.

### Embedding

Store related information inside the same document.

```javascript
{
  _id: 101,
  name: "Arun",
  address: {
    city: "Chennai",
    state: "Tamil Nadu"
  }
}
```

Analogy: a student's address is written directly in the student's record.

Useful when the related information is usually accessed together and has a suitable size and lifecycle.

### Referencing

Store the related information separately and keep its identifier.

```javascript
// students collection
{
  _id: 101,
  name: "Arun",
  department_id: 5
}

// departments collection
{
  _id: 5,
  name: "Computer Science"
}
```

Analogy: the student record stores the department's ID instead of copying all department details.

Useful when data is shared by many documents, changes independently, or would otherwise create large or frequently duplicated documents.

## 7. Comparison

| Feature | Relational model | MongoDB document model |
|---|---|---|
| Main structure | Tables | Collections |
| Record structure | Rows | Documents |
| Fields | Columns | Fields |
| Relationships | Primary/foreign keys and joins | Embedding and references |
| Schema | Usually predefined and enforced by database design | Flexible; validation can also be configured |
| Nested data | Usually represented using related tables | Can be stored as nested documents and arrays |
| Query language | SQL | MongoDB Query API |

Important: MongoDB is not simply a database with no schema. Documents in a collection can have different shapes, but applications should still design and validate their data carefully.

## 8. When should we use each?

Relational databases are often a good fit when:

- Data has clearly defined relationships.
- Complex joins and relational constraints are central.
- Strongly structured transactions are important.

MongoDB can be a good fit when:

- Application data naturally forms documents.
- Nested objects and arrays are useful.
- Different records may need different fields.
- The application frequently reads related information together.

Neither model is automatically better for every project. Choose based on the application's access patterns, consistency requirements and data relationships.

## 9. Practical exercise

Design a student profile.

1. List the student's name, email and phone number.
2. Add an address with city and state.
3. Add an array of enrolled courses.
4. Decide whether the courses should be embedded or referenced. Explain why.

## 10. Knowledge check

1. What is one row in a relational table?
2. What is the MongoDB equivalent of a table?
3. What is the MongoDB equivalent of a row?
4. What is embedding?
5. Why might a system reference a department instead of embedding its full details?

## 11. Quick revision

- Relational model → tables, rows and columns.
- Document model → collections and BSON documents.
- MongoDB documents support nested objects and arrays.
- Embedding stores related data together.
- Referencing connects documents using identifiers.
- Select a model according to the application's data and query patterns.
