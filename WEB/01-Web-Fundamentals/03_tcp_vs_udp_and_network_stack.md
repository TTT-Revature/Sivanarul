# 03. TCP vs UDP and Where HTTP, SMTP, and RPC Fit in the Network Stack

## Learning objectives
- Understand the layered **TCP/IP network model**.
- Compare **TCP** (reliable, ordered streams) vs **UDP** (fast, lightweight datagrams).
- Place **HTTP/1.1, HTTP/2, HTTP/3, SMTP, and RPC** at their exact layers in the network stack.

---

## 1. The TCP/IP Network Stack
Network communication is organized into layers so applications don't have to worry about cables or Wi-Fi signals:

```text
+-------------------------------------------------------------------+
| 4. APPLICATION LAYER  |  HTTP/HTTPS, SMTP, DNS, gRPC, SOAP, SSH   |
+-------------------------------------------------------------------+
| 3. TRANSPORT LAYER    |  TCP (reliable stream) | UDP (fast dgram) |
+-------------------------------------------------------------------+
| 2. INTERNET LAYER     |  IP (IPv4 / IPv6 routing across networks) |
+-------------------------------------------------------------------+
| 1. LINK LAYER         |  Ethernet, Wi-Fi, fiber hardware frames   |
+-------------------------------------------------------------------+
```

Each layer wraps the layer above it with its own header (encapsulation):
`[Ethernet Header | IP Header | TCP Header | HTTP Request Payload]`

---

## 2. TCP (Transmission Control Protocol)
TCP creates a **reliable, ordered, connection-oriented** byte stream between client and server.

### How TCP guarantees reliability
1. **3-Way Handshake** before sending application data:
   - Client → Server: **`SYN`** ("Can we connect?")
   - Server → Client: **`SYN-ACK`** ("Yes, ready!")
   - Client → Server: **`ACK`** ("Connected!")
2. **Sequence numbers & ordering:** Reassembles packets in exact original order even if they arrive out of order over different Internet routes.
3. **Acknowledgments & Retransmission:** If a packet drops, TCP detects the missing acknowledgment and resends it automatically.
4. **Flow & congestion control:** Prevents fast senders from overwhelming slow receivers or congested routers.

### Trade-off
Because of the 3-way handshake and retransmission checks, TCP adds slight latency — **zero data loss**, slightly higher overhead.

---

## 3. UDP (User Datagram Protocol)
UDP is a **connectionless, best-effort** protocol that sends independent packets (**datagrams**) directly without handshakes or retransmission guarantees.

### Characteristics of UDP
- **No handshake:** Starts sending data immediately (lower latency).
- **No ordering or retry guarantees:** If a packet drops, UDP moves on rather than pausing everything to retransmit.
- **Minimal header:** 8 bytes vs TCP's 20+ bytes.

### When is UDP preferred?
- **Live video/audio calls & gaming:** Waiting 500 ms to retransmit a dropped audio frame ruins a live call — skipping the stale frame and playing the latest audio is better.
- **DNS lookups:** Short single-packet question/answer exchanges.
- **QUIC / HTTP/3:** Modern HTTP/3 builds its own fast, encrypted reliability layer directly on top of **UDP** (via **QUIC**) to avoid TCP's head-of-line blocking!

---

## 4. TCP vs. UDP Comparison

| Feature | TCP | UDP |
|---|---|---|
| **Connection setup** | 3-way handshake (`SYN`, `SYN-ACK`, `ACK`) | Connectionless (none) |
| **Delivery guarantee** | Reliable (retransmits lost packets) | Best-effort (packets may drop) |
| **Ordering** | Strictly ordered byte stream | No ordering guarantee |
| **Speed / Latency** | Moderate overhead | Very fast, minimal latency |
| **Typical protocols** | HTTP/1.1, HTTP/2, SMTP, gRPC, FTP, SSH | DNS queries, WebRTC, VoIP, Gaming, **HTTP/3 (QUIC)** |

---

## 5. Where HTTP, SMTP, and RPC Fit

All three — **HTTP**, **SMTP**, and **RPC** — live at the **Application Layer** (`Layer 4`), sitting on top of Transport (`TCP` or `UDP`):

| Protocol | Application Use Case | Underlying Transport |
|---|---|---|
| **HTTP/1.1 & HTTP/2** | Web pages, REST APIs, JSON, files | **TCP** (with TLS for HTTPS) |
| **HTTP/3** | Modern low-latency web pages & APIs | **UDP** (via QUIC with built-in TLS 1.3) |
| **SMTP** | Sending and relaying emails between servers | **TCP** (ports `25`, `587`, `465`) |
| **JSON-RPC / gRPC** | Calling functions/methods on remote backend services | Usually **TCP** (gRPC runs over HTTP/2 over TCP) |
| **SOAP** | Formal enterprise XML web services | Usually **HTTP over TCP** |

```mermaid
flowchart BT
    IP["Internet Layer: IP Routing"] --> TCP["Transport: TCP"]
    IP --> UDP["Transport: UDP"]
    TCP --> HTTP12["HTTP/1.1 & HTTP/2 (REST, SOAP, gRPC)"]
    TCP --> SMTP["SMTP (Email Delivery)"]
    UDP --> QUIC["QUIC -> HTTP/3"]
    UDP --> DNS["DNS Queries"]
```

## Common mistakes
- Thinking HTTP and TCP are competitors (HTTP is an Application protocol *carried by* TCP, or UDP in HTTP/3).
- Believing UDP "never works reliably" — modern protocols like **QUIC (HTTP/3)** implement smart stream reliability on top of UDP!
- Forgetting why TCP head-of-line blocking hurts HTTP/2 on lossy mobile networks (one dropped TCP packet stalls all multiplexed HTTP/2 streams until retransmitted).

## Practical exercise
1. Draw the 4 TCP/IP layers and trace an HTTPS API call from `curl` down to Wi-Fi and back.
2. Explain why a live Zoom call prefers UDP, whereas downloading a Python `.whl` package or sending an email over SMTP requires TCP.
3. Explain why **HTTP/3** switched from TCP to **UDP + QUIC**.

## Knowledge check
1. Name the three messages exchanged in a TCP 3-way handshake.
2. Which transport protocol guarantees ordered, loss-free delivery?
3. What layer do HTTP, SMTP, and gRPC all belong to?
4. Why doesn't VoIP audio streaming pause to retransmit every dropped UDP packet?
5. What transport protocol powers HTTP/3?

## Quick revision
- **TCP/IP stack:** Link → Internet (`IP`) → Transport (`TCP`/`UDP`) → Application (`HTTP`, `SMTP`, `RPC`).
- **TCP:** Reliable, ordered, handshake-based (HTTP/1.1, HTTP/2, SMTP, gRPC).
- **UDP:** Fast, connectionless datagrams (DNS, streaming, and QUIC/HTTP/3).
