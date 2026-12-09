# 25. REST Architectural Constraints — Client-Server, Statelessness, Caching, and Uniform Interface

## Learning objectives
- Understand what **REST (Representational State Transfer)** actually means beyond *"JSON over HTTP"*.
- Explain the core architectural constraints defined by **Roy Fielding**: **Client-Server**, **Statelessness**, **Cacheability**, **Layered System**, and **Uniform Interface**.
- Recognize why APIs violating these constraints become fragile and difficult to scale.

---

## 1. What Is REST?
**REST (Representational State Transfer)** is an **architectural style** introduced by Roy Fielding in 2000 (the same computer scientist behind HTTP/1.1).

Key insight: REST is **not** a protocol or library — it is a set of design constraints that make web APIs scalable, decoupled, cacheable, and easy for any client (browser, mobile app, `curl`, backend service) to consume.

---

## 2. The Core REST Constraints

```mermaid
flowchart TD
    REST["REST Architectural Constraints"] --> CS["1. Client-Server Separation"]
    REST --> SL["2. Statelessness"]
    REST --> CA["3. Cacheability"]
    REST --> LS["4. Layered System"]
    REST --> UI["5. Uniform Interface"]
```

### 1. Client-Server Separation
- The **client** handles user interface and UX state; the **server** owns data storage, validation, and business rules.
- Because they talk only across a well-defined HTTP contract, you can redesign the React web frontend or release an iOS app without rewriting backend logic (and migrate MongoDB/PostgreSQL on the backend without breaking clients).

### 2. Statelessness
- Every request from client to server **must contain all information needed to understand and authorize it** (token, query filters, payload).
- The server does **NOT** hold in-memory per-user conversation state between HTTP requests (no *"remember the page number I looked at 10 seconds ago in server RAM"*).
- **Benefit:** Any server instance behind a load balancer can handle any request seamlessly (`horizontal scaling`) and recover cleanly after restarts.

### 3. Cacheability
- Responses must explicitly declare whether they are cacheable (`Cache-Control: max-age=60, public`, `ETag`) or non-cacheable (`Cache-Control: no-store`).
- **Benefit:** Browsers and CDNs can serve repeatable `GET` responses without hitting your backend database repeatedly.

### 4. Layered System
- A client cannot tell whether it is talking directly to the origin Python/FastAPI server or through intermediate layers (Cloudflare CDN, Nginx reverse proxy, load balancer, API gateway, rate limiter).
- Allows teams to add TLS termination, caching, and security gateways transparently without changing client code.

### 5. Uniform Interface (The Heart of REST)
All resources follow one consistent convention across the entire API:
1. **Resource identification in requests:** Nouns/URIs identify resources (`/books`, `/books/T01`, `/orders/4001`).
2. **Manipulation through representations:** Clients send/receive representations (JSON) to inspect or modify resources.
3. **Self-descriptive messages:** Status codes (`200`, `201`, `404`), `Content-Type`, and `Cache-Control` explain how to interpret each message.
4. **HATEOAS (Hypermedia links — optional in many practical APIs):** Responses may include links to next actions (`"next": "/books?page=2"`).

*(A 6th optional constraint, **Code-on-Demand**, allows servers to send executable JavaScript to the browser.)*

---

## 3. REST vs. "JSON over HTTP RPC"
Just returning JSON over HTTP does not automatically make an API RESTful:

| Non-RESTful RPC-over-HTTP | RESTful Design |
|---|---|
| `POST /getAllBooks` | `GET /books` |
| `POST /createNewBook` | `POST /books` |
| `POST /updateBookPrice?id=T01` | `PATCH /books/T01` |
| `GET /deleteBook/T01` | `DELETE /books/T01` |
| Returns `200 OK` for errors (`{"ok": false}`) | Returns proper status codes (`400`, `404`, `422`) |

## Common mistakes
- Storing user shopping cart state or pagination cursors exclusively in a single server's local Python dictionary (violates **statelessness** — fails as soon as you run 2 server instances behind a load balancer!).
- Putting verbs inside REST endpoint names (`/getBook`, `/deleteUser`) instead of letting HTTP methods express the action.
- Marking every endpoint `POST` and always returning `200 OK` even when validation fails or resources are missing.

## Practical exercise
1. Look at 4 routes in an imaginary app:
   - `GET /fetchCustomerOrders?custId=101`
   - `POST /customers/101/orders/delete/4001`
   - `GET /books/T01`
   - `PATCH /books/T01`
   Identify which two violate REST constraints and rewrite them cleanly.
2. Explain why **statelessness** makes load balancing and auto-scaling dramatically simpler.

## Knowledge check
1. What are the 5 core mandatory architectural constraints of REST?
2. Why does REST prohibit storing client session state inside one server's RAM without shared tokens/DB?
3. What does the **Layered System** constraint enable in production?
4. Why is caching explicitly built into REST (`Cache-Control`, `ETag`)?
5. What makes an interface "uniform" across resources like `/books` and `/orders`?

## Quick revision
- **REST constraints:** Client-Server, Statelessness, Cacheability, Layered System, Uniform Interface.
- Represent **resources as nouns** in URIs and use standard **HTTP methods + status codes** consistently.
- Keep servers **stateless** so any instance can serve any request.
