# 13. HTTPS as HTTP over TLS — Encryption, Integrity, and Server Authentication

## Learning objectives
- Understand what **HTTPS** adds on top of plain **HTTP**.
- Explain the three security guarantees of **TLS (Transport Layer Security)**: **encryption**, **integrity**, and **authentication**.
- Identify what parts of a request TLS protects — and what metadata remains visible (DNS/SNI/IP).

---

## 1. Why Plain HTTP Is Unsafe
Plain **HTTP** sends everything in **cleartext** across Wi-Fi access points, ISPs, and intermediate routers:
- Passwords, cookies, session tokens, and credit cards can be **sniffed** passively on public Wi-Fi.
- Attackers on the network (Man-in-the-Middle / **MITM**) can **alter** downloaded scripts or inject malicious JavaScript/ads mid-flight.
- You have no proof the server responding to `bank.com` is actually your bank and not an imposter router!

---

## 2. HTTPS = HTTP over TLS
**HTTPS** is simply the exact same HTTP protocol (`GET`, `POST`, headers, JSON, status codes) wrapped inside an encrypted **TLS** tunnel on port `443` (instead of port `80`).

```text
+-----------------------------------+
| HTTP (GET /orders, Headers, JSON) |
+-----------------------------------+
| TLS (Encryption + Integrity + Auth)|
+-----------------------------------+
| TCP / QUIC                        |
+-----------------------------------+
```

*(Note: **TLS** replaced the older **SSL** protocol. Today people still say "SSL certificate" casually, even though modern servers strictly use **TLS 1.2** and **TLS 1.3** — SSL 2.0/3.0 and TLS 1.0/1.1 are deprecated and insecure.)*

---

## 3. The Three Core Guarantees of TLS

| Guarantee | What It Protects Against | How TLS Achieves It |
|---|---|---|
| **1. Encryption (Confidentiality)** | Passive eavesdropping / Wi-Fi sniffing | Scrambles HTTP URL paths, headers, cookies, and bodies with symmetric session keys (`AES-GCM`, `ChaCha20`) |
| **2. Integrity (Tamper Detection)** | Attackers modifying HTML, JS, or amounts in transit | Attaches Message Authentication Codes (**AEAD / MAC tags**); any 1-bit modification causes instant rejection |
| **3. Server Authentication (Identity)** | Imposter servers (MITM spoofing) | Server presents a signed **X.509 certificate** matching the domain name, verified by the browser against trusted Certificate Authorities |

---

## 4. What HTTPS Hides vs. What Is Still Visible on the Wire

A common misconception is that HTTPS hides *everything*:

| Hidden (Encrypted Inside TLS) | Still Visible to Network / ISP |
|---|---|
| Full URL path (`/api/orders?id=5`) | Source & destination **IP addresses** and **port (`443`)** |
| HTTP Method (`GET`, `POST`), Headers, `Cookie`, `Authorization` | Target **Domain name** via **DNS query** & **SNI** *(unless encrypted DNS / ECH is used)* |
| Full request and response **JSON / HTML bodies** | Approximate payload **byte size** and **timing** |

*(Tip: Because query parameters like `?token=abc` ARE encrypted inside HTTPS once connected, TLS hides them from network sniffers — though tokens still shouldn't go in URLs because browser history and server access logs record URLs in plaintext!)*

---

## 5. Symmetric vs. Asymmetric Cryptography in TLS (Why Both Are Used)
- **Asymmetric (Public/Private Key) crypto** (`RSA`, `ECDSA`, `ECDHE`) is used during the **TLS handshake** to prove server identity and agree on a shared secret over an untrusted network.
- **Symmetric crypto** (`AES-256-GCM`, `ChaCha20-Poly1305`) uses that shared session key to encrypt the actual HTTP data stream — because symmetric encryption is **1,000x faster** than asymmetric math!

## Common mistakes
- Thinking HTTPS hides the domain name you visit from your Wi-Fi router or ISP (standard DNS and SNI reveal the hostname `booknest.com`, while the path `/secret` is hidden).
- Saying "we only need HTTPS on the login page" — if an HTTP page carries session cookies or renders scripts over cleartext, attackers can hijack the session or tamper with the login form before submission!
- Referring to modern encryption as SSL 3.0 / TLS 1.0 (only **TLS 1.2** and **TLS 1.3** should be enabled in production).

## Practical exercise
1. Compare an HTTP vs HTTPS connection diagram showing where `GET /books?q=python`, `Authorization`, and `booknest.com` are visible or encrypted.
2. Explain in two sentences why TLS switches to **symmetric** encryption after using **asymmetric** cryptography during the handshake.

## Knowledge check
1. What are the three core security guarantees provided by TLS?
2. Which older protocol did TLS replace?
3. What TCP port does HTTPS use by default?
4. Is the URL path (`/admin/users`) visible to a public Wi-Fi sniffer over HTTPS? What about the domain name?
5. Why shouldn't a website serve its home page over HTTP and only switch to HTTPS on `/login`?

## Quick revision
- **HTTPS** = HTTP inside a **TLS** tunnel (default port `443`, modern versions **TLS 1.2 / 1.3**).
- TLS guarantees **Confidentiality** (encryption), **Integrity** (tamper detection), and **Authentication** (identity verification).
- URL paths, headers, cookies, and bodies are encrypted; destination IP and hostname (via DNS/SNI) remain visible on the network.
