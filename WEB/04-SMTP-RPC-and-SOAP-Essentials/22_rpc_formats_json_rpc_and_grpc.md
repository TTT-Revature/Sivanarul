# 22. RPC Formats — JSON-RPC and gRPC (Protocol Buffers, Unary Calls, and Streaming)

## Learning objectives
- Compare **JSON-RPC** (lightweight text JSON over HTTP/WebSockets) and **gRPC** (high-performance binary **Protocol Buffers** over **HTTP/2**).
- Read a `.proto` service & message definition.
- Understand gRPC's four communication patterns (**unary** and **streaming**).

---

## 1. JSON-RPC (2.0)
**JSON-RPC** is a simple, human-readable RPC protocol encoded entirely in **JSON** (commonly sent via HTTP `POST` or WebSockets).

### Request format
Every JSON-RPC 2.0 request contains four fields: `jsonrpc`, `method`, `params`, and `id`:

```json
{
  "jsonrpc": "2.0",
  "method": "inventory.checkStock",
  "params": { "code": "T01", "quantity": 2 },
  "id": 101
}
```

### Success vs. Error Response
```json
// Success
{
  "jsonrpc": "2.0",
  "result": { "code": "T01", "available": true, "remainingStock": 12 },
  "id": 101
}

// Error
{
  "jsonrpc": "2.0",
  "error": { "code": -32602, "message": "Book code not found" },
  "id": 101
}
```
*(Notice `"id": 101` correlates replies to requests; omitting `"id"` makes it a fire-and-forget **Notification** expecting no reply! Used heavily by LSP code-editor servers, MCP servers, and blockchain nodes.)*

---

## 2. gRPC and Protocol Buffers (Protobuf)
**gRPC** (originally built by Google) is a modern, high-performance RPC framework built on two pillars:
1. **HTTP/2** as transport (binary framing, multiplexing many parallel calls on 1 TCP connection, bidirectional streaming).
2. **Protocol Buffers (Protobuf)** as the IDL contract and compact **binary** serialization format.

### Why Protobuf instead of JSON?
- **3x–10x smaller payloads:** Field names like `"unitPrice"` are NOT repeated in every object — instead, Protobuf sends compact **numeric field tags** (`1`, `2`, `3`) plus packed binary bytes!
- **Much faster serialization:** Computers parse binary Protobuf dramatically faster than parsing JSON strings.
- **Strict strong typing:** Compile-time checks prevent sending a string where an `int32` was expected.

### Example `.proto` contract (`bookstore.proto`)
```protobuf
syntax = "proto3";

package bookstore;

service InventoryService {
  // Unary RPC
  rpc GetBook (BookRequest) returns (BookResponse);

  // Server streaming RPC
  rpc WatchLowStock (LowStockRequest) returns (stream BookResponse);
}

message BookRequest {
  string code = 1;
}

message BookResponse {
  string code = 1;
  string title = 2;
  double price = 3;
  int32 stock = 4;
}

message LowStockRequest {
  int32 threshold = 1;
}
```

*(Field numbers `= 1`, `= 2` identify fields on the wire — once in production, never reuse a deleted field number!)*

---

## 3. gRPC's Four Call Types (Unary & Streaming)

Because gRPC runs over **HTTP/2**, it supports streaming natively without needing separate WebSockets:

| Pattern | Signature | Real-World Example |
|---|---|---|
| **1. Unary RPC** | 1 Request → 1 Response | `GetBook("T01")` → returns book details (like standard HTTP call) |
| **2. Server Streaming** | 1 Request → Stream of Responses | Client subscribes once; server pushes live stock price updates |
| **3. Client Streaming** | Stream of Requests → 1 Response | Sensor/client uploads 1,000 log chunks; server replies with 1 final summary |
| **4. Bidirectional Streaming** | Stream ↔ Stream simultaneously | Live chat, real-time collaborative editing, audio transcription |

---

## 4. JSON-RPC vs. gRPC Comparison

| Feature | JSON-RPC 2.0 | gRPC |
|---|---|---|
| **Wire format** | Human-readable JSON text | Compact binary **Protobuf** |
| **Transport** | HTTP/1.1, HTTP/2, WebSockets, stdio | **HTTP/2** (gRPC-Web proxy needed for direct browser calls) |
| **Contract enforcement** | Optional (JSON Schema / docs) | **Mandatory `.proto` IDL** with code generation |
| **Streaming** | Over WebSockets/stdio manually | Built-in 4 streaming modes |
| **Best suited for** | Lightweight tools, editor LSP/MCP servers, browser-friendly RPC | High-throughput **internal microservices** & polyglot backends |

## Common mistakes
- Expecting browsers to call standard HTTP/2 gRPC endpoints directly with `fetch()` (browser `fetch` doesn't expose raw HTTP/2 trailers — requires **gRPC-Web** or a REST/JSON gateway in front!).
- Reusing or changing existing field numbers (`= 1`, `= 2`) in a `.proto` file in production (breaks binary compatibility with older clients!).
- Using gRPC everywhere even for simple public third-party web APIs where readable JSON + REST/`curl` is far easier for external developers.

## Practical exercise
1. Write a JSON-RPC 2.0 request to call `orders.cancel` with `{"orderNo": 4001}` and write its matching error response.
2. Add a new `PlaceOrder` **unary** RPC method and matching `OrderRequest` / `OrderReply` messages to the `bookstore.proto` example above.
3. Explain why Protobuf payloads are much smaller on the wire than JSON payloads.

## Knowledge check
1. Which four fields appear in a standard JSON-RPC 2.0 request?
2. What two technologies form the foundation of gRPC?
3. Why do Protobuf messages use numbers (`= 1`, `= 2`) after every field name?
4. Name the four RPC call patterns supported by gRPC over HTTP/2.
5. Why is JSON-RPC easier to debug manually in `curl` than gRPC, and when does gRPC win?

## Quick revision
- **JSON-RPC 2.0:** Simple JSON requests (`jsonrpc`, `method`, `params`, `id`) — easy to inspect, ideal for tooling/WebSockets.
- **gRPC:** **HTTP/2 + Protocol Buffers** — tiny binary payloads, generated `.proto` stubs, and 4 unary/streaming modes for fast microservice communication.
