# 11. `Cache-Control`, `ETag`, Conditional Requests, Cookies, and Statelessness

## Learning objectives
- Control HTTP caching with **`Cache-Control`** directives.
- Save bandwidth using **`ETag`** validators and **conditional requests (`304 Not Modified`)**.
- Understand HTTP **statelessness** and how **cookies** preserve session state across requests.

---

## 1. HTTP Is Stateless
By design, **HTTP is stateless**: the server treats every incoming HTTP request as completely independent, remembering nothing from previous requests on its own.

- **Why statelessness is great:** Any backend server behind a load balancer can handle any request seamlessly, making horizontal scaling easy.
- **The challenge:** How do shopping carts or logged-in dashboards know *who* you are across page loads? By explicitly sending state on every request via **Cookies** or **Authorization tokens**!

---

## 2. Caching with `Cache-Control`
Fetching unchanged logos, stylesheets, and stable catalog responses from the origin database repeatedly wastes latency and bandwidth. `Cache-Control` tells browsers and CDNs **if**, **where**, and **how long** to cache responses:

| Directive | Meaning | Typical Usage |
|---|---|---|
| `max-age=3600` | Fresh in cache for 3,600 seconds (1 hour) | Static images, semi-static API responses |
| `public` | Allowed in shared caches (CDNs/proxies) AND browsers | Public assets, CSS/JS bundles |
| `private` | Browser-only cache; shared CDNs must NOT store it | User-specific dashboard data |
| `no-cache` | May store locally, **must revalidate with server (`ETag`)** before reusing! | Frequently updated pages/APIs |
| `no-store` | **Never write to any cache** (memory/disk) | Passwords, banking data, sensitive tokens |
| `immutable` | Asset at this hashed URL will never change while fresh | Versioned builds (`/app.8f3c1a.js`) |

*(Watch out: `no-cache` does NOT mean "don't cache"! It means "always check with the server before serving from cache." Use `no-store` when sensitive data must never be stored!)*

---

## 3. `ETag` and Conditional Requests (`304 Not Modified`)
Even after `max-age` expires (or when `no-cache` is used), re-downloading a 2 MB response that hasn't changed wastes bandwidth.

An **`ETag` (Entity Tag)** is a hash/version fingerprint representing the exact contents of a resource:

```mermaid
flowchart LR
    C1["1. Client: GET /books"] -->|"First fetch"| S1["Server returns 200 OK + ETag: 'v42-abc' + body"]
    C2["2. Later: GET /books + If-None-Match: 'v42-abc'"] -->|"If unchanged"| S2["Server returns 304 Not Modified (empty body!)"]
```

1. **First response:** Server sends `ETag: "v42-abc"` and the JSON body.
2. **Next request:** Client sends `If-None-Match: "v42-abc"`.
3. **If unchanged:** Server replies **`304 Not Modified`** with **zero body bytes** (client reuses cached data).
4. **If changed:** Server replies **`200 OK`** with the updated body and a new `ETag: "v43-xyz"`.

### Preventing Lost Updates (`If-Match`)
Conditional headers also prevent two users from overwriting each other's edits on `PUT`/`PATCH`:
- Client sends `If-Match: "v42-abc"`. If another user updated the book first (`"v43-xyz"`), the server rejects the stale overwrite with **`412 Precondition Failed`**!

---

## 4. Cookies and Stateful Sessions Over Stateless HTTP
A **cookie** is a small key-value piece of data stored by the browser and automatically attached to matching future requests:

```http
# 1. Server sets cookie upon login
HTTP/1.1 200 OK
Set-Cookie: session_id=sess_98f1a2; Path=/; HttpOnly; Secure; SameSite=Lax

# 2. Browser automatically sends it back on future requests to that site
GET /api/orders HTTP/1.1
Host: booknest.com
Cookie: session_id=sess_98f1a2
```

Notice how HTTP itself remains stateless — the **client presents `session_id`** on every request, and the server looks up the user in Redis/MongoDB/PostgreSQL!

*(We cover cookie security flags `Secure`, `HttpOnly`, and `SameSite` in detail in Module 17.)*

## Common mistakes
- Using `Cache-Control: no-cache` on banking/sensitive data expecting nothing to hit disk (you need `no-store`!).
- Caching personalized `GET /api/me` responses with `Cache-Control: public` on a CDN (causes User B to see User A's profile!).
- Exceeding cookie size (~4 KB limit per cookie) by stuffing massive data inside cookies instead of storing an opaque session ID or short token.

## Practical exercise
1. Explain the exact difference between `Cache-Control: no-cache` and `Cache-Control: no-store`.
2. Trace a two-request `ETag` / `If-None-Match` exchange and state what status code and body size the server returns on the second call when nothing changed.
3. Explain why `Cache-Control: private` is safer than `public` for authenticated API responses.

## Knowledge check
1. What does it mean that HTTP is "stateless"?
2. Which `Cache-Control` directive forbids storing sensitive responses anywhere?
3. What request header does a browser send to validate a cached `ETag`?
4. What HTTP status code indicates a conditional cache check succeeded without re-downloading the body?
5. Which response header tells a browser to save a cookie, and which request header sends it back?

## Quick revision
- HTTP is **stateless**; **cookies** (`Set-Cookie` / `Cookie`) and tokens pass state per request.
- **`Cache-Control`** governs freshness (`max-age`, `public`/`private`, `no-cache`, `no-store`).
- **`ETag` + `If-None-Match`** saves bandwidth via **`304 Not Modified`**; **`If-Match`** prevents stale overwrites (`412`).
