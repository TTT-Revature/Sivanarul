# 14. TLS Handshake Concepts, Certificates, Certificate Authorities, and Trust Chains

## Learning objectives
- Trace how a **TLS 1.3 handshake** establishes encrypted communication.
- Understand what fields live inside an **X.509 digital certificate**.
- Explain how **Certificate Authorities (CAs)** and **trust chains** (Root → Intermediate → Leaf) prove a website's identity.

---

## 1. What Is an X.509 Digital Certificate?
Anyone can generate a public/private key pair and claim *"I am `google.com`"*. A **digital certificate** is like a government passport proving a public key genuinely belongs to a specific domain.

Key fields inside a server certificate:
- **Subject / SAN (Subject Alternative Name):** Exact domain(s) covered (e.g., `booknest.com`, `*.booknest.com`).
- **Public Key:** Server's public key used during handshake verification.
- **Issuer:** Name of the Certificate Authority that signed this certificate.
- **Validity Period:** `Not Before` and `Not After` expiration dates.
- **Digital Signature:** Cryptographic signature created by the issuing CA's private key.

---

## 2. Certificate Authorities (CAs) and Trust Chains
Why does your browser trust a certificate issued to `github.com`?

Your operating system and browser ship pre-installed with a curated list of ~100–150 deeply audited **Root Certificate Authorities (Root CAs)** (such as DigiCert, Let's Encrypt ISRG Root, Sectigo, Google Trust Services).

To keep Root CA private keys offline and ultra-safe, CAs sign **Intermediate CAs**, which in turn sign individual website **Leaf Certificates**:

```mermaid
flowchart TD
    Root["Root CA (Pre-installed in OS / Browser Trust Store)"] -->|"Signs"| Inter["Intermediate CA (e.g., Let's Encrypt R10)"]
    Inter -->|"Signs"| Leaf["Leaf Certificate (e.g., *.booknest.com)"]
```

### How the browser verifies trust
1. Server sends its **Leaf certificate** + **Intermediate certificate(s)**.
2. Browser verifies the Leaf's signature using the Intermediate's public key.
3. Browser verifies the Intermediate's signature using a trusted **Root CA** already stored locally on your machine.
4. Browser confirms:
   - The current date is between `Not Before` and `Not After` (not expired).
   - The requested hostname matches a domain in **SAN** (`Subject Alternative Name`).
   - The certificate has not been revoked.

If **any** step fails (expired date, wrong domain, missing intermediate, or unknown self-signed CA), Chrome shows **`NET::ERR_CERT_...`** ("Your connection is not private")!

---

## 3. The TLS Handshake (TLS 1.3 Overview)

Before sending a single byte of HTTP data, client and server complete the **TLS handshake** right after TCP `SYN / SYN-ACK / ACK`.

In **TLS 1.3** (the fastest, safest version), this takes **only 1 network round trip (1-RTT)**:

```text
CLIENT (Browser)                                   SERVER (booknest.com)
   |                                                          |
   |--- 1. ClientHello -------------------------------------->|
   |    (Supported TLS 1.3 ciphers + Key Share + SNI host)    |
   |                                                          |
   |<-- 2. ServerHello + EncryptedExtensions -----------------|
   |    (Chosen cipher + Server Key Share                     |
   |     + Certificate Chain + CertificateVerify Signature    |
   |     + Finished MAC)                                      |
   |                                                          |
   |  [Browser verifies CA trust chain & computes shared key] |
   |                                                          |
   |--- 3. Finished + First Encrypted HTTP Request ---------->|
   |       (e.g., GET /books HTTP/2)                          |
```

### Key ideas inside those steps
- **SNI (Server Name Indication):** Sent in `ClientHello` so one server IP hosting 50 websites knows *which* certificate (`booknest.com` vs `other.com`) to send back!
- **Forward Secrecy (`ECDHE`):** Modern TLS 1.3 generates **ephemeral** (temporary per-session) key shares rather than encrypting a secret with the certificate's static key. Even if an attacker steals the server's private key years later, they **cannot decrypt** recorded past traffic!
- **`CertificateVerify` signature:** Server signs a transcript hash using its private key, proving it actually possesses the private key matching the certificate (not just replaying a public cert copied from elsewhere!).

## Common mistakes
- Deploying a server with **only the Leaf certificate** and forgetting to send the **Intermediate CA** (`fullchain.pem`) — desktop browsers sometimes work via cached intermediates while `curl`, Python, and mobile devices fail with `unable to verify the first certificate`!
- Using a **self-signed certificate** in production (works for local dev if manually trusted, fails for every external user because no Root CA signed it).
- Thinking `Common Name (CN)` alone works in modern browsers — Chrome strictly checks **SAN (Subject Alternative Name)**!

## Practical exercise
1. Run `openssl s_client -connect github.com:443 -showcerts` (or inspect `https://github.com` in browser padlock → Certificate) and identify:
   - Leaf domain (`SAN`)
   - Intermediate issuer
   - Root CA
   - Validity dates (`Not Before` / `Not After`)
2. Explain what happens if a server private key leaks tomorrow under **Forward Secrecy (`ECDHE`)** vs older non-forward-secret RSA key exchange.

## Knowledge check
1. Where does a browser get its list of trusted Root CAs?
2. Why do CAs sign Intermediate certificates instead of signing every website directly with the Root CA?
3. What does **SAN** stand for in an X.509 certificate, and why is it checked?
4. What problem does **SNI** solve during `ClientHello`?
5. Why is **Forward Secrecy** important for recorded network traffic?

## Quick revision
- **Certificate** binds a domain name (**SAN**) to a public key, signed along a **Root → Intermediate → Leaf** trust chain.
- **TLS 1.3** completes cipher negotiation, key exchange (`ECDHE` with Forward Secrecy), and certificate verification in **1 round trip**.
- Always serve the full certificate chain (Leaf + Intermediate) on web servers.
