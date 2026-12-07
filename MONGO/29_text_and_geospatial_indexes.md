# 29. Text and Geospatial Indexes

## Learning objectives
- Configure **text indexes** with weights and languages for keyword search.
- Store location data as **GeoJSON** points and create **`2dsphere` geospatial indexes**.
- Run proximity (`$near`) and boundary (`$geoWithin`) location queries.

---

## Part A: Text Indexes
Normal B-Tree indexes match exact prefixes or whole string equality. **Text indexes** break text into individual stemmed words (ignoring common stop words like *"the"*, *"and"*, *"is"*) so users can search across sentences.

### Creating a text index
```javascript
db.books.createIndex({
  title: "text",
  category: "text",
  tags: "text"
})
```

### Wildcard text index (index all string fields)
```javascript
// Useful for flexible schemas when all text fields should be searchable
db.books.createIndex({ "$**": "text" })
```

### Field weights (prioritize `title` matches over `category`)
Default weight for every field is `1`. Higher weights boost relevance scores (`textScore`):

```javascript
db.books.createIndex(
  { title: "text", category: "text", tags: "text" },
  {
    weights: { title: 10, tags: 5, category: 2 },
    name: "idx_books_text_weighted",
    default_language: "english"
  }
)
```

### Querying with `$text` and sorting by score
```javascript
db.books.find(
  { $text: { $search: "python database" } },
  { _id: 0, title: 1, category: 1, score: { $meta: "textScore" } }
).sort({ score: { $meta: "textScore" } })
```

### Important text index rules
- A collection can have **at most one** text index.
- Can be combined with a leading equality field (compound text index), e.g., `{ category: 1, title: "text" }`.
- Larger than regular indexes and more expensive to update on frequent text writes (for massive full-text search needs, **MongoDB Atlas Search** is often used).

---

## Part B: Geospatial Indexes
Geospatial indexes let MongoDB answer location questions such as *"Find all bookstores within 5 km of me"* or *"Which delivery zone contains this address?"*

### Step 1: Store locations using GeoJSON
MongoDB's modern standard is **GeoJSON**, which models points, lines, and polygons on an Earth-like sphere:

```javascript
// ⚠️ CRITICAL ORDER: [longitude, latitude] — NOT [latitude, longitude]!
db.branches.insertMany([
  {
    name: "BookNest Anna Nagar",
    city: "Chennai",
    location: { type: "Point", coordinates: [80.2090, 13.0850] }
  },
  {
    name: "BookNest T. Nagar",
    city: "Chennai",
    location: { type: "Point", coordinates: [80.2337, 13.0418] }
  },
  {
    name: "BookNest Indiranagar",
    city: "Bengaluru",
    location: { type: "Point", coordinates: [77.6408, 12.9784] }
  }
])
```

### Step 2: Create a `2dsphere` index
```javascript
db.branches.createIndex({ location: "2dsphere" })
```

### Step 3: Geospatial Queries

#### 1. `$near` — Find nearest stores (sorted closest → farthest)
Distances in GeoJSON `$near` queries are measured in **meters**:

```javascript
// Find branches within 10 km (10,000 meters) of Chennai Central [80.2750, 13.0827]
db.branches.find({
  location: {
    $near: {
      $geometry: { type: "Point", coordinates: [80.2750, 13.0827] },
      $maxDistance: 10000,
      $minDistance: 0
    }
  }
})
```

#### 2. `$geoWithin` — Find stores inside a circle (`$centerSphere`) or polygon
Unlike `$near`, `$geoWithin` does **not** require sorting by distance (can work inside larger aggregations):

```javascript
// Find branches within a polygon area
db.branches.find({
  location: {
    $geoWithin: {
      $geometry: {
        type: "Polygon",
        coordinates: [[
          [80.18, 13.00],
          [80.30, 13.00],
          [80.30, 13.12],
          [80.18, 13.12],
          [80.18, 13.00]   // First and last point must match to close the polygon
        ]]
      }
    }
  }
})
```

*(Note: `$geoNear` is also available as the first stage in aggregation pipelines when you want the exact calculated distance included in output documents!)*

---

## `2dsphere` vs `2d` Index

| Index Type | Coordinate System | Typical Use Case |
|---|---|---|
| **`2dsphere`** | Earth-like sphere (GeoJSON) | Maps, delivery radius, store locators |
| **`2d`** | Flat 2D plane (`[x, y]`) | Legacy flat grids, 2D game maps |

## Common mistakes
- Putting `[latitude, longitude]` instead of **`[longitude, latitude]`** in GeoJSON `coordinates` (returns wrong distances or out-of-range latitude errors since latitude must be between `-90` and `90`).
- Creating a second text index without dropping the first one (`dropIndex(...)`).
- Forgetting to close a GeoJSON `Polygon` (the last coordinate pair must equal the first).

## Practical exercise
1. Create a weighted text index on `books` giving `title` weight `10` and `tags` weight `3`.
2. Run a `$text` query sorting results by `textScore`.
3. Insert 3 sample store locations into `db.branches` using GeoJSON `[longitude, latitude]`.
4. Create a `2dsphere` index on `location` and query stores within 15 km (`15000` meters) using `$near`.

## Knowledge check
1. How many text indexes can a single collection have?
2. What do `weights` control in a text index?
3. What coordinate order does GeoJSON require?
4. What unit of distance does `$maxDistance` use with GeoJSON and `2dsphere`?
5. When would you choose `$geoWithin` instead of `$near`?

## Quick revision
- **Text indexes** (`"text"`) tokenize/stem words, support field `weights`, and limit to 1 per collection.
- **Geospatial indexes** (`"2dsphere"`) use GeoJSON `[longitude, latitude]` and power `$near` (meters) and `$geoWithin`.
