# 12. Lab — Inspect HTTP Exchanges with `curl` and DevTools; Compare HTTP/1.1, HTTP/2, and HTTP/3

## Learning objectives
- Capture and read raw HTTP requests, headers, redirects, and conditional `304` responses using **`curl`** and **DevTools**.
- Compare the architecture and performance differences across **HTTP/1.1**, **HTTP/2**, and **HTTP/3**.

---

## Part 1: Inspect HTTP Exchanges with `curl`

Run these commands in your terminal against `https://httpbin.org` (or a local test server) and inspect the output:

### 1. Inspect headers & body (`-i` and `-v`)
```bash
# -i includes response headers above the body
curl -i https://httpbin.org/get

# -v shows TLS handshake + outgoing request (>) + incoming response (<)
curl -v https://httpbin.org/get
```
Look for:
- Outgoing `> GET /get HTTP/2` (or `HTTP/1.1`) and `> Host: ...`
- Incoming `< HTTP/2 200` and `< content-type: application/json`

### 2. Send a JSON `POST` request
```bash
curl -i -X POST https://httpbin.org/post \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d '{"book": "MongoDB Guide", "price": 550}'
```

### 3. Inspect a redirect (`301` / `302`) with and without `-L`
```bash
# Without -L: stops at the 302 redirect and shows the Location header
curl -i "https://httpbin.org/redirect-to?url=/get"

# With -L: automatically follows the Location redirect to 200 OK
curl -iL "https://httpbin.org/redirect-to?url=/get"
```

### 4. Inspect an `ETag` & `304 Not Modified` exchange
```bash
# 1. Grab an ETag returned by a test endpoint
curl -I "https://httpbin.org/etag/v1-demo"

# 2. Revalidate using If-None-Match (observe 304 Not Modified!)
curl -i -H 'If-None-Match: "v1-demo"' "https://httpbin.org/etag/v1-demo"
```
Notice the **`304`** status code and empty body on the second request!

---

## Part 2: Inspect HTTP Version in Browser DevTools

1. Open Chrome/Edge DevTools (`F12`) → **Network** tab.
2. Right-click the table column header row (`Name`, `Status`, `Type`, `Size`) and enable the **`Protocol`** column.
3. Visit `https://www.google.com` or `https://github.com` and look at the **Protocol** column:
   - `http/1.1` → HTTP/1.1
   - `h2` → **HTTP/2**
   - `h3` → **HTTP/3**

---

## Part 3: Comparing HTTP/1.1, HTTP/2, and HTTP/3

```text
HTTP/1.1 (TCP):  [Req 1] ---> wait ---> [Resp 1] ---> [Req 2] ... (1 req at a time per connection)
HTTP/2   (TCP):  [Stream 1 + Stream 2 + Stream 3 multiplexed concurrently on 1 TCP connection]
HTTP/3  (QUIC):  [Independent encrypted UDP streams — 1 dropped packet does NOT stall other streams!]
```

| Feature | HTTP/1.1 (1997) | HTTP/2 (2015) | HTTP/3 (2022) |
|---|---|---|---|
| **Transport** | TCP | TCP | **QUIC over UDP** |
| **Wire format** | Plain text | Binary framing | Binary framing |
| **Multiplexing** | No (browsers open ~6 parallel TCP connections per domain) | **Yes** (many parallel streams over 1 TCP connection) | **Yes** (independent QUIC streams) |
| **Header compression** | None | **HPACK** | **QPACK** |
| **Head-of-Line (HoL) Blocking** | HTTP HoL + TCP HoL | No HTTP HoL, **still suffers TCP HoL** if 1 packet drops | **Eliminates TCP HoL blocking!** |
| **Connection setup** | TCP + TLS (slow on cold connect) | TCP + TLS | Faster 0-RTT / 1-RTT handshake built into QUIC |
| **Encryption** | Optional | TLS used in all browsers | **Built-in TLS 1.3 mandatory** |

### Why HTTP/3 matters on mobile networks
In HTTP/2 over TCP, if one packet for `image.png` gets lost on weak 4G/5G Wi-Fi, the operating system's TCP stack pauses **all** HTTP/2 streams (`app.js`, `styles.css`, API JSON) on that connection until that one packet is retransmitted.
In HTTP/3 (QUIC over UDP), each stream is independent — a lost `image.png` packet only pauses `image.png`, while `app.js` and `styles.css` finish immediately!

---

## Lab Questions to Answer
1. Which `curl` flag prints response headers alongside the body, and which shows full request + response headers?
2. What did `curl -iL` do differently from `curl -i` on a `302` redirect?
3. Look at the **Protocol** column in DevTools on two major websites — which showed `h2` or `h3`?
4. Why does HTTP/3 eliminate TCP head-of-line blocking that still affects HTTP/2?

## Quick revision
- Use `curl -i`, `curl -v`, `curl -I` (`HEAD`), and `curl -L` (follow redirects) to inspect HTTP exchanges cleanly.
- Enable **Protocol** in DevTools Network to distinguish `http/1.1`, `h2`, and `h3`.
- **HTTP/2** added binary multiplexing over TCP; **HTTP/3** moved to **QUIC over UDP** to eliminate TCP head-of-line blocking.
