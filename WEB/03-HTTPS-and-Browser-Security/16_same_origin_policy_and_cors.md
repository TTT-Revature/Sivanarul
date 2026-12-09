# 16. Same-Origin Policy, Origins, and CORS Preflight Requests

## Learning objectives
- Define a web **Origin** (`scheme + host + port`).
- Explain the browser's **Same-Origin Policy (SOP)** and why it protects users.
- Understand how **CORS (Cross-Origin Resource Sharing)** headers and **`OPTIONS` preflight requests** selectively permit safe cross-origin API calls.

---

## 1. What Is an Origin?
An **origin** is defined strictly by three parts:
**`Origin = <Scheme> + <Host> + <Port>`**

Let's compare against `https://booknest.com:443/books`:

| URL Compared | Same Origin? | Reason |
|---|---|---|
| `https://booknest.com/orders` | **Yes** | Same scheme (`https`), host (`booknest.com`), default port (`443`) |
| `http://booknest.com/books` | **No** | Different **scheme** (`http` vs `https`) |
| `https://api.booknest.com/books` | **No** | Different **host** (subdomain differs) |
| `https://booknest.com:8443/books` | **No** | Different **port** (`8443` vs `443`) |

---

## 2. Same-Origin Policy (SOP)
Imagine you are logged into `https://mybank.com` (your browser holds your banking session cookie). Then in another tab, you visit `https://evil-site.com`.

Without **Same-Origin Policy**, JavaScript on `evil-site.com` could quietly run `fetch("https://mybank.com/api/balance")` — your browser would attach your bank cookies, and `evil-site.com` could read your bank balance or transfer funds!

**SOP Rule:** By default, **browsers block JavaScript from reading responses** fetched from a *different* origin.
*(Important: Notice SOP is enforced **by web browsers**! `curl`, Postman, and Python backend scripts do NOT enforce SOP or CORS.)*

---

## 3. CORS — Allowing Safe Cross-Origin APIs
Modern apps often host their frontend on `https://booknest.com` (or `http://localhost:3000`) and their backend API on `https://api.booknest.com` (`http://localhost:8000`). Because ports/hosts differ, those are **cross-origin** requests!

**CORS** lets the backend API explicitly tell the browser which frontend origins are allowed to read its responses via HTTP response headers:

```http
Access-Control-Allow-Origin: https://booknest.com
Access-Control-Allow-Methods: GET, POST, PATCH, DELETE, OPTIONS
Access-Control-Allow-Headers: Content-Type, Authorization
Access-Control-Allow-Credentials: true
```

### Important wildcard rule with credentials
- Public APIs (no cookies/`Authorization`): `Access-Control-Allow-Origin: *` is valid.
- Authenticated APIs (`Access-Control-Allow-Credentials: true`): you **CANNOT** use `*`! You must return the exact specific origin (`Access-Control-Allow-Origin: https://booknest.com`).

---

## 4. Simple Requests vs. CORS Preflight (`OPTIONS`)

### Simple Requests (No preflight)
Plain `GET` (or `POST` with `text/plain` / `application/x-www-form-urlencoded` and no custom headers like `Authorization`) goes straight to the server; the browser checks `Access-Control-Allow-Origin` on the response before letting JavaScript read the body.

### Preflight Requests (`OPTIONS` before non-simple requests)
Whenever frontend JavaScript sends:
- `Content-Type: application/json`, OR
- Custom headers like `Authorization: Bearer ...`, OR
- Methods like `PUT`, `PATCH`, `DELETE`,

the browser **first sends an automatic `OPTIONS` preflight request** asking *"May I send this actual request?"*:

```mermaid
sequenceDiagram
    participant B as Browser (localhost:3000)
    participant API as Backend API (localhost:8000)
    B->>API: 1. OPTIONS /api/books (Origin + Access-Control-Request-Method: POST + Headers: Content-Type, Authorization)
    API-->>B: 2. 204 No Content (Access-Control-Allow-Origin, Allow-Methods, Allow-Headers)
    B->>API: 3. POST /api/books (Actual JSON payload)
    API-->>B: 4. 201 Created (with Access-Control-Allow-Origin)
```

If the server fails to reply `200`/`204` to `OPTIONS` or omits `Content-Type` / `Authorization` in `Access-Control-Allow-Headers`, the browser blocks step 3 completely and logs a red **CORS error** in the DevTools Console!

## Common mistakes
- Confusing CORS as a server firewall: CORS does **not** stop `curl`, Postman, or bots from calling your API — it only instructs *browsers* which frontend origins may read responses!
- Forgetting to handle `OPTIONS` preflight requests on custom backends (`405 Method Not Allowed` causes every JSON `POST` from the browser to fail!).
- Combining `Access-Control-Allow-Origin: *` with `Access-Control-Allow-Credentials: true` (browsers reject this combination).
- Blaming the frontend code for a CORS error — **CORS headers must always be returned by the backend server!**

## Practical exercise
1. Compare these pairs to `http://localhost:3000`:
   - `http://localhost:8000`
   - `http://127.0.0.1:3000`
   - `https://localhost:3000`
   - `http://localhost:3000/api/books`
   Which one is **same-origin**?
2. Trace why `fetch("http://localhost:8000/books", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" })` from `http://localhost:3000` triggers **two** network requests (`OPTIONS` then `POST`).

## Knowledge check
1. Which three URL components define an **origin**?
2. Why does the Same-Origin Policy allow `curl` to hit any URL freely while browsers block cross-origin JS reads?
3. What triggers a CORS **preflight** (`OPTIONS`) request?
4. Name the three core `Access-Control-Allow-*` response headers returned on a preflight response.
5. Why can't `Access-Control-Allow-Origin: *` be combined with `Access-Control-Allow-Credentials: true`?

## Quick revision
- **Origin** = `scheme + host + port`.
- **Same-Origin Policy** protects users by preventing untrusted sites from reading responses from other origins.
- **CORS** uses backend `Access-Control-Allow-*` headers (and automatic browser **`OPTIONS`** preflights before JSON/`PUT`/`DELETE`/auth requests) to safely allow cross-origin frontend apps.
