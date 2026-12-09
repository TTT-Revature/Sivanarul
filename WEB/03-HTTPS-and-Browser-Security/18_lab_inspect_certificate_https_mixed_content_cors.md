# 18. Lab — Inspect a Certificate and Diagnose HTTPS, Mixed-Content, and CORS Failures

## Learning objectives
- Inspect a live TLS certificate chain and cipher using **Browser DevTools** and **`openssl`** / **`curl`**.
- Diagnose real **HTTPS/TLS**, **Mixed Content**, and **CORS** failures from error messages and headers.

---

## Part 1: Inspect a Live Certificate

### Method A: Browser DevTools (Security Tab)
1. Visit `https://github.com` (or `https://expired.badssl.com` in an isolated test!).
2. Open DevTools (`F12`) → click **»** → **Security** tab (or click the padlock/site-info icon in the address bar → *Connection is secure* → *Certificate is valid*).
3. Record:
   - **Issued To (Common Name / SAN):** e.g., `github.com`
   - **Issued By (Intermediate CA):** e.g., `Sectigo ECC Domain Validation Secure Server CA`
   - **Validity Dates:** `Issued On` and `Expires On`
   - **TLS Protocol & Cipher:** e.g., `TLS 1.3`, `AES_128_GCM` / `X25519`

### Method B: Command Line (`curl -vI` or `openssl`)
```bash
# Quick TLS handshake summary via curl
curl -vI https://github.com 2>&1 | findstr /i "SSL TLS subject issuer expire"
```
*(On macOS/Linux replace `findstr /i` with `grep -iE`.)*

Or inspect the full certificate chain with `openssl`:
```bash
openssl s_client -connect github.com:443 -servername github.com
```
Look at:
- `Certificate chain` (`0 s:CN=...` Leaf → `1 s:...` Intermediate)
- `Verify return code: 0 (ok)`

---

## Part 2: Diagnose Broken HTTPS Certificates (Safe Test Sandbox)
Visit or test `curl` against `https://expired.badssl.com` and `https://wrong.host.badssl.com`:

```bash
curl -I https://expired.badssl.com
curl -I https://wrong.host.badssl.com
```

Observe the failures:
1. **`expired.badssl.com`:** Certificate `Not After` date is in the past → browser shows `NET::ERR_CERT_DATE_INVALID`.
2. **`wrong.host.badssl.com`:** Domain `wrong.host.badssl.com` is absent from certificate **SAN** → browser shows `NET::ERR_CERT_COMMON_NAME_INVALID`.

*(Never run `curl -k` / `--insecure` in production scripts to silence certificate errors — fix the certificate instead!)*

---

## Part 3: Diagnose a Mixed-Content Failure
Check DevTools Console when an HTTPS page tries to load an HTTP resource:

```text
Mixed Content: The page at 'https://mixed.badssl.com/' was loaded over HTTPS,
but requested an insecure script 'http://mixed.badssl.com/insecure.js'.
This request has been blocked; the content must be served over HTTPS.
```

### Troubleshooting checklist
1. Check **DevTools Console** & **Network** tab (`blocked:mixed-content`).
2. Look at the initiator line in HTML/JS for hardcoded `http://`.
3. Replace with `https://` or relative URLs (and verify `X-Forwarded-Proto` if behind a proxy).

---

## Part 4: Reproduce and Fix a Local CORS Failure
Run a two-origin local test using two terminals:

1. **Terminal 1 (Frontend on port `3000`):**
   Create `front/index.html`:
   ```html
   <script>
     fetch("http://localhost:8000/data.json", {
       method: "POST",
       headers: { "Content-Type": "application/json" },
       body: JSON.stringify({ test: true })
     })
       .then(r => r.json())
       .then(console.log)
       .catch(console.error);
   </script>
   ```
   Run `python -m http.server 3000` inside `front/`.

2. **Terminal 2 (Backend without CORS on port `8000`):**
   Run `python -m http.server 8000` in another folder.

3. Visit `http://localhost:3000` with DevTools open:
   - Look in **Network**: see the **`OPTIONS`** preflight fail (`501 Unsupported method` or missing `Access-Control-Allow-Origin`).
   - Look in **Console**: see `Access to fetch at 'http://localhost:8000/...' from origin 'http://localhost:3000' has been blocked by CORS policy`.

4. **How you verify a CORS-enabled server with `curl`:**
   ```bash
   curl -i -X OPTIONS http://localhost:8000/api/books \
     -H "Origin: http://localhost:3000" \
     -H "Access-Control-Request-Method: POST" \
     -H "Access-Control-Request-Headers: Content-Type"
   ```
   A properly configured backend returns `204` / `200` with:
   - `Access-Control-Allow-Origin: http://localhost:3000`
   - `Access-Control-Allow-Methods: POST, ...`
   - `Access-Control-Allow-Headers: Content-Type`

---

## Lab Questions to Answer
1. Which TLS version and issuer CA did `github.com` present in your inspection?
2. What exact error distinguishes an expired certificate from a hostname/SAN mismatch?
3. Why does a CORS failure appear in the browser Console even though `curl` succeeds against the exact same URL?
4. When simulating a CORS preflight with `curl`, which three request headers must you include?

## Quick revision
- Inspect certs with **DevTools → Security** or `openssl s_client` / `curl -vI`.
- Mixed Content errors indicate an `https://` page requesting `http://` assets/APIs.
- Diagnose CORS by checking the **`OPTIONS` preflight response** headers (`Access-Control-Allow-Origin`, `-Methods`, `-Headers`).
