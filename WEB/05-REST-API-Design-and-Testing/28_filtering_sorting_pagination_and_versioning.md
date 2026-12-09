# 28. Filtering, Sorting, Pagination, Versioning, and Backward Compatibility

## Learning objectives
- Design clean query parameters for **filtering**, **sorting**, and **pagination** (**offset** vs **cursor**).
- Apply API **versioning** strategies (`/v1/`, headers).
- Evolve REST APIs safely while maintaining **backward compatibility**.

---

## 1. Filtering and Sorting via Query Parameters
Keep the resource path clean (`/books`) and express filtering and sorting via query parameters:

```http
GET /books?category=Database&minPrice=300&maxPrice=700&sort=-price,title
```

### Common conventions
- **Exact filters:** `?category=Database&inStock=true`
- **Range filters:** `?minPrice=300&maxPrice=700` or `?price[gte]=300`
- **Search query:** `?q=python`
- **Sorting:** `?sort=-price,title` (`-` prefix = descending, no prefix = ascending) or `?sortBy=price&order=desc`.
- **Important security rule:** Whitelist allowed `sort` and filter fields on the backend! Never pass raw query keys straight into database queries unchecked.

---

## 2. Pagination (Offset vs. Cursor)
Never return all 500,000 rows from `GET /books` or `GET /orders`! Every list endpoint must paginate with sensible defaults (`page=1`, `limit=20`, max `limit=100`).

### Approach A: Offset / Page Pagination (`?page=2&limit=20` or `?offset=20&limit=20`)
Simple for UI page numbers (`Page 1, 2, 3...`):

```http
GET /books?page=2&limit=3
```

Clean response payload:
```json
{
  "data": [
    { "code": "D01", "title": "Database Systems", "price": 500 },
    { "code": "D02", "title": "MongoDB Design Patterns", "price": 620 },
    { "code": "F01", "title": "The Alchemist", "price": 299 }
  ],
  "pagination": {
    "page": 2,
    "limit": 3,
    "totalItems": 12,
    "totalPages": 4,
    "hasNext": true
  }
}
```
- **Limitation:** Slow for huge offsets (`skip(100000)` in MongoDB/SQL) and can skip/duplicate rows if new items are inserted while the user clicks Page 2!

### Approach B: Cursor / Keyset Pagination (`?cursor=...&limit=20`)
Best for infinite-scroll feeds, mobile apps, and massive datasets:
- Server encodes the last item's sort key/ID (`nextCursor: "eyJpZCI6ICJEMDIifQ=="`).
- Client asks for `?cursor=eyJpZCI6ICJEMDIifQ==&limit=20`.
- Database runs an indexed range query (`_id > lastId LIMIT 20`) — **`O(log n)` instant speed even on page 10,000**, with zero shifted-row duplicates!

---

## 3. API Versioning Strategies
APIs live for years, and external mobile/web clients cannot all upgrade overnight.

| Strategy | Example | Pros / Cons |
|---|---|---|
| **URL Path Versioning** *(Most common)* | `GET /v1/books`, `GET /v2/books` | Extremely visible, easy to test in browsers/curl/CDNs |
| **Header / Media-Type Versioning** | `Accept: application/vnd.booknest.v2+json` | Clean URLs, harder to inspect/test in browser bar |
| **Query Parameter** | `GET /books?version=2` | Easy to default, can complicate HTTP caching rules |

---

## 4. Backward Compatibility (Avoiding Breaking Changes)

What counts as a **safe (non-breaking)** change vs a **breaking** change?

| Safe / Backward-Compatible Changes ✅ | Breaking Changes ❌ (Require a new version!) |
|---|---|
| Adding a **new optional** field to JSON responses (`averageRating`) | **Renaming or removing** an existing response field (`name` → `title`) |
| Adding a **new optional** query parameter or endpoint | Changing a field's **data type** (`price: 450` → `price: "450.00"` or object) |
| Supporting a new optional request field | Making a previously optional input field **mandatory** |
| | Tightening validation rules suddenly on existing payloads |

### Sunset & Deprecation Headers
When retiring `/v1/` for `/v2/`, communicate clearly ahead of time using standard headers:
```http
Deprecation: true
Sunset: Wed, 01 Jul 2027 00:00:00 GMT
Link: <https://api.booknest.com/v2/books>; rel="successor-version"
```

## Common mistakes
- Allowing `?limit=1000000` or returning an unbounded array from `GET /orders`.
- Renaming JSON keys (`userName` → `username`) in `/v1/` without maintaining backward compatibility — instantly breaks live mobile clients!
- Returning a plain array `[...]` on `/books` and later realizing you can't add `totalPages` or `nextCursor` without breaking existing clients (wrap lists in `{ "data": [...], "pagination": {...} }` from day 1!).

## Practical exercise
1. Design a `GET /orders` query URL filtering for `status=COMPLETED`, sorted by newest `orderDate` first, Page 3 with 10 orders per page.
2. Explain when **cursor pagination** outperforms **offset (`page`/`limit`) pagination**.
3. List two API changes you can safely ship to `/v1/books` tomorrow and two changes that must wait for `/v2/books`.

## Knowledge check
1. Why should list endpoints return `{ "data": [...], "pagination": {...} }` instead of a bare JSON array `[...]`?
2. What two problems can happen with high `offset` pagination on fast-changing feeds?
3. Why is URL path versioning (`/v1/...`) the most widely adopted approach for public APIs?
4. Is adding a new optional property to a JSON response a breaking change?
5. Is changing `price` from a number (`450`) to a string (`"Rs.450"`) backward-compatible?

## Quick revision
- Use query parameters for **filtering**, **sorting** (`-field`), and **pagination** (always enforce a max `limit`).
- Prefer **cursor pagination** for large/real-time datasets; **offset** for simple page-numbered tables.
- Version breaking changes (`/v1` → `/v2`) and never rename, remove, or re-type fields inside an existing version.
