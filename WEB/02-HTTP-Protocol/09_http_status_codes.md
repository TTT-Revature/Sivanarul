# 09. HTTP Status Codes — Success, Redirects, Client Errors, and Server Errors

## Learning objectives
- Decode the 5 standard HTTP status code classes (`1xx`–`5xx`).
- Choose accurate status codes for CRUD APIs, redirects, validation errors, and auth failures.
- Troubleshoot common `4xx` vs `5xx` mistakes quickly.

---

## 1. The Five Status Code Classes

| Range | Class | Meaning |
|---|---|---|
| **`1xx`** | Informational | Request received, continuing protocol negotiation (`100 Continue`, `101 Switching Protocols`) |
| **`2xx`** | **Success** | Request understood, accepted, and fulfilled |
| **`3xx`** | **Redirection** | Client must take another step (new URL or use local cache) |
| **`4xx`** | **Client Error** | Caller sent bad syntax, invalid data, missing auth, or wrong URL |
| **`5xx`** | **Server Error** | Request was valid, but the server crashed, timed out, or failed internally |

---

## 2. `2xx` — Success Codes

| Code | Name | When to Use |
|---|---|---|
| **`200`** | **OK** | Standard success (`GET` list/item, `PUT`/`PATCH` returning updated resource) |
| **`201`** | **Created** | Resource successfully created via `POST` (typically includes `Location` header) |
| **`202`** | **Accepted** | Request accepted for **asynchronous background processing** (e.g., email export job) |
| **`204`** | **No Content** | Succeeded with **empty response body** (very common for `DELETE` or silent `PUT`) |

---

## 3. `3xx` — Redirect & Cache Validation Codes

| Code | Name | Meaning |
|---|---|---|
| **`301`** | **Moved Permanently** | Permanent URL move (`http://` → `https://`); browsers/search engines cache the new URL |
| **`302`** | **Found** | Temporary redirect (browsers often change `POST` to `GET` on redirect) |
| **`304`** | **Not Modified** | Cached copy is still fresh (sent in reply to `If-None-Match` / `ETag`); no body downloaded |
| **`307` / `308`** | **Temp / Permanent Redirect (Strict)** | Same as `302`/`301`, except strictly preserves original HTTP method (`POST` stays `POST`) |

---

## 4. `4xx` — Client Error Codes (Caller's Fault)

| Code | Name | Real Meaning |
|---|---|---|
| **`400`** | **Bad Request** | Malformed JSON syntax, missing required query parameter, invalid types |
| **`401`** | **Unauthorized** *(really "Unauthenticated")* | Missing, expired, or invalid login token/credentials |
| **`403`** | **Forbidden** | **Authenticated**, you ARE logged in, **but lack permission** (e.g., customer hitting `/admin`!) |
| **`404`** | **Not Found** | Resource/ID or route does not exist (`GET /books/UNKNOWN`) |
| **`405`** | **Method Not Allowed** | Route exists, wrong HTTP method (`DELETE /books` when only `GET`/`POST` allowed) |
| **`409`** | **Conflict** | Request conflicts with current state (duplicate email/ISBN, insufficient stock) |
| **`415`** | **Unsupported Media Type** | Client sent `text/plain` or XML when endpoint only accepts `application/json` |
| **`422`** | **Unprocessable Content** | Valid JSON syntax, but **semantic validation failed** (e.g., `price: -50`) |
| **`429`** | **Too Many Requests** | Client exceeded rate limit (often pairs with `Retry-After` header) |

---

## 5. `5xx` — Server Error Codes (Backend's Fault)

| Code | Name | Real Meaning |
|---|---|---|
| **`500`** | **Internal Server Error** | Unhandled backend exception, crash, or code bug |
| **`502`** | **Bad Gateway** | Reverse proxy/load balancer (Nginx/Cloudflare) got an invalid response from upstream backend |
| **`503`** | **Service Unavailable** | Server overloaded, restarting, or in maintenance |
| **`504`** | **Gateway Timeout** | Reverse proxy waited too long for upstream backend/database to reply |

---

## `401` vs. `403`: The Most Common Confusion
```text
No valid token / wrong password  ---> 401 Unauthorized ("Who are you? Please log in!")
Valid token, wrong role/admin    ---> 403 Forbidden    ("I know who you are, and NO.")
```

## `400` / `422` vs. `500`
Never let bad user input (`stock: -1` or duplicate `code`) cause an unhandled Python/Node exception returning **`500 Internal Server Error`**! Catch validation errors and return `400`/`422` or `409`.

## Common mistakes
- Returning `200 OK` with `{"error": "Book not found"}` in the body instead of `404 Not Found` (breaks HTTP clients, monitoring, and caching).
- Returning `401` when a regular user lacks admin permissions (should be `403`).
- Confusing `502` / `504` gateway errors (proxy couldn't reach backend app) with `500` (backend app threw an exception).

## Practical exercise
Match each scenario to the best HTTP status code:
1. Book `"T01"` deleted successfully with no body returned.
2. Customer tries to open `/staff/sales-summary` using a valid customer token.
3. Client sends broken JSON `{"title": "Test"` (missing closing brace).
4. Client tries to create a book with duplicate code `"T01"`.
5. Client forgets the `Authorization` header on a protected endpoint.
6. Nginx waits 60s for a hung Python worker and cuts the connection.

## Knowledge check
1. Which class indicates client mistakes vs server failures?
2. When is `201 Created` better than `200 OK`?
3. What is the difference between `301` and `308`?
4. When does a server return `304 Not Modified`?
5. Why should an API never return `200 OK` when a validation failure occurred?

## Quick revision
- `2xx` = Success (`200`, `201`, `202`, `204`).
- `3xx` = Redirect / Cache (`301`, `302`, `304`, `307`, `308`).
- `4xx` = Client Error (`400`, `401`, `403`, `404`, `409`, `422`, `429`).
- `5xx` = Server Error (`500`, `502`, `503`, `504`).
