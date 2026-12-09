# 17. `Secure`, `HttpOnly`, and `SameSite` Cookies; Mixed-Content Troubleshooting

## Learning objectives
- Harden browser session cookies using **`Secure`**, **`HttpOnly`**, and **`SameSite`** flags.
- Understand what **XSS** and **CSRF** attacks each cookie attribute defends against.
- Diagnose and fix **Mixed Content** errors on HTTPS pages.

---

## 1. Cookie Security Flags (`Set-Cookie`)

By default, a plain cookie (`Set-Cookie: session=abc`) can be read by JavaScript, sent over unencrypted HTTP, and attached on cross-site requests! Always secure authentication cookies with three flags:

```http
Set-Cookie: session_id=sess_98f1a2; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=86400
```

| Flag | What It Does | Attack It Prevents |
|---|---|---|
| **`Secure`** | Browser sends cookie **only over `https://`** (never cleartext `http://`) | Network sniffing / MITM interception |
| **`HttpOnly`** | Hides cookie from `document.cookie` in JavaScript | **XSS (Cross-Site Scripting)** stealing session tokens via JS |
| **`SameSite=Strict`** | Never sends cookie on *any* cross-site request (even clicking links from Google!) | **CSRF (Cross-Site Request Forgery)** |
| **`SameSite=Lax`** *(default in modern browsers)* | Sends cookie on safe top-level navigation (`<a href>`), blocks cross-site `POST` / `fetch` | **CSRF** without breaking incoming links |
| **`SameSite=None; Secure`** | Sends cookie on all cross-site requests (must also set `Secure`!) | Embedded widgets / separate frontend-backend domains needing cookies |

### Quick defense mental model
- **Stealing a cookie via Wi-Fi?** Blocked by **`Secure`**.
- **Stealing a cookie via injected JS (`document.cookie`)?** Blocked by **`HttpOnly`**.
- **Tricking your browser into submitting a hidden bank transfer from another tab?** Blocked by **`SameSite=Lax` / `Strict`** (plus CSRF tokens).

---

## 2. Mixed Content Errors on HTTPS Sites

### What is Mixed Content?
**Mixed Content** happens when an HTML page loaded securely over **`https://`** tries to fetch sub-resources (CSS, JS, images, fonts, or `fetch()` API calls) over insecure **`http://`**!

```html
<!-- Page loaded at https://booknest.com -->
<img src="http://cdn.example.com/cover.jpg" />        <!-- Passive Mixed Content -->
<script src="http://cdn.example.com/app.js"></script> <!-- Active Mixed Content (DANGEROUS!) -->
```

### Two types of Mixed Content
1. **Active Mixed Content** (`<script>`, `<link rel="stylesheet">`, `fetch()`, `<iframe>` over `http://`):
   An attacker on Wi-Fi could replace `http://.../app.js` with malicious code and take full control of your `https://` page!
   **Browser behavior:** **Blocked completely** (`Mixed Content: The page at 'https://...' was loaded over HTTPS, but requested an insecure script/endpoint 'http://...'`).
2. **Passive / Optional Mixed Content** (`<img>`, `<audio>`, `<video>` over `http://`):
   Browsers either **auto-upgrade** to `https://` or block them and remove the secure lock icon.

### How to fix Mixed Content permanently
1. Always load external resources and APIs using **`https://`** (or relative paths `/css/styles.css` so they match whatever scheme loaded the page!).
2. When running behind a reverse proxy (Nginx / Cloudflare / AWS ALB) that terminates TLS and forwards plain HTTP internally to Python/Node:
   Make sure the backend respects **`X-Forwarded-Proto: https`** so generated redirect/asset URLs use `https://` instead of `http://`!
3. Optionally add CSP header `Content-Security-Policy: upgrade-insecure-requests` during migrations to instruct browsers to auto-upgrade `http://` sub-requests to `https://`.

## Common mistakes
- Storing JWT auth tokens in `localStorage` instead of `HttpOnly` cookies when XSS protection is critical (`localStorage` is readable by any JS on the page!).
- Setting `SameSite=None` without adding `Secure` (modern browsers reject `SameSite=None` cookies lacking `Secure`).
- Hardcoding `http://api.booknest.com/...` in frontend JS so it works locally, then forgetting it breaks with **Mixed Content** when deployed to `https://booknest.com`!
- Using protocol-relative URLs `//cdn.example.com/...` (legacy anti-pattern — explicitly write `https://...`).

## Practical exercise
1. Write a production-safe `Set-Cookie` header for an admin login session and explain the job of each flag.
2. Explain why `fetch("http://api.booknest.com/books")` fails inside a page served from `https://booknest.com`, even if the API works fine in `curl`.
3. Explain what `SameSite=Strict` breaks that `SameSite=Lax` allows.

## Knowledge check
1. Can JavaScript read `document.cookie` if the `HttpOnly` flag is set?
2. Which cookie flag stops a cookie from ever being sent over plain HTTP?
3. What attack do `SameSite=Lax` and `SameSite=Strict` primarily help prevent?
4. What is the difference between **active** and **passive** mixed content?
5. Why can an HTTPS page sitting behind a load balancer accidentally generate `http://` links if `X-Forwarded-Proto` is ignored?

## Quick revision
- Auth cookies need **`Secure; HttpOnly; SameSite=Lax`** (or `Strict`).
- **`Secure`** protects over the wire; **`HttpOnly`** blocks JS/`XSS` access; **`SameSite`** mitigates `CSRF`.
- **Mixed Content** occurs when `https://` pages request `http://` assets/APIs — fix by using `https://` or relative URLs everywhere.
