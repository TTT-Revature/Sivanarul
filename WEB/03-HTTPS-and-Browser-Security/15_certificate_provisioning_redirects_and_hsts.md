# 15. Certificate Provisioning, Renewal, HTTPS Redirects, and HSTS

## Learning objectives
- Understand how domains obtain and automatically renew TLS certificates (**ACME / Let's Encrypt**).
- Configure clean **HTTP → HTTPS redirects** (`301` vs `308`).
- Explain how **HSTS (`Strict-Transport-Security`)** protects users against downgrade attacks.

---

## 1. Certificate Provisioning and Automatic Renewal

In the past, buying a TLS certificate took days of manual paperwork and manual yearly replacement (leading to famous outages when someone forgot to renew!).

Today, **ACME (Automated Certificate Management Environment)** — popularized by **Let's Encrypt** (a free, automated CA) and tools like **Certbot**, **Caddy**, and cloud load balancers (AWS ACM, Cloudflare) — automates everything:

### How ACME proves you own the domain
1. **HTTP-01 Challenge:** Let's Encrypt says *"Place secret token `xyz` at `http://booknest.com/.well-known/acme-challenge/abc`"*. When Let's Encrypt fetches it over HTTP, domain control is verified!
2. **DNS-01 Challenge:** Create a temporary DNS `TXT` record `_acme-challenge.booknest.com` (required for **wildcard** certificates like `*.booknest.com` or internal servers not exposed on port `80`).

### Automated renewal
- Let's Encrypt certificates last **90 days** (short lifetimes limit damage if compromised and enforce automation).
- Background tools (Certbot systemd timers, Kubernetes `cert-manager`, Caddy) automatically renew at ~60 days (30 days before expiry) with zero downtime.

---

## 2. Redirecting HTTP to HTTPS
When a user types `booknest.com` into the browser bar, browsers historically tried `http://booknest.com` (`port 80`) first unless told otherwise. Your web server (Nginx, Caddy, cloud load balancer) must redirect all HTTP traffic to HTTPS:

```nginx
# Example Nginx redirect block
server {
    listen 80;
    server_name booknest.com www.booknest.com;
    return 301 https://$host$request_uri;
}
```

### `301` vs `308` for redirects
- **`301 Moved Permanently`:** Standard for browser `GET` page visits.
- **`308 Permanent Redirect`:** Strictly preserves the HTTP method (`POST` stays `POST`, `PUT` stays `PUT`) — much safer for API servers so a `POST /orders` never gets downgraded to `GET /orders`!

---

## 3. HSTS (`Strict-Transport-Security`)

### The gap with HTTP → HTTPS redirects alone
Suppose a user sits on public café Wi-Fi and clicks an `http://booknest.com` link:
1. The very first `GET http://booknest.com` packet travels in **cleartext**!
2. An attacker on the Wi-Fi (**SSL Stripping** attack) intercepts that HTTP request, talks HTTPS to `booknest.com` behind the scenes, and relays everything back to the victim over fake plain HTTP!

### How HSTS closes that gap
**HSTS** is an HTTPS response header instructing the browser:
*"Remember that `booknest.com` ONLY speaks HTTPS. For the next N seconds, **never** send plain HTTP to this domain — automatically upgrade every link or typed `http://` to `https://` inside the browser BEFORE touching the network!"*

```http
Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
```

| Directive | Meaning |
|---|---|
| `max-age=31536000` | Remember rule for 1 year (`31,536,000` seconds) |
| `includeSubDomains` | Apply strictly to `api.booknest.com`, `admin.booknest.com`, etc. too |
| `preload` | Opt into browser hardcoded **HSTS Preload List** (protects even the *very first* visit ever!) |

### Caution when enabling HSTS
- Test with a short `max-age=300` (5 minutes) first! If you set `max-age=31536000; includeSubDomains` and one subdomain lacks HTTPS, users will be locked out of that subdomain for a year!
- Browsers ignore `Strict-Transport-Security` sent over plain HTTP (it is only honored over a valid HTTPS connection).

## Common mistakes
- Letting TLS certificates expire manually instead of automating renewal (ACME / cloud managed certs).
- Using `301` or `302` redirects on `POST` API endpoints instead of **`308`** (or rejecting cleartext HTTP APIs directly).
- Turning on `HSTS` with `includeSubDomains` and `max-age=31536000` before verifying every subdomain supports valid HTTPS.
- Sending HSTS headers over `http://` (browsers ignore them unless sent over trusted `https://`).

## Practical exercise
1. Run `curl -I https://github.com` and inspect whether `strict-transport-security` is present and what `max-age` it sets.
2. Explain step-by-step how **HTTP-01** vs **DNS-01** ACME validation works.
3. Explain why `308` is preferred over `301` if redirecting an API endpoint.

## Knowledge check
1. Why do automated CAs like Let's Encrypt issue 90-day certificates?
2. Which ACME challenge type is required for wildcard (`*.example.com`) certificates?
3. What security weakness does an HTTP-to-HTTPS redirect alone leave open on the very first request?
4. What does `Strict-Transport-Security: max-age=31536000` tell the browser to do?
5. Why should you start with a small `max-age` before turning on HSTS with `includeSubDomains`?

## Quick revision
- **ACME** (`HTTP-01` / `DNS-01`) automates free TLS certificate issuance and renewal.
- Redirect `http://` (`80`) → `https://` (`443`) using `301` (sites) or `308` (APIs).
- **HSTS** forces browsers to auto-upgrade `http://` → `https://` locally, preventing SSL-stripping attacks.
