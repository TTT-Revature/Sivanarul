# 01. Internet vs World Wide Web, Client-Server Architecture, and Frontend/Backend Roles

## Learning objectives
- Distinguish clearly between the **Internet** (global physical network) and the **World Wide Web** (application layer running on top of it).
- Understand the **client-server model** and request/response communication.
- Explain what **frontend** and **backend** systems own in modern web applications.

---

## 1. Internet vs. World Wide Web

People often use "Internet" and "Web" interchangeably, but they are completely different layers:

- **The Internet:** A worldwide physical and logical network of interconnected computers, routers, fiber-optic cables, and satellites communicating using shared protocols (**IP**, **TCP**, **UDP**). It carries *all* kinds of traffic: email, video calls, gaming, file transfers, SSH, and web pages.
- **The World Wide Web (WWW):** An information and application service that runs **on top of the Internet** using **HTTP / HTTPS** to exchange web pages, APIs, images, and media identified by **URLs**.

```mermaid
flowchart TD
    Net["The Internet (Cables, Routers, IP, TCP, UDP)"] --> Web["World Wide Web (HTTP / HTTPS, HTML, APIs)"]
    Net --> Mail["Email (SMTP, IMAP)"]
    Net --> Video["Video Calls & Streaming (WebRTC, UDP)"]
    Net --> Remote["Remote Access & Services (SSH, gRPC)"]
```

**Analogy:** The **Internet** is the highway system (roads, bridges, traffic rules). The **World Wide Web** is one fleet of delivery trucks driving on those roads.

---

## 2. Client-Server Architecture

Most web applications follow a **client-server** pattern:

- **Client (Requester):** Initiates communication when the user interacts with an interface (browser, mobile app, `curl`, Postman).
- **Server (Provider):** Listens continuously on a network port, processes incoming requests, applies business rules, talks to databases, and sends back responses.

```text
+-------------------+                              +---------------------+
|      CLIENT       | --- 1. HTTP Request -------> |       SERVER        |
|  (Chrome / App)   |                              |  (Python / FastAPI) |
|                   | <--- 2. HTTP Response ------ |         |           |
+-------------------+                              +---------+-----------+
                                                             |
                                                             v
                                                   +---------------------+
                                                   |  DATABASE / STORAGE |
                                                   | (PostgreSQL / Mongo)|
                                                   +---------------------+
```

### Characteristics of Client-Server systems
1. **Asymmetric roles:** Clients initiate; servers listen and respond.
2. **Many-to-one:** Thousands of clients can talk to the same server simultaneously.
3. **Separation of concerns:** Clients focus on presentation and user experience; servers focus on security, persistence, and shared business logic.

---

## 3. Frontend vs. Backend Roles

| Aspect | Frontend (Client-Side) | Backend (Server-Side) |
|---|---|---|
| **Where it runs** | User's browser or mobile device | Cloud server, container, or data center |
| **Core technologies** | HTML, CSS, JavaScript, TypeScript, React | Python, Java, Node.js, Go, SQL, MongoDB |
| **Main responsibilities** | Layout, styling, interactive UI, client-side input validation, calling APIs | Authentication/authorization, business logic, database reads/writes, integrations (SMTP, payments) |
| **Trust level** | **Untrusted!** Users can inspect, edit, or bypass anything in DevTools | **Trusted boundary** — enforces real security, permissions, and price/stock validation |

### Important security boundary rule
Never trust validation done only on the frontend! For example, even if the frontend form sets `min="1"` on quantity, a user can open DevTools or `curl` and send `quantity: -5`. The **backend** must always validate inputs and permissions.

---

## 4. Real-World Request Flow: BookStore Checkout
1. User clicks **"Place Order"** in the browser (**Frontend**).
2. Frontend JavaScript sends a `POST /orders` JSON request (**Client → Server**).
3. **Backend** verifies the user's token, checks real book prices & stock in the **Database**, deducts inventory, saves the order, and sends an email confirmation.
4. **Backend** returns `201 Created` with order details.
5. **Frontend** renders the order confirmation receipt on screen.

## Common mistakes
- Thinking the Internet *is* Chrome or Google (the browser only accesses the Web, which is one part of the Internet).
- Putting database passwords, admin passwords, or secret API keys in frontend JavaScript (anyone can view frontend source in DevTools).
- Skipping backend validation because "the UI already checks it."

## Practical exercise
1. Open any website (for example, an online bookstore) and list 3 things handled by the **frontend** and 3 things handled by the **backend**.
2. Explain why a mobile app talking to `https://api.example.com/books` uses the **Internet** and **HTTP**, even though it is not showing an HTML page in a browser.

## Knowledge check
1. What is the fundamental difference between the Internet and the World Wide Web?
2. Who initiates communication in a standard client-server architecture?
3. Why must business rules (such as prices and permissions) always be enforced on the backend?
4. Name three non-Web protocols that also run on top of the Internet.
5. What role does a database play relative to the frontend and backend?

## Quick revision
- **Internet** = global network infrastructure (`IP`, `TCP`, `UDP`); **Web** = hypertext & HTTP applications running on top of it.
- **Client** initiates requests; **Server** listens, validates, accesses databases, and responds.
- **Frontend** renders UI in an untrusted environment; **Backend** protects data, secrets, and core logic.
