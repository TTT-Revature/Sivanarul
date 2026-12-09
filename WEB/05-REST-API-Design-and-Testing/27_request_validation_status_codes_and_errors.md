# 27. Request Validation, Response Status Codes, and Consistent Error Representations

## Learning objectives
- Validate incoming REST request **paths, query parameters, headers, and JSON bodies** on the backend.
- Return accurate **HTTP status codes** (`400`, `404`, `409`, `422`, `500`) for every failure case.
- Design a **consistent, machine-readable JSON error schema** (including **RFC 9457 Problem Details**).

---

## 1. Why Strict Request Validation Matters
A REST API receives untrusted input from browsers, mobile apps, curl scripts, and third-party partners. Validating early at the API boundary prevents:
- Corrupt database entries (negative prices, blank titles, wrong types).
- Unhandled `500` server crashes on missing keys (`KeyError`).
- Injection bugs and unexpected business-rule bypasses.

### What every request validator should check
1. **Content-Type & JSON syntax:** Reject malformed JSON (`400 Bad Request`) or non-JSON bodies (`415 Unsupported Media Type`).
2. **Required fields & types:** Ensure `title` is a non-empty string, `price` is a positive number, `stock` is a non-negative integer (`422 Unprocessable Content` or `400`).
3. **Domain constraints & enums:** Ensure `category` is one of `["Programming", "Database", "Fiction", "Poetry", "Reference"]`.
4. **Query & path constraints:** Ensure `?limit=20` is `1 <= limit <= 100` (never let a caller ask for `?limit=10000000` and crash your server!).

---

## 2. Mapping Errors to Accurate Status Codes

| Scenario | Status Code | Example |
|---|---|---|
| Broken JSON syntax (`{bad`) or invalid query type | **`400 Bad Request`** | `?limit=abc` |
| Missing/invalid auth token | **`401 Unauthorized`** | No `Authorization` header |
| Authenticated user lacks role/ownership | **`403 Forbidden`** | Customer trying `DELETE /books/T01` |
| Target resource ID does not exist | **`404 Not Found`** | `GET /books/UNKNOWN` |
| State conflict / duplicate key / out of stock | **`409 Conflict`** | `POST /books` with existing code `"T01"`, or ordering 5 when stock is 2 |
| Valid JSON, but field rules fail | **`422 Unprocessable Content`** | `{"price": -50, "stock": -1}` |
| Too many requests from caller | **`429 Too Many Requests`** | Rate limit exceeded |
| Unexpected database outage or unhandled bug | **`500 Internal Server Error`** | Never leak stack traces to clients! |

---

## 3. Consistent Error Response Format

**Never** return plain strings on one endpoint (`"Not found"`), `{"msg": "..."}` on a second, and raw Python tracebacks on a third! Frontend clients need **one predictable error structure** across every endpoint.

### Option A: Clean Custom API Error Envelope
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "One or more request fields failed validation.",
    "details": [
      { "field": "price", "issue": "Must be greater than 0." },
      { "field": "category", "issue": "Must be one of: Programming, Database, Fiction, Poetry, Reference." }
    ],
    "requestId": "req_9a8f12c4"
  }
}
```

### Option B: Standard **RFC 9457** (`application/problem+json`)
An official IETF standard for HTTP API error payloads (formerly RFC 7807):

```http
HTTP/1.1 422 Unprocessable Content
Content-Type: application/problem+json

{
  "type": "https://api.booknest.com/errors/validation-error",
  "title": "Unprocessable Content",
  "status": 422,
  "detail": "Book price must be greater than zero.",
  "instance": "/api/books",
  "errors": [
    { "field": "price", "message": "Must be greater than 0" }
  ]
}
```

### Why include `requestId` / `instance` and hide stack traces?
- **Never expose SQL errors, MongoDB internals, or Python tracebacks** (`Traceback ... line 42 ...`) to external clients — attackers use them to map your stack and table names!
- Log the full traceback securely on the server tagged with `requestId: "req_9a8f12c4"`, and return only the safe message + `requestId` to the user so support teams can look it up instantly.

## Common mistakes
- Returning `200 OK` with `{"success": false, "error": "..."}` (breaks HTTP semantics and monitoring alerts).
- Returning different JSON error shapes across different routes.
- Returning raw database exception messages or file paths in `500` error bodies.
- Allowing unbounded query parameters (`?limit=9999999`) without enforcing a server-side maximum cap.

## Practical exercise
1. Write a clean JSON error response (`409 Conflict`) when a customer tries to order 10 copies of `"T01"` while only 3 copies remain in stock.
2. Write an RFC 9457 `application/problem+json` response (`422`) when a client sends `{"title": "", "price": -100}` to `POST /books`.
3. Explain why `requestId` should appear in both server logs and client error payloads.

## Knowledge check
1. When should an API return `422 Unprocessable Content` vs `400 Bad Request` vs `409 Conflict`?
2. What Content-Type header does the RFC 9457 Problem Details standard use?
3. Why must backend APIs enforce a maximum cap on `?limit=` query parameters?
4. Why is leaking raw Python/SQL stack traces in `500` responses a security risk?
5. What makes an error schema helpful for frontend UI forms showing field-level validation errors?

## Quick revision
- Validate **headers, paths, query params, and JSON bodies** at the backend boundary.
- Return exact semantic status codes (`400`, `401`, `403`, `404`, `409`, `422`, `500`).
- Use **one uniform JSON error format** (custom envelope or **RFC 9457 `problem+json`**) with field details and a `requestId` — never expose raw stack traces.
