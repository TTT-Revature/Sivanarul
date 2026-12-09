# 24. Lab — Send Email Through an SMTP Sandbox, Inspect RPC & SOAP Requests, and Compare with REST

## Learning objectives
- Send a test transactional email safely using Python `smtplib` against a local **SMTP sandbox** (never spamming real inboxes!).
- Inspect raw **JSON-RPC** and **SOAP** requests with `curl`.
- Compare **REST**, **RPC (JSON-RPC / gRPC)**, **SOAP**, and **SMTP** to pick the right tool for each job.

---

## Part 1: Send Email Through a Local Python SMTP Sandbox

### Step 1: Start a local SMTP debug server (Terminal 1)
Instead of touching a real mail server, run Python's built-in debugging SMTP receiver (`aiosmtpd` if installed, or a 10-line local `asyncio` / socket catcher — or test against **Mailtrap / Mailpit / MailHog** sandbox!).

If `aiosmtpd` is installed:
```bash
python -m aiosmtpd -n -l localhost:1025
```
*(Or use **Mailtrap** / **MailHog** sandbox credentials from `.env`!)*

### Step 2: Send an email with Python `smtplib` (Terminal 2)
```python
import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["Subject"] = "BookNest Order #4001 Confirmation"
msg["From"] = "orders@booknest.com"
msg["To"] = "arun@example.com"
msg.set_content("Thank you for ordering Python Programming (Qty: 1, Total: Rs.450).")

with smtplib.SMTP("localhost", 1025) as server:
    # For real/cloud sandboxes like Mailtrap on port 587:
    # server.starttls()
    # server.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS"))
    server.send_message(msg)

print("Email sent to sandbox!")
```

Look at Terminal 1 — you will see the exact `MAIL FROM`, `RCPT TO`, and `DATA` headers printed in raw SMTP format!

---

## Part 2: Inspect a JSON-RPC 2.0 Request & Response

Send a JSON-RPC call using `curl` against a demo endpoint (for instance, `https://httpbin.org/post` to inspect the outgoing request payload and headers cleanly):

```bash
curl -i -X POST https://httpbin.org/post \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "inventory.checkStock",
    "params": { "code": "T01", "qty": 2 },
    "id": 1
  }'
```

Notice:
- HTTP method is **`POST`**, even though `checkStock` is only reading data.
- The **action name** lives inside the JSON body (`"method": "inventory.checkStock"`), NOT in the URL path!

---

## Part 3: Inspect a SOAP XML Request

Send a SOAP 1.1 XML envelope using `curl`:

```bash
curl -i -X POST https://httpbin.org/post \
  -H "Content-Type: text/xml; charset=utf-8" \
  -H 'SOAPAction: "http://booknest.com/GetBookPrice"' \
  -d '<?xml version="1.0" encoding="utf-8"?>
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/" xmlns:bk="http://booknest.com/schema">
  <soapenv:Body>
    <bk:GetBookPriceRequest>
      <bk:Code>T01</bk:Code>
    </bk:GetBookPriceRequest>
  </soapenv:Body>
</soapenv:Envelope>'
```

Notice the **verbosity** vs JSON-RPC and REST:
- `Content-Type: text/xml` + `SOAPAction` header.
- XML `<Envelope>` + `<Body>` wrappers around `<Code>T01</Code>`.

---

## Part 4: Choosing the Right Protocol (REST vs. RPC vs. SOAP vs. SMTP)

| Criteria | **REST (HTTP + JSON)** | **gRPC / JSON-RPC** | **SOAP (XML)** | **SMTP** |
|---|---|---|---|---|
| **Primary model** | **Resources** (`/books`, `/orders`) + HTTP verbs | **Actions / Procedures** (`PlaceOrder`, `CheckStock`) | **Formal XML Messages** + `<Fault>` | **Store-and-Forward Email** |
| **Payload format** | JSON | Protobuf (binary, gRPC) or JSON | XML only | MIME Text / HTML + Attachments |
| **Contract** | OpenAPI (optional/recommended) | `.proto` IDL (strict, gRPC) | **WSDL + XSD** (very strict) | RFC 5321/5322 email format |
| **Browser support** | Native (`fetch`) | Needs gRPC-Web proxy (gRPC); native for JSON-RPC | Clunky in JS browsers | Not browser-direct (backend submits) |
| **Best use cases** | Public APIs, web/mobile backends, CRUD resources | High-speed **internal microservices**, streaming, IDE/AI tools | Legacy **banking, insurance, ERP, govt** integrations | Receipts, OTPs, password resets, async alerts |

---

## Lab Questions to Answer
1. Compare the byte size and readability of the `GetBookPrice` call in **REST** (`GET /books/T01`), **JSON-RPC**, and **SOAP XML**.
2. Which protocol is designed for **asynchronous store-and-forward human email**, rather than immediate synchronous API responses?
3. When two internal Python and Go microservices talk 10,000 times per second, why would engineers pick **gRPC** over **SOAP** or **REST**?
4. When building a public developer API for web and mobile apps, why is **REST + JSON** usually chosen over **gRPC** and **SOAP**?

## Quick revision
- Always test email delivery against a **sandbox** (`Mailtrap`, `MailHog`, or `aiosmtpd`) — never blast test emails to real addresses!
- **REST** = public web & resource CRUD; **gRPC** = fast internal microservices & streaming; **SOAP** = enterprise/legacy XML contracts; **SMTP** = email delivery.
