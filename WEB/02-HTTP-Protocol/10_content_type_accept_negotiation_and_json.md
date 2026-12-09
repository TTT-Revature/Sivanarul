# 10. `Content-Type`, `Accept`, Content Negotiation, and JSON Payloads

## Learning objectives
- Understand the difference between **`Content-Type`** and **`Accept`** headers.
- Explain **content negotiation** between client and server.
- Structure clean, valid **JSON payloads** for HTTP APIs.

---

## 1. `Content-Type` vs. `Accept`

These two headers describe **media types (MIME types)** in opposite directions:

| Header | Meaning | Question It Answers |
|---|---|---|
| **`Content-Type`** | Describes the format of the **body currently attached** to *this* message | *"What format am I sending you right now?"* |
| **`Accept`** | Sent by the **client** in the request to state what formats it can understand back | *"What format do I want in your response?"* |

```text
Client ---[ Accept: application/json ]---------> Server
Client <--[ Content-Type: application/json ]---- Server
```

When sending a `POST` or `PUT` body, the **request itself** ALSO carries `Content-Type`:
```http
POST /api/books HTTP/1.1
Host: api.booknest.com
Content-Type: application/json
Accept: application/json

{"code": "T05", "title": "Clean APIs", "price": 499}
```

---

## 2. Common MIME Types (`type/subtype`)

| MIME Type | Usage |
|---|---|
| `application/json` | Modern REST API payloads (UTF-8 by default) |
| `text/html; charset=utf-8` | Web pages |
| `text/css` | Stylesheets |
| `text/javascript` | JavaScript scripts |
| `application/x-www-form-urlencoded` | Standard HTML `<form>` submissions (`title=Python&price=450`) |
| `multipart/form-data` | File uploads (`<input type="file">`) + mixed form fields |
| `application/xml` / `text/xml` | SOAP / legacy XML APIs |
| `text/plain` | Raw text |
| `image/png`, `image/svg+xml`, `application/pdf` | Images and downloadable binary files |

---

## 3. Content Negotiation
**Content negotiation** lets the same URL serve different formats based on the client's `Accept` header (plus optional `Accept-Language` or `Accept-Encoding: gzip, br`):

1. Browser requests `GET /reports/sales` with `Accept: text/html` → Server returns an HTML table.
2. Mobile app or Python script requests `GET /reports/sales` with `Accept: application/json` → Server returns JSON.
3. Export client requests `GET /reports/sales` with `Accept: text/csv` → Server returns CSV.

### Quality values (`q` weights)
Clients can express preference priority (`0.0` to `1.0`, default `1.0`):
```http
Accept: application/json, text/plain;q=0.8, */*;q=0.5
```
If the server cannot produce any format matching `Accept`, it returns **`406 Not Acceptable`**.
If a client sends an unsupported request body format (for instance, XML to a JSON-only endpoint), the server returns **`415 Unsupported Media Type`**.

---

## 4. Working with JSON Payloads
**JSON (JavaScript Object Notation)** is the dominant data interchange format for web APIs because it is lightweight, human-readable, and natively parsed by browsers, Python (`json`), and databases.

### Strict JSON syntax rules
1. Keys **must** use **double quotes** (`"title"`, NOT `'title'` or unquoted `title`).
2. Strings **must** use **double quotes**.
3. **No trailing commas** (`[1, 2,]` is invalid JSON!).
4. Valid JSON value types only: `string`, `number`, `boolean` (`true`/`false`), `null`, `array`, `object` (no `Date`, no comments `//`, no `undefined`). Dates are serialized as **ISO 8601 strings** (`"2026-12-07T11:55:00Z"`).

### Good JSON payload design
```json
{
  "orderNo": 4001,
  "status": "COMPLETED",
  "createdAt": "2026-12-07T06:25:00Z",
  "items": [
    { "code": "T01", "name": "Python Programming", "qty": 2, "unitPrice": 450.0 }
  ],
  "totals": {
    "subtotal": 900.0,
    "discount": 0.0,
    "grandTotal": 900.0
  }
}
```

### Testing JSON endpoints with `curl`
```bash
curl -X POST http://localhost:8000/api/books \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{"code":"T09","title":"Web Networking","price":599,"stock":10}'
```

## Common mistakes
- Forgetting `-H "Content-Type: application/json"` in `curl`, which defaults to `application/x-www-form-urlencoded` and causes `415` or `422` errors!
- Confusing `Content-Type` (format of payload *in this message*) with `Accept` (format *requested for the reply*).
- Writing single quotes, comments, or trailing commas inside JSON payloads.
- Returning HTML error pages (`<!DOCTYPE html>`) from a JSON API endpoint when `Accept: application/json` was requested.

## Practical exercise
1. Send a request to `https://httpbin.org/post` using `curl` with `Content-Type: application/json` and JSON data, and inspect how `httpbin` echoes headers and `json`.
2. Send a request to `https://httpbin.org/get` with `Accept: text/html` vs `Accept: application/json` using `curl -H`.
3. Fix the 4 syntax errors in this broken JSON snippet:
   `{ 'title': 'HTTP Guide', price: 400, tags: ['web', 'http',], }`

## Knowledge check
1. Which header tells the server what data format a `POST` request body contains?
2. Which header tells the server what response format the client prefers?
3. What HTTP status code is returned when the request body's `Content-Type` is unsupported?
4. Name three rules valid JSON enforces that Python dictionaries or JS objects allow.
5. How should dates/timestamps be represented inside JSON payloads?

## Quick revision
- **`Content-Type`** = format of *this* message body; **`Accept`** = desired response format.
- **Content negotiation** serves HTML, JSON, or CSV cleanly using `Accept` headers.
- JSON requires double quotes, no comments, no trailing commas, and ISO 8601 strings for timestamps.
