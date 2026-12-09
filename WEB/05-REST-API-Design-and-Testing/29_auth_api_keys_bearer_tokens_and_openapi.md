# 29. Authentication vs. Authorization, API Keys, Bearer Tokens, and OpenAPI Contracts

## Learning objectives
- Clearly distinguish **Authentication (`401`)** from **Authorization (`403`)**.
- Understand how **API Keys** and **Bearer Tokens (JWT / Opaque)** work in HTTP headers.
- Read and understand an **OpenAPI (Swagger)** YAML/JSON API contract.

---

## 1. Authentication vs. Authorization

| Concept | Question Answered | Failure Code | Example |
|---|---|---|---|
| **Authentication (AuthN)** | *"Who are you?"* (Verifying identity) | **`401 Unauthorized`** | Checking password, API key, or signed JWT token |
| **Authorization (AuthZ)** | *"What are you allowed to do?"* (Checking permissions/roles) | **`403 Forbidden`** | Verifying user role (`staff` vs `customer`) or resource ownership (`order.customerId == user.id`) |

*(Remember: Authentication always happens **first**; you cannot check permissions until you know who the caller is!)*

---

## 2. Common HTTP Authentication Methods

### A. API Keys (`X-API-Key` header)
A long random secret key issued per partner application or server script:

```http
GET /v1/books HTTP/1.1
Host: api.booknest.com
X-API-Key: bn_live_9f8a2c4e1b...
```

- **Best for:** Server-to-server integrations, usage tracking, rate limiting, public/partner services.
- **Never:** Put API keys in public frontend React JS or URL query strings (`?apiKey=...`). Store hashed API keys in the database on the backend!

### B. Bearer Tokens (`Authorization: Bearer <token>`)
Used for logged-in users (mobile apps, SPAs, backend services) after `/auth/login` or OAuth2:

```http
POST /v1/orders HTTP/1.1
Host: api.booknest.com
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json
```

Two common token formats:
1. **Opaque token:** Random string looked up in Redis/DB by the server on every request (easy to revoke immediately!).
2. **JWT (JSON Web Token):** Signed token containing three Base64URL parts (`Header.Payload.Signature`) carrying claims like `{"sub": "101", "role": "staff", "exp": 1796700000}`:
   - ⚠️ **Critical JWT rule:** A standard JWT payload is **signed, NOT encrypted!** Anyone can Base64-decode the payload — **never** put passwords or secrets inside a JWT! Only the server's secret/private key prevents tampering with the signature.

---

## 3. OpenAPI (Swagger) Contracts
**OpenAPI** (YAML or JSON) is the industry-standard machine-readable specification for REST APIs — serving the same role for REST that `.proto` serves for gRPC and `WSDL` serves for SOAP!

An OpenAPI contract powers:
- Interactive documentation UI (**Swagger UI** / **ReDoc** — FastAPI generates `/docs` from OpenAPI automatically!).
- Automated client SDK generation and Postman collections.
- Request/response validation and contract testing.

### Minimal OpenAPI 3.1 Example (`openapi.yaml`)
```yaml
openapi: 3.1.0
info:
  title: BookNest Inventory API
  version: 1.0.0
paths:
  /v1/books/{code}:
    get:
      summary: Fetch a book by code
      security:
        - bearerAuth: []
      parameters:
        - name: code
          in: path
          required: true
          schema:
            type: string
            example: T01
      responses:
        "200":
          description: Book found
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/Book"
        "401":
          description: Missing or invalid bearer token
        "404":
          description: Book not found
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
      bearerFormat: JWT
  schemas:
    Book:
      type: object
      required: [code, title, price, stock]
      properties:
        code: { type: string }
        title: { type: string }
        price: { type: number, minimum: 1 }
        stock: { type: integer, minimum: 0 }
```

## Common mistakes
- Putting secret credentials or PII inside a JWT payload assuming Base64 encoding hides it (Base64 is trivial decoding, not encryption!).
- Checking only *authentication* (`is logged in?`) without checking *authorization* (`does Order #4001 actually belong to User #101?` — causes **IDOR / Broken Object Level Authorization** vulnerabilities!).
- Passing API keys or Bearer tokens in URL query params instead of HTTP headers.
- Leaving OpenAPI documentation out of sync with actual backend routes instead of generating or testing against it.

## Practical exercise
1. Explain why checking `if not user:` returns `401`, whereas checking `if user.role != "staff":` returns `403`.
2. Decode the middle payload segment of a sample JWT mentally (or inspect on jwt.io conceptually) and explain what prevents a user from editing `"role": "customer"` to `"role": "staff"`.
3. Add a `POST /v1/books` operation returning `"201"` and `"422"` to the `openapi.yaml` snippet above.

## Knowledge check
1. Which comes first: authentication or authorization?
2. Which HTTP header carries a Bearer JWT token?
3. Can a client modify a JWT's `"role"` claim without invalidating the token? Why or why not?
4. What is **IDOR (Broken Object Level Authorization)**?
5. What benefits does an **OpenAPI** specification provide to frontend and backend teams?

## Quick revision
- **AuthN (`401`)** proves identity; **AuthZ (`403`)** checks permissions & resource ownership.
- Pass secrets via **`Authorization: Bearer ...`** or **`X-API-Key`**, always over **HTTPS**; never put sensitive data inside JWT payloads.
- **OpenAPI** defines endpoints, schemas, error responses, and auth schemes as a single source of truth.
