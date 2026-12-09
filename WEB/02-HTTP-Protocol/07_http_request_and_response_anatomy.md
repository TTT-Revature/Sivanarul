# 07. HTTP Request and Response Anatomy — Methods, Paths, Headers, and Bodies

## Learning objectives
- Dissect the exact wire structure of an **HTTP request** and **HTTP response**.
- Understand **start lines**, **headers**, the **blank line separator**, and **optional message bodies**.
- Read raw HTTP messages cleanly using `curl -v`.

---

## 1. What HTTP Looks Like on the Wire
HTTP/1.1 is a human-readable, text-based request/response protocol. Both requests and responses share the exact same four-part structure:

```text
1. Start Line        (Request-Line OR Status-Line)
2. Headers           (Key: Value metadata pairs, one per line)
3. Empty Line        (CRLF blank line separating headers from body)
4. Message Body      (Optional payload: JSON, HTML, form data, binary)
```

---

## 2. Anatomy of an HTTP Request

```http
POST /api/books?currency=INR HTTP/1.1
Host: api.booknest.com
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
Content-Length: 62

{"title": "MongoDB Guide", "category": "Database", "price": 550}
```

### Breaking down every part
1. **Request Line:** `<METHOD> <PATH+QUERY> <HTTP-VERSION>`
   - **Method:** `POST` (what action to perform)
   - **Request Target (Path + Query):** `/api/books?currency=INR`
   - **HTTP Version:** `HTTP/1.1`
2. **Request Headers:** Key-value pairs passing metadata:
   - `Host`: Target domain name (mandatory in HTTP/1.1 so one server IP can host multiple domains).
   - `Content-Type`: Format of the outgoing body (`application/json`).
   - `Authorization`: Credentials/token identifying the caller.
   - `Accept`: Formats the client wants back (`application/json`).
   - `User-Agent`: Client software identifier (`curl/8.x` or Chrome).
   - `Content-Length`: Exact byte size of the body.
3. **Blank Line:** Signals *"headers are finished; body starts next."*
4. **Request Body:** Payload data (used mainly with `POST`, `PUT`, `PATCH`; `GET` and `DELETE` normally have no body).

---

## 3. Anatomy of an HTTP Response

```http
HTTP/1.1 201 Created
Content-Type: application/json; charset=utf-8
Content-Length: 78
Location: /api/books/D09
Cache-Control: no-store

{"code": "D09", "title": "MongoDB Guide", "category": "Database", "price": 550}
```

### Breaking down every part
1. **Status Line:** `<HTTP-VERSION> <STATUS-CODE> <REASON-PHRASE>`
   - `HTTP/1.1`, `201`, `Created`
   *(Note: HTTP/2 & HTTP/3 omit the reason phrase `"Created"` on the wire and send numeric status `201` via compressed binary frames!)*
2. **Response Headers:** Server metadata:
   - `Content-Type`: Tells the client how to parse the returned body.
   - `Location`: URL of newly created resource (or redirect destination).
   - `Set-Cookie`: Instructs browsers to store a cookie.
   - `Cache-Control` / `ETag`: Caching rules.
3. **Blank Line:** Separates headers from body.
4. **Response Body:** HTML page, JSON object, CSS file, image bytes, or empty (e.g., on `204 No Content`).

---

## 4. Header Rules You Should Know
- **Header names are case-insensitive:** `Content-Type`, `content-type`, and `CONTENT-TYPE` all mean the exact same thing (`HTTP/2` normalizes all header names to lowercase).
- **Header values ARE case-sensitive** (for example, Bearer tokens or ETag values).
- **Content-Length vs Chunked Encoding:** If the server doesn't know total size ahead of time (streaming), HTTP/1.1 uses `Transfer-Encoding: chunked` instead of `Content-Length`.

---

## 5. Viewing Raw Anatomy with `curl -v`
Run `curl -v` (verbose) in terminal:

```bash
curl -v https://httpbin.org/json
```

In `curl -v` output:
- Lines starting with `*` → TLS / connection diagnostics.
- Lines starting with `>` → **Outgoing HTTP Request** (start line + headers).
- Lines starting with `<` → **Incoming HTTP Response** (status line + headers).
- Following text → **Response Body**.

## Common mistakes
- Forgetting the `Content-Type: application/json` header when sending JSON, causing the server to reject or fail to parse the body.
- Sending sensitive tokens inside the URL query string (`?token=secret`) instead of the `Authorization` header (URLs get logged in browser history and proxy logs!).
- Trying to send a request body with `GET` (many proxies/servers ignore or reject `GET` bodies).

## Practical exercise
1. Run `curl -v https://example.com` and identify the request line, three request headers, status line, and `Content-Type` response header.
2. Write out a raw HTTP `POST /orders` request carrying `{"bookId": "T01", "qty": 2}` with all required headers (`Host`, `Content-Type`, `Content-Length`).

## Knowledge check
1. What three components make up an HTTP request line?
2. Why is the `Host` header required in HTTP/1.1?
3. What separates HTTP headers from the message body?
4. Are HTTP header names case-sensitive?
5. In `curl -v` output, what do the `>` and `<` prefixes indicate?

## Quick revision
- Every HTTP message consists of **Start Line + Headers + Blank Line + Optional Body**.
- Requests carry **method + path + query**; responses carry **status code**.
- Header names are case-insensitive; tokens belong in headers rather than query strings.
