# 26. Resource Modeling, URI Design, and HTTP Method Semantics

## Learning objectives
- Model domain entities as clean **REST resources**.
- Follow industry best practices for **URI design** (plural nouns, hierarchy, lowercase kebab-case).
- Map CRUD operations and sub-resources consistently to **HTTP methods**.

---

## 1. Thinking in Resources (Nouns, Not Verbs!)
When designing a REST API for **BookNest**, start by identifying the domain **nouns (resources)**:
- `books` (collection) and `book` (single item: `/books/T01`)
- `customers` (`/customers/101`)
- `orders` (`/orders/4001`)
- `reviews` (nested under a book: `/books/T01/reviews`)

**Golden rule:** **URIs identify *what* (nouns); HTTP methods specify *what to do* (verbs)!**

---

## 2. URI Naming Conventions

| Practice | ✅ Good URI | ❌ Avoid |
|---|---|---|
| **Use plural nouns consistently** | `/books`, `/books/T01` | `/book`, `/getBooks` |
| **Use HTTP methods instead of verbs** | `DELETE /books/T01` | `POST /deleteBook/T01` |
| **Lowercase + hyphens (`kebab-case`)** | `/order-items`, `/low-stock-books` | `/OrderItems`, `/low_stock_Books` |
| **No trailing slashes or file extensions** | `/books/T01` | `/books/T01.json`, `/books/T01/` |
| **Use query params for filtering/sorting** | `/books?category=Database` | `/booksByCategory/Database` |

---

## 3. Mapping Resources & Relationships to URIs

### Flat Collection + Item Routes (Standard CRUD)
| Action | HTTP Method + URI | Request Body? | Typical Response |
|---|---|---|---|
| List all books | `GET /books` | No | `200 OK` (JSON array / paginated object) |
| Get one book | `GET /books/T01` | No | `200 OK` (JSON object) or `404` |
| Create a book | `POST /books` | Yes (new book JSON) | `201 Created` + `Location: /books/T09` |
| Replace entire book | `PUT /books/T01` | Yes (full book JSON) | `200 OK` or `204 No Content` |
| Update partial fields (`price`) | `PATCH /books/T01` | Yes (`{"price": 499}`) | `200 OK` |
| Delete a book | `DELETE /books/T01` | No | `204 No Content` (or `200 OK`) |

### Nested Sub-Resources (Expressing Ownership)
When child resources belong naturally to a parent:
- List reviews for book `T01`: `GET /books/T01/reviews`
- Add a review to book `T01`: `POST /books/T01/reviews`
- List orders for customer `101`: `GET /customers/101/orders`

**Keep nesting shallow!** Stop at 2 levels (`/customers/101/orders` or `/books/T01/reviews`).
Avoid deep chains like `/customers/101/orders/4001/items/2/discounts` — instead expose `/orders/4001/items` once `orderId` is globally unique!

---

## 4. Handling Non-CRUD Actions Cleanly
Sometimes a domain operation doesn't feel like plain `CREATE`/`UPDATE` — for example, *"Cancel an order"* or *"Publish a draft"*. Two clean REST approaches:

1. **State transition via `PATCH` (Preferred when changing a status field):**
   ```http
   PATCH /orders/4001
   {"status": "CANCELLED"}
   ```
2. **Sub-resource controller / action noun (for complex state machines with side effects like refunds + emails):**
   ```http
   POST /orders/4001/cancellations
   ```
   *(Or `POST /orders/4001/cancel` when clearly documented as an explicit action sub-endpoint.)*

---

## 5. Trailing-Path Ambiguity Check (`PUT` vs `POST` Creation)
- **`POST /books`:** Client does NOT choose the URI; server generates an ID (`D09`) and returns `201 Created` with `Location: /books/D09`.
- **`PUT /books/D09`:** Client specifies the exact target URI `/books/D09` and sends the full document (creates or replaces `D09` idempotently).

## Common mistakes
- Mixing singular and plural paths (`/book/1` alongside `/books`).
- Deeply nesting URIs 4–5 levels deep (`/authors/A01/books/T01/reviews/12/likes`).
- Putting action verbs in every endpoint (`/api/createOrder`, `/api/updateCustomerEmail`).
- Using `PUT` to update just one field instead of `PATCH`.

## Practical exercise
Design a clean REST URI + HTTP method table for a **Library Management API** supporting:
1. Listing all members and registering a new member
2. Updating a member's phone number only
3. Borrowing a book (creating a loan for member `M12`)
4. Viewing all loans belonging to member `M12`
5. Marking a specific loan `L55` as returned

## Knowledge check
1. Should REST URIs use singular or plural nouns?
2. Why should URIs avoid verbs like `get`, `create`, or `delete`?
3. What is the recommended maximum nesting depth for REST sub-resources?
4. When creating a new resource where the server assigns the ID, which HTTP method and response header should be used?
5. How can you cleanly model "cancelling an order" in REST?

## Quick revision
- Model **plural nouns** (`/books`, `/orders`, `/customers`), lowercase + hyphens, no verbs.
- Use HTTP methods strictly: `GET` (read), `POST` (create), `PUT` (full replace), `PATCH` (partial update), `DELETE` (remove).
- Keep nested sub-resources shallow (`<= 2` levels) and use query strings (`?category=Database`) for filtering.
