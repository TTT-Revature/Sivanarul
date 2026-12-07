# 23. Many-to-Many Relationships

## Learning objectives
- Model **many-to-many (M:N)** relationships in MongoDB without forcing SQL rules blindly.
- Compare **one-way referencing**, **two-way referencing**, and **bridge/link collections**.
- Query connected documents across M:N relationships using `$in` and `$lookup`.

## What is a Many-to-Many (M:N) relationship?
In an M:N relationship, multiple records in Collection A can relate to multiple records in Collection B:
- A **student** enrolls in many **courses**; a **course** has many **students**.
- A **book** can have multiple **authors**; an **author** writes multiple **books**.
- An **order** contains many **products**; a **product** appears in many **orders**.

MongoDB gives you **three main patterns** depending on cardinality, read direction, and whether the link itself carries extra attributes.

---

## Pattern 1: One-Way Referencing (Single-Side Array)
Store an array of referenced `_id`s on **one** side — usually the side with fewer references or the side your queries start from.

### Example: Students storing `courseIds`
Suppose a student takes 4–6 courses, while a popular course may have 10,000 students. Put `courseIds` inside `students` (never put 10,000 `studentIds` inside `courses`):

```javascript
// courses collection
{ _id: "CS101", title: "Python Programming", credits: 4 }
{ _id: "DB201", title: "MongoDB Fundamentals", credits: 3 }

// students collection
{
  _id: 101,
  name: "Arun",
  courseIds: ["CS101", "DB201"]
}
```

### Querying both directions
- **Courses for student 101:**
```javascript
const student = db.students.findOne({ _id: 101 })
db.courses.find({ _id: { $in: student.courseIds } })
```
- **All students taking `"DB201"`** (index `{ courseIds: 1 }` as a multikey index):
```javascript
db.students.find({ courseIds: "DB201" })
```

Notice how a single `courseIds` array on `students` lets you query **both directions** cleanly without duplicating the link!

---

## Pattern 2: Two-Way Referencing (Bidirectional Arrays)
Both collections store arrays of each other's `_id`s.

```javascript
// books collection
{
  _id: "B101",
  title: "Distributed Systems",
  authorIds: ["A1", "A2"]
}

// authors collection
{
  _id: "A1",
  name: "Kavin",
  bookIds: ["B101"]
}
```

### When to use two-way referencing
- Both sides remain relatively small (bounded arrays).
- You want direct single-step lookup of IDs from either side.

### Important trade-off
Whenever a link is added or removed, **two documents must be updated** (`books` and `authors`). Without updating both (ideally inside a transaction), the arrays can drift out of sync.

---

## Pattern 3: Bridge (Junction) Collection
Create a dedicated collection representing the relationship itself — just like a relational junction table, with MongoDB flexibility.

### When a bridge collection is best
1. **The relationship has its own attributes** (for example: enrollment `grade`, `enrolledAt`, or order `quantity`, `unitPrice`).
2. **Both sides can grow very large** (unbounded on both sides, such as millions of users liking millions of posts).

### Example: `enrollments` bridge collection
```javascript
// students
{ _id: 101, name: "Arun" }

// courses
{ _id: "DB201", title: "MongoDB Fundamentals" }

// enrollments (bridge collection)
{
  _id: ObjectId("6750e1000000000000000001"),
  studentId: 101,
  courseId: "DB201",
  enrolledAt: ISODate("2026-12-01T00:00:00Z"),
  grade: "A",
  status: "COMPLETED"
}
```

To enforce that a student cannot enroll in the same course twice, add a **compound unique index**:

```javascript
db.enrollments.createIndex({ studentId: 1, courseId: 1 }, { unique: true })
```

### Querying with `$lookup`
Find all courses and grades for student `101`:

```javascript
db.enrollments.aggregate([
  { $match: { studentId: 101 } },
  {
    $lookup: {
      from: "courses",
      localField: "courseId",
      foreignField: "_id",
      as: "course"
    }
  },
  { $unwind: "$course" },
  {
    $project: {
      _id: 0,
      courseTitle: "$course.title",
      grade: 1,
      status: 1
    }
  }
])
```

---

## Comparison of M:N Patterns

| Pattern | Keeps link attributes cleanly? | Sync effort on write | Safe if both sides have millions of links? |
|---|---|---|---|
| **One-way array** | Limited (unless array of subdocs) | Low (1 doc) | Only if array side stays small |
| **Two-way arrays** | No (awkward duplication) | High (2+ docs) | No |
| **Bridge collection** | **Yes** (ideal for `grade`, `qty`, `role`) | Low (1 doc in bridge) | **Yes** |

## Common mistakes
- Using two-way referencing by default when one-way referencing already supports queries in both directions via a multikey index.
- Putting an unbounded array of `followerIds` inside a `users` document for a social media platform (use a `follows` bridge collection instead!).
- Forgetting a compound unique index on `{ leftId: 1, rightId: 1 }` in a bridge collection, allowing duplicate relationships.

## Practical exercise
1. Model `books` and `tags` using **one-way referencing or embedded tags** and find all books with `"MongoDB"`.
2. Model `students`, `courses`, and `enrollments` as a **bridge collection** in `mongosh` with `grade` and `enrolledAt`.
3. Create a unique compound index on `enrollments` for `{ studentId: 1, courseId: 1 }` and test inserting a duplicate enrollment.
4. Run an aggregation with `$lookup` to list all courses taken by one student along with their grade.

## Knowledge check
1. How can a one-way `courseIds` array on `students` still answer "which students are in course DB201?"
2. What is the main operational risk of two-way referencing?
3. When should you definitely choose a bridge collection over embedded ID arrays?
4. How do you prevent duplicate links inside a bridge collection?
5. Why is a `follows` bridge collection better than `followerIds` / `followingIds` arrays for large social networks?

## Quick revision
- **One-way array:** Put the array on the smaller/bounded side and index it.
- **Two-way arrays:** Bounded only; requires keeping both documents synchronized.
- **Bridge collection:** Best when links carry metadata (`grade`, `quantity`) or either side can grow massive.
