# 21. RPC Essentials — Remote Procedures, Client Stubs, Serialization, and Contracts

## Learning objectives
- Understand what **RPC (Remote Procedure Call)** is and how it differs from resource-oriented REST.
- Trace the role of **client stubs**, **server skeletons**, and **serialization/deserialization**.
- Understand **request/response contracts** and distributed failure modes.

---

## 1. What Is RPC?
**RPC (Remote Procedure Call)** is an architectural style where a program calls a **function or procedure on another computer over the network** so it feels similar to calling a local function:

```python
# Local function call
total = calculate_order_total(items=[{"code": "T01", "qty": 2}])

# RPC call (looks like a function call, actually crosses the network!)
response = billing_client.CalculateOrderTotal(items=[{"code": "T01", "qty": 2}])
```

Unlike REST (which models **nouns/resources** like `/books`, `/orders` using HTTP verbs `GET`, `POST`, `DELETE`), RPC models **verbs/actions** (`CreateOrder`, `CancelInvoice`, `GetUserBalance`).

---

## 2. How RPC Works Under the Hood (Stubs & Serialization)

You never write raw socket bytes in business logic. RPC frameworks generate helper wrappers called **stubs**:

```mermaid
flowchart LR
    App["Client App"] -->|"1. Calls stub method"| CStub["Client Stub (Serializes args)"]
    CStub -->|"2. Network payload (JSON / Protobuf)"| SStub["Server Skeleton (Deserializes)"]
    SStub -->|"3. Invokes real code"| Impl["Server Procedure Implementation"]
    Impl -->|"4. Return / Error"| SStub
    SStub -->|"5. Serialized response"| CStub
    CStub -->|"6. Returns object / raises error"| App
```

### Step-by-step lifecycle
1. **Client calls stub:** Client invokes `book_stub.GetBook(code="T01")`.
2. **Serialization (Marshalling):** Client stub packs the procedure name and arguments into bytes (**JSON** or binary **Protobuf**).
3. **Network transport:** Sends bytes over TCP / HTTP/2 to the server's listening port.
4. **Deserialization (Unmarshalling):** Server skeleton unpacks the bytes back into native arguments (`code="T01"`).
5. **Execution:** Server executes the actual `get_book("T01")` logic.
6. **Reply:** Return value (or structured error) is serialized, sent back, and unpacked by the client stub.

---

## 3. Request / Response Contracts (IDL)
Because two separate teams (or two different languages, like Python calling Go) talk via RPC, both sides agree on a strict **service contract** — often written in an **Interface Definition Language (IDL)** such as `.proto` for gRPC:
- Exact **procedure names** (`PlaceOrder`, `CheckStock`).
- Exact **parameter types** (`string code`, `int32 qty`).
- Exact **return types** and **error structures**.

From this single contract file, code generators automatically produce matching **client stubs** and **server skeletons** in Python, Go, Java, and TypeScript — preventing typos and payload drift!

---

## 4. Why RPC Is NOT Identical to Local Calls (Network Reality)
A famous engineering pitfall is pretending a network RPC call has zero cost like a local Python function:

| Local Function Call | Remote Procedure Call (RPC) |
|---|---|
| Nanoseconds | Milliseconds to seconds (1,000,000x slower!) |
| Memory pointers work | Must serialize/copy all data over the wire |
| Fails only on bugs/exceptions | Can fail due to **timeouts**, **packet drops**, **server restarts**, or **partial execution** |

Therefore, every production RPC call **must** configure:
- **Timeouts / Deadlines:** Never let a caller hang forever waiting for a slow service.
- **Retries + Idempotency:** Handle transient network blips safely without double-charging!

## Common mistakes
- Putting RPC calls inside tight `for` loops (1,000 calls × 5 ms = 5 seconds wasted!) instead of designing batch RPC methods (`GetBooksBatch`).
- Calling remote services without setting a timeout/deadline.
- Exchanging untyped, undocumented dictionaries without a clear request/response contract.

## Practical exercise
1. Sketch the 6 steps between client code calling `inventory.CheckStock("T01")` and receiving `available: true` back over the network.
2. Contrast how you would express "cancel an order" and "deduct book stock" in **RPC style** (action names) vs **REST style** (resources + HTTP methods).
3. List two failure cases that can happen in an RPC call that never happen in a local function call.

## Knowledge check
1. How does RPC's mental model ("actions/verbs") differ from REST ("resources/nouns")?
2. What do **serialization** and **deserialization** mean in RPC?
3. What job does the **client stub** perform?
4. What is an **IDL (Interface Definition Language)** used for?
5. Why must every RPC call specify a timeout/deadline?

## Quick revision
- **RPC** invokes functions on remote servers through generated **client stubs** and **server skeletons**.
- Data crosses the wire via **serialization** (JSON or binary Protobuf) governed by explicit **contracts**.
- Unlike local calls, RPC incurs network latency and partial failures — always set **timeouts** and design for safe retries.
