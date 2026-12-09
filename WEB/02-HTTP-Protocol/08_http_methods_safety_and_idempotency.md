# 08. HTTP Methods, Safety, and Idempotency

## Learning objectives
- Understand the 7 standard HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS`).
- Define **Safe** and **Idempotent** HTTP methods clearly.
- Choose the right method when designing or calling web APIs.

---

## 1. The Seven Essential HTTP Methods

| Method | Purpose | Request Body? | Safe? | Idempotent? |
|---|---|---|---|---|
| **`GET`** | Retrieve a resource or list | No | **Yes** | **Yes** |
| **`HEAD`** | Same as `GET`, but returns **headers only** (no body) | No | **Yes** | **Yes** |
| **`OPTIONS`** | Ask server what methods/CORS rules are allowed on a URL | No | **Yes** | **Yes** |
| **`POST`** | Create a new resource or trigger a non-idempotent action | **Yes** | No | **No** |
| **`PUT`** | Replace an entire resource at a known URI (or create if absent) | **Yes** | No | **Yes** |
| **`PATCH`** | Partially update specific fields of an existing resource | **Yes** | No | Depends (usually design to be) |
| **`DELETE`** | Remove a resource | Usually No | No | **Yes** |

---

## 2. What Do "Safe" and "Idempotent" Mean?

### Safety (Does NOT modify server state)
A method is **Safe** if calling it is **read-only** — it does not create, modify, or delete data on the server.
- **Safe:** `GET`, `HEAD`, `OPTIONS`.
- Because `GET` is safe, search engines, browsers, and prefetchers can freely call `GET` links without worrying about placing an order or deleting a user!

### Idempotency (`f(f(x)) == f(x)`)
A method is **Idempotent** if sending the exact same request **1 time or 10 times produces the same final server state**.

- **`PUT /books/T01` with `{"price": 550, "stock": 10}` → Idempotent!**
  Call it once or five times due to a network timeout retry: book `T01` still ends up with `price: 550, stock: 10`.
- **`DELETE /books/T01` → Idempotent!**
  1st call removes `T01` (returns `200`/`204`). 2nd call finds nothing to remove (returns `404`), and the **server state is identical**: `T01` does not exist! *(Notice: Idempotency refers to server state, NOT getting the exact same status code every time.)*
- **`POST /orders` → NOT Idempotent!**
  Sending `POST /orders` twice creates **two separate orders** (e.g., Order #4001 and Order #4002), charging the customer twice unless an explicit idempotency key is used!

---

## 3. PUT vs. PATCH vs. POST

Suppose `books/T01` currently is:
```json
{
  "code": "T01",
  "title": "Python Programming",
  "category": "Programming",
  "price": 450,
  "stock": 12
}
```

### `POST /books` (Create new resource)
Client does not know the generated ID yet; server creates a new entry and returns `Location: /books/T09`:
```http
POST /books
{"title": "Django Basics", "category": "Programming", "price": 500, "stock": 5}
```

### `PUT /books/T01` (Full replacement!)
Replaces the **entire** representation of `T01`. Omitting `category` or `stock` in a true `PUT` can reset or clear them:
```http
PUT /books/T01
{"code": "T01", "title": "Python Programming (2nd Ed)", "category": "Programming", "price": 550, "stock": 12}
```

### `PATCH /books/T01` (Partial update)
Modifies **only** the supplied fields, leaving `title`, `category`, and `stock` untouched:
```http
PATCH /books/T01
{"price": 499}
```

---

## 4. `HEAD` and `OPTIONS` in Action
- **`HEAD /files/catalog.pdf`:** Checks `Content-Length` (file size) and `Last-Modified` or verifies a link is alive (`200 OK`) without downloading a 50 MB file!
- **`OPTIONS /api/books`:** Returns `Allow: GET, POST, OPTIONS` and is sent automatically by browsers during **CORS preflight** checks before cross-origin writes!

## Common mistakes
- Using `GET /deleteBook?id=5` or `GET /placeOrder` (triggers accidental mutations when browsers prefetch links or users refresh!).
- Using `PUT` with a single partial field `{"price": 500}` when you actually meant `PATCH` — strict `PUT` semantics expect the full resource payload.
- Confusing idempotency ("same server state after repeating") with safety ("never changes server state"). `DELETE` is idempotent, NOT safe!

## Practical exercise
1. Pick the best HTTP method for each action:
   - Fetch all `"Database"` books
   - Check if a large PDF report exists before downloading
   - Reduce `T01` stock from 12 to 10 (change only `stock`)
   - Replace every field of user profile `101`
   - Submit a brand-new checkout order
   - Remove cart item `B01`
2. Explain why retrying a timed-out `PUT` request is safer than blindly retrying a timed-out `POST` request.

## Knowledge check
1. Which three HTTP methods are considered **safe**?
2. Is `DELETE` safe? Is `DELETE` idempotent? Why?
3. What is the practical difference between `PUT` and `PATCH`?
4. Why does `HEAD` return no response body?
5. Why isn't `POST` idempotent by default?

## Quick revision
- **Safe** = read-only (`GET`, `HEAD`, `OPTIONS`).
- **Idempotent** = repeating the call leaves the same final state (`GET`, `HEAD`, `OPTIONS`, `PUT`, `DELETE`).
- `POST` creates/triggers actions; `PUT` replaces full resources; `PATCH` updates partial fields.
