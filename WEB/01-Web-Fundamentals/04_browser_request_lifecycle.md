# 04. Browser Request Lifecycle — DNS, Connection, Request, Response, and Rendering

## Learning objectives
- Trace every stage from pressing **Enter** on a URL to seeing pixels rendered on screen.
- Understand how **DNS lookup**, **TCP + TLS setup**, **HTTP request/response**, and the **Critical Rendering Path** work together.
- Identify why multiple sub-requests happen after the initial HTML arrives.

---

## End-to-End Lifecycle Overview

When you type `https://booknest.com/books` into Chrome and hit **Enter**, the browser runs through five distinct phases in fractions of a second:

```mermaid
flowchart LR
    A["1. URL Parse & Cache Check"] --> B["2. DNS Resolution"]
    B --> C["3. TCP + TLS Handshake"]
    C --> D["4. HTTP Request & Response"]
    D --> E["5. HTML Parse, Sub-requests & Render"]
```

---

## Stage 1: URL Parsing & Cache Check
1. Browser splits `https://booknest.com/books` into scheme (`https`), host (`booknest.com`), default port (`443`), and path (`/books`).
2. Checks **HSTS list** (forces HTTPS even if you typed `http://`) and **browser HTTP cache** (if valid fresh cached data exists, skips the network entirely!).

---

## Stage 2: DNS Resolution (Name → IP)
If the IP isn't cached in the browser, OS, or router:
1. Browser asks the configured **DNS Resolver** (ISP, `8.8.8.8`, or `1.1.1.1`).
2. Resolver walks Root → `.com` TLD → Authoritative nameserver and returns the IP address (e.g., `93.184.216.34`).

---

## Stage 3: Connection Setup (TCP + TLS)
1. **TCP 3-Way Handshake:** Browser and `93.184.216.34:443` exchange `SYN`, `SYN-ACK`, `ACK` to open a reliable connection.
2. **TLS Handshake (for HTTPS):** Server presents its digital certificate; browser verifies trust via Certificate Authorities (CAs) and negotiates symmetric session encryption keys. *(With TLS 1.3 or HTTP/3 QUIC, this happens in just 1–2 round trips!)*

---

## Stage 4: HTTP Request & Response
1. Browser sends the encrypted HTTP request:
   ```http
   GET /books HTTP/2
   Host: booknest.com
   Accept: text/html,application/xhtml+xml
   User-Agent: Mozilla/5.0 ...
   ```
2. Backend server handles the route, queries the database if dynamic, and returns:
   ```http
   HTTP/2 200 OK
   Content-Type: text/html; charset=utf-8
   Cache-Control: max-age=60

   <!DOCTYPE html><html>...</html>
   ```

---

## Stage 5: Parsing, Sub-Requests, and Rendering (Critical Rendering Path)
Receiving the HTML file is only the **first** network request! As the browser parses the HTML top-to-bottom, it discovers additional assets:
- `<link rel="stylesheet" href="/styles.css">` → triggers **CSS** fetch (render-blocking!)
- `<script src="/app.js"></script>` → triggers **JS** fetch (blocks parsing unless marked `defer` / `async`)
- `<img src="/cover.jpg">` → triggers **image** fetch
- `fetch("/api/books")` inside JS → triggers **JSON API** calls

### How the browser draws pixels on screen
```text
HTML bytes ---> DOM Tree -------\
                                 +---> Render Tree ---> Layout (x, y, width, height) ---> Paint Pixels!
CSS bytes  ---> CSSOM Tree -----/
```

1. **DOM (Document Object Model):** Tree representation of HTML tags.
2. **CSSOM (CSS Object Model):** Tree of computed styles matching selectors.
3. **Render Tree:** Combines visible DOM nodes with CSSOM styles (excludes `display: none`).
4. **Layout (Reflow):** Calculates exact coordinates and sizes of every box on the viewport.
5. **Paint & Composite:** Draws text, colors, borders, and layers onto the GPU/screen.

---

## Why pages sometimes feel slow (Bottlenecks)
- **High DNS or TLS latency** on first visit (solved by caching, CDN edge servers, HTTP/2 connection reuse).
- **Slow backend Time-To-First-Byte (`TTFB`)** due to unindexed DB queries before returning HTML.
- **Render-blocking scripts or unoptimized huge images** delaying First Contentful Paint (`FCP`).

## Common mistakes
- Thinking loading a web page makes only one HTTP request (in reality, a typical page fires 10–100+ requests for HTML, CSS, JS, fonts, images, and API data).
- Putting `<script>` tags in `<head>` without `defer`, blocking HTML parsing while downloading JavaScript.
- Forgetting that `CSS` is **render-blocking**: the browser waits for the CSSOM before painting so users don't see unstyled flashed HTML.

## Practical exercise
1. Open Chrome/Edge DevTools → **Network** tab, load any simple page, and identify the exact timing phases (**DNS Lookup**, **Initial Connection**, **SSL/TLS**, **Waiting (TTFB)**, **Content Download**) on the first HTML request (`Waterfall` column).
2. Explain the difference between the **DOM** and the **Render Tree**.

## Knowledge check
1. Put these stages in exact chronological order: TLS handshake, HTTP GET, DNS lookup, DOM construction, TCP handshake.
2. What does TTFB (Time To First Byte) measure?
3. Why does `<img src="...">` trigger a separate HTTP request after HTML arrives?
4. What two trees must the browser combine to build the Render Tree?
5. Why should non-critical `<script>` tags use `defer`?

## Quick revision
- **Lifecycle:** URL Parse/Cache → DNS → TCP + TLS → HTTP Request/Response → Sub-requests & Render (`DOM + CSSOM → Render Tree → Layout → Paint`).
- HTML triggers subsequent CSS, JS, image, font, and API fetches.
