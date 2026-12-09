# 02. URLs, Domains, DNS Resolution, IP Addresses, Ports, and Hosting

## Learning objectives
- Read and dissect every component of a **URL**.
- Explain how **domains**, **DNS resolution**, **IP addresses**, and **ports** direct network traffic to the right server process.
- Understand what **web hosting** actually provides.

---

## 1. Anatomy of a URL
A **URL (Uniform Resource Locator)** is the complete web address of a resource:

```text
https://api.booknest.com:8443/v1/books?category=Database&limit=10#reviews
\___/   \______________/\____/\_______/\__________________________/\_______/
scheme       host        port   path          query string          fragment
```

| Part | Example | Meaning |
|---|---|---|
| **Scheme / Protocol** | `https` | How to talk to the server (`http`, `https`, `ws`, `ftp`) |
| **Host / Domain** | `api.booknest.com` | Human-readable name (or raw IP like `127.0.0.1`) |
| **Port** | `:8443` | Specific service endpoint on the machine (optional; defaults: `80` for HTTP, `443` for HTTPS) |
| **Path** | `/v1/books` | Specific resource or route on the server |
| **Query String** | `?category=Database&limit=10` | Key-value filters/parameters sent to the server |
| **Fragment** | `#reviews` | Client-side anchor handled **only by the browser** (never sent to the server in HTTP!) |

---

## 2. IP Addresses and Ports

### IP Addresses (Finding the right machine)
Computers on a network identify each other using **IP addresses**, not names:
- **IPv4:** Four numbers `0–255` separated by dots, e.g., `142.250.190.78`. Special loopback address **`127.0.0.1`** (`localhost`) always means *"this same computer"*.
- **IPv6:** 128-bit hexadecimal address for modern scale, e.g., `2001:0db8:85a3::8a2e:0370:7334` (`::1` is IPv6 localhost).

### Ports (Finding the right program on that machine)
One server machine can run many programs simultaneously (a web server, a PostgreSQL database, a MongoDB server, an SSH daemon). A **port** (`0` to `65535`) tells the OS *which* process should receive the incoming packet:

| Service | Default Port |
|---|---|
| HTTP | `80` |
| HTTPS | `443` |
| PostgreSQL | `5432` |
| MongoDB | `27017` |
| FastAPI / Python dev server | `8000` / `5000` |

**Analogy:** **IP address** = apartment building street address. **Port** = specific apartment number inside the building.

---

## 3. Domains and DNS Resolution

Humans remember `google.com` or `booknest.com`, while routers need IP addresses like `93.184.216.34`.
**DNS (Domain Name System)** acts as the Internet's distributed phonebook translating domain names to IP addresses.

### Domain hierarchy (right to left)
- `.` → Root
- `.com` → Top-Level Domain (**TLD**)
- `booknest.com` → Second-level domain
- `api.booknest.com` → Subdomain

### How DNS resolution works step by step
```mermaid
flowchart LR
    Br["Browser"] -->|"1. Check browser & OS cache"| Rec["ISP / Public Resolver (e.g., 8.8.8.8)"]
    Rec -->|"2. Ask Root DNS Server"| TLD["3. Ask .com TLD Server"]
    TLD -->|"4. Ask Authoritative DNS Server"| Ans["5. Return IP (A / AAAA record) + TTL"]
```

### Common DNS record types
- **`A` record:** Maps domain → IPv4 address (`93.184.216.34`).
- **`AAAA` record:** Maps domain → IPv6 address.
- **`CNAME` record:** Alias pointing one domain name to another (`www.booknest.com` → `booknest.com`).
- **`MX` record:** Identifies mail servers handling email for the domain.
- **`TXT` record:** Stores text verification (SPF/DKIM email auth, domain ownership).

Test DNS locally in PowerShell / Terminal:
```powershell
nslookup example.com
```

---

## 4. Web Hosting Concepts
**Hosting** simply means renting a reliable machine (with power, fast network, and a public static IP address) that runs 24/7 so anyone can reach your website or API:
- **Static hosting:** Serves HTML, CSS, JS, and images directly via CDN (GitHub Pages, Netlify, Cloudflare Pages).
- **Backend / Cloud hosting:** Runs Python/Node/Java processes and databases (AWS EC2, Render, Railway, Cloud Run, Docker containers).
- **`localhost` vs Hosted:** During development, your server runs on `127.0.0.1:8000` (reachable only on your machine). Deploying to a host binds it to a public IP + domain name so external users can connect.

## Common mistakes
- Assuming the `#fragment` part of a URL is sent to the backend server in HTTP requests (only the browser uses `#section`).
- Confusing DNS (resolving name → IP) with HTTP (transferring web data after finding the IP).
- Trying to access another developer's `http://localhost:8000` from your own laptop (`localhost` always refers to *your own* computer!).
- Forgetting that two servers on the same machine cannot bind to the same port at the same time.

## Practical exercise
1. Break down `https://docs.python.org:443/3/library/json.html?highlight=loads#json.loads` into scheme, host, port, path, query string, and fragment.
2. Run `nslookup github.com` and identify the returned IPv4/IPv6 addresses.
3. Explain why `http://127.0.0.1:5432` and `http://127.0.0.1:8000` can run simultaneously on one machine.

## Knowledge check
1. Which part of a URL specifies the protocol, and which part specifies the server program?
2. What is `127.0.0.1` (`localhost`)?
3. What job does DNS perform before a browser can connect to a website?
4. What is the difference between a DNS `A` record and a `CNAME` record?
5. Why don't you normally type `:443` in `https://github.com`?

## Quick revision
- **URL** = `scheme://host:port/path?query#fragment`.
- **IP address** locates the server; **Port** locates the service/process on that server (`80` HTTP, `443` HTTPS).
- **DNS** translates domain names into IP addresses via cached lookups and authoritative records (`A`, `AAAA`, `CNAME`, `MX`).
