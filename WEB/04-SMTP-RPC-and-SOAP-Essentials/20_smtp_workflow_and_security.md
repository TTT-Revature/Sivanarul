# 20. SMTP Workflow and Security — `EHLO`, `MAIL FROM`, `RCPT TO`, `DATA`, TLS, and Backend Credentials

## Learning objectives
- Trace the exact command-and-response dialogue of an **SMTP session** (`EHLO`, `STARTTLS`, `AUTH`, `MAIL FROM`, `RCPT TO`, `DATA`).
- Understand envelope addresses vs message headers (`From:` / `To:`).
- Manage **TLS** and **backend SMTP credentials** securely using environment variables.

---

## 1. The Interactive SMTP Dialogue
SMTP is a line-oriented text protocol over TCP where the **server speaks with 3-digit status codes** (`220`, `250`, `354`, `550`) and the **client sends commands**:

```text
S: 220 smtp.booknest.com ESMTP ready
C: EHLO app.booknest.com
S: 250-smtp.booknest.com Hello
S: 250-SIZE 35882577
S: 250-STARTTLS
S: 250 AUTH LOGIN PLAIN

C: STARTTLS
S: 220 2.0.0 Ready to start TLS
   [--- Connection upgrades to encrypted TLS tunnel! ---]

C: EHLO app.booknest.com
C: AUTH LOGIN <base64-credentials>
S: 235 2.7.0 Authentication successful

C: MAIL FROM:<orders@booknest.com>
S: 250 2.1.0 OK

C: RCPT TO:<arun@example.com>
S: 250 2.1.5 OK

C: DATA
S: 354 End data with <CR><LF>.<CR><LF>
C: From: BookNest <orders@booknest.com>
C: To: Arun <arun@example.com>
C: Subject: Order #4001 Confirmation
C: MIME-Version: 1.0
C: Content-Type: text/plain; charset="utf-8"
C:
C: Thank you for ordering Python Programming! Total: Rs.570.00
C: .
S: 250 2.0.0 OK queued as 9F4A21

C: QUIT
S: 221 2.0.0 Bye
```

---

## 2. Understanding Each SMTP Command

| Command | Purpose |
|---|---|
| **`EHLO <domain>`** | Extended Hello: introduces client and asks server which features it supports (`STARTTLS`, `AUTH`, max `SIZE`) |
| **`STARTTLS`** | Upgrades a plain TCP connection on port `587` into an encrypted TLS session **before** sending passwords or email text |
| **`AUTH PLAIN` / `AUTH LOGIN`** | Sends backend username & password/API key to prove permission to send |
| **`MAIL FROM:<...>`** | **Envelope sender** (return-path where bounce errors go) |
| **`RCPT TO:<...>`** | **Envelope recipient** (can issue multiple `RCPT TO` commands for CC/BCC!) |
| **`DATA`** | Starts the actual email message headers + blank line + body, terminated by a lone `.` on its own line |
| **`QUIT`** | Cleanly closes the SMTP session |

### Envelope (`MAIL FROM` / `RCPT TO`) vs. Headers (`From:` / `To:`)
- **`MAIL FROM` & `RCPT TO`** are written on the **outside envelope** (used by mail servers for routing and bounces; **BCC** recipients appear in `RCPT TO` without appearing in the `To:` header!).
- **`From:` & `To:`** inside `DATA` are the **letter headers** displayed inside the user's email inbox.

---

## 3. Common SMTP Reply Codes

| Code Class | Examples | Meaning |
|---|---|---|
| **`2xx`** | `220` Ready, `235` Auth OK, `250` Accepted | Success |
| **`3xx`** | `354` Start mail input | Waiting for next step (`DATA` body) |
| **`4xx`** | `421` Service unavailable, `451` Temporary failure | **Transient failure** — MTA should retry later |
| **`5xx`** | `535` Bad credentials, `550` Mailbox not found / rejected | **Permanent failure** — do not retry blindly |

---

## 4. Security Best Practices for Backend Email Sending

1. **Always enforce TLS:** Never send `AUTH` credentials over unencrypted TCP! Use **`smtplib.SMTP_SSL`** (port `465`) or **`smtplib.SMTP` + `.starttls()`** (port `587`), validating server certificates.
2. **Store credentials in `.env` (never hardcode in code!):**
   ```env
   SMTP_HOST=sandbox.smtp.mailtrap.io
   SMTP_PORT=587
   SMTP_USER=your_sandbox_user
   SMTP_PASS=your_sandbox_secret
   ```
3. **Use App Passwords or Dedicated API Keys** (SendGrid, Amazon SES, Postmark, Mailgun) rather than personal email passwords.
4. **Sanitize user input in email headers:** Never paste raw user input directly into `Subject:` or `To:` without stripping `\r` / `\n` (prevents **SMTP Header Injection**!).
5. **Send emails asynchronously:** Queue emails in a background worker rather than blocking an HTTP checkout request waiting on SMTP round-trips.

## Common mistakes
- Calling `server.login(...)` in Python `smtplib` *before* calling `server.starttls()` (leaks password in cleartext or gets rejected!).
- Forgetting to re-issue `EHLO` after `STARTTLS` (Python's `smtplib.starttls()` handles this for you automatically!).
- Hardcoding SMTP passwords in GitHub repositories instead of reading from `.env`.
- Retrying `550 User unknown` permanent bounces in a loop (damages your domain's sender reputation!).

## Practical exercise
1. Identify which SMTP command triggers TLS encryption and which three commands form the actual envelope + message body.
2. Explain how `BCC` works using the difference between `RCPT TO` and the `To:` header inside `DATA`.
3. Write a `.env` configuration snippet showing the 4 variables a backend needs to connect safely to an SMTP MSA.

## Knowledge check
1. Why is `EHLO` used instead of the legacy `HELO` command?
2. Must `STARTTLS` happen *before* or *after* `AUTH LOGIN`? Why?
3. What terminates the `DATA` message block in SMTP?
4. What is the difference between a `451` and a `550` SMTP reply code?
5. Why should sending transactional emails happen asynchronously outside the HTTP checkout critical path?

## Quick revision
- SMTP flow: `220` → `EHLO` → `STARTTLS` → `EHLO` → `AUTH` → `MAIL FROM` → `RCPT TO` → `DATA` (ends with `.`) → `QUIT`.
- Always encrypt with **TLS (`587`/`465`)** and load credentials strictly from **`.env`** or secrets managers.
- `4xx` codes = retryable temporary errors; `5xx` codes = permanent failures.
