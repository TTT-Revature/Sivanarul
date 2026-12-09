# 30. Lab — Test a Resource CRUD API with `curl` or Postman (Including Invalid Inputs and Pagination)

## Learning objectives
- Run a tiny local Python REST API server (stdlib only — zero extra packages required!).
- Test full **CRUD** (`GET`, `POST`, `PATCH`, `DELETE`) using **`curl`** or **Postman**.
- Verify **input validation errors (`400`, `422`, `409`, `404`)**, **sorting**, and **pagination**.

---

## Step 1: Save & Run This Self-Contained Mock BookStore REST API (`server.py`)
Create a temporary folder `lab-rest-api/` and save `server.py`:

```python
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BOOKS = [
    {"code": "T01", "title": "Python Programming", "category": "Programming", "price": 550.0, "stock": 12},
    {"code": "T02", "title": "Clean Code", "category": "Programming", "price": 680.0, "stock": 8},
    {"code": "D01", "title": "Database Systems", "category": "Database", "price": 500.0, "stock": 14},
    {"code": "D02", "title": "MongoDB Guide", "category": "Database", "price": 620.0, "stock": 10},
    {"code": "F01", "title": "The Alchemist", "category": "Fiction", "price": 299.0, "stock": 25},
]
ALLOWED_CATEGORIES = {"Programming", "Database", "Fiction", "Poetry", "Reference"}


class BookStoreHandler(BaseHTTPRequestHandler):
    def send_json(self, status, payload, extra_headers=None):
        body = json.dumps(payload).encode("utf-8") if payload is not None else b""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        if body:
            self.wfile.write(body)

    def read_json_body(self):
        length = int(self.headers.get("Content-Length", 0))
        if length == 0:
            return None, "Empty request body."
        try:
            return json.loads(self.rfile.read(length).decode("utf-8")), None
        except json.JSONDecodeError:
            return None, "Malformed JSON payload."

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/v1/books":
            qs = parse_qs(parsed.query)
            items = list(BOOKS)
            if "category" in qs:
                cat = qs["category"][0]
                items = [b for b in items if b["category"] == cat]
            if qs.get("sort", [""])[0] == "-price":
                items.sort(key=lambda b: b["price"], reverse=True)
            try:
                page = max(1, int(qs.get("page", ["1"])[0]))
                limit = int(qs.get("limit", ["2"])[0])
                if not 1 <= limit <= 50:
                    raise ValueError()
            except ValueError:
                return self.send_json(400, {"error": {"code": "BAD_QUERY", "message": "Invalid page or limit (1..50)."}})

            start = (page - 1) * limit
            sliced = items[start : start + limit]
            return self.send_json(200, {
                "data": sliced,
                "pagination": {"page": page, "limit": limit, "totalItems": len(items)}
            })

        if parsed.path.startswith("/v1/books/"):
            code = parsed.path.split("/")[-1].upper()
            book = next((b for b in BOOKS if b["code"] == code), None)
            if not book:
                return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": f"Book '{code}' not found."}})
            return self.send_json(200, book)

        self.send_json(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})

    def do_POST(self):
        if urlparse(self.path).path != "/v1/books":
            return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})
        data, err = self.read_json_body()
        if err:
            return self.send_json(400, {"error": {"code": "BAD_REQUEST", "message": err}})

        errors = []
        code = str(data.get("code", "")).strip().upper()
        title = str(data.get("title", "")).strip()
        category = data.get("category")
        price = data.get("price")
        stock = data.get("stock", 0)

        if not code:
            errors.append({"field": "code", "issue": "Required"})
        if not title:
            errors.append({"field": "title", "issue": "Required"})
        if category not in ALLOWED_CATEGORIES:
            errors.append({"field": "category", "issue": "Unsupported category"})
        if not isinstance(price, (int, float)) or price <= 0:
            errors.append({"field": "price", "issue": "Must be > 0"})
        if not isinstance(stock, int) or stock < 0:
            errors.append({"field": "stock", "issue": "Must be integer >= 0"})
        if errors:
            return self.send_json(422, {"error": {"code": "VALIDATION_ERROR", "details": errors}})

        if any(b["code"] == code for b in BOOKS):
            return self.send_json(409, {"error": {"code": "CONFLICT", "message": f"Book '{code}' already exists."}})

        book = {"code": code, "title": title, "category": category, "price": float(price), "stock": stock}
        BOOKS.append(book)
        self.send_json(201, book, extra_headers={"Location": f"/v1/books/{code}"})

    def do_PATCH(self):
        parsed = urlparse(self.path)
        if not parsed.path.startswith("/v1/books/"):
            return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})
        code = parsed.path.split("/")[-1].upper()
        book = next((b for b in BOOKS if b["code"] == code), None)
        if not book:
            return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": f"Book '{code}' not found."}})
        data, err = self.read_json_body()
        if err:
            return self.send_json(400, {"error": {"code": "BAD_REQUEST", "message": err}})
        if "price" in data:
            if not isinstance(data["price"], (int, float)) or data["price"] <= 0:
                return self.send_json(422, {"error": {"code": "VALIDATION_ERROR", "message": "price must be > 0"}})
            book["price"] = float(data["price"])
        if "stock" in data:
            if not isinstance(data["stock"], int) or data["stock"] < 0:
                return self.send_json(422, {"error": {"code": "VALIDATION_ERROR", "message": "stock must be >= 0"}})
            book["stock"] = data["stock"]
        self.send_json(200, book)

    def do_DELETE(self):
        parsed = urlparse(self.path)
        if not parsed.path.startswith("/v1/books/"):
            return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": "Route not found."}})
        code = parsed.path.split("/")[-1].upper()
        idx = next((i for i, b in enumerate(BOOKS) if b["code"] == code), None)
        if idx is None:
            return self.send_json(404, {"error": {"code": "NOT_FOUND", "message": f"Book '{code}' not found."}})
        BOOKS.pop(idx)
        self.send_json(204, None)


if __name__ == "__main__":
    print("BookStore REST API running on http://127.0.0.1:8000 ...")
    HTTPServer(("127.0.0.1", 8000), BookStoreHandler).serve_forever()
```

Start the server in Terminal 1:
```bash
python server.py
```

---

## Step 2: Run the CRUD + Validation Test Suite (`curl` or Postman)

Open Terminal 2 (or import the same URLs into **Postman**) and run each request one by one:

### 1. List with Pagination & Filtering (`200 OK`)
```bash
# Page 1 (2 items per page)
curl -i "http://127.0.0.1:8000/v1/books?page=1&limit=2"

# Page 2 sorted by price descending
curl -i "http://127.0.0.1:8000/v1/books?sort=-price&page=2&limit=2"

# Filter by category
curl -i "http://127.0.0.1:8000/v1/books?category=Database"
```

### 2. Test Invalid Pagination Bounds (`400 Bad Request`)
```bash
curl -i "http://127.0.0.1:8000/v1/books?limit=5000"
```

### 3. Get Single Book & Missing Book (`200 OK` vs `404 Not Found`)
```bash
curl -i http://127.0.0.1:8000/v1/books/T01
curl -i http://127.0.0.1:8000/v1/books/NOPE
```

### 4. Create Book (`201 Created` + `Location` Header)
```bash
curl -i -X POST http://127.0.0.1:8000/v1/books \
  -H "Content-Type: application/json" \
  -d '{"code":"R09","title":"REST API Design","category":"Programming","price":599,"stock":15}'
```

### 5. Test Validation & Duplicate Errors (`400`, `422`, `409`)
```bash
# Malformed JSON -> 400 Bad Request
curl -i -X POST http://127.0.0.1:8000/v1/books \
  -H "Content-Type: application/json" \
  -d '{"code":"X01"'

# Invalid fields (negative price, bad category) -> 422 Unprocessable Content
curl -i -X POST http://127.0.0.1:8000/v1/books \
  -H "Content-Type: application/json" \
  -d '{"code":"X01","title":"","category":"Cooking","price":-50,"stock":-1}'

# Duplicate code -> 409 Conflict
curl -i -X POST http://127.0.0.1:8000/v1/books \
  -H "Content-Type: application/json" \
  -d '{"code":"T01","title":"Duplicate","category":"Programming","price":400,"stock":1}'
```

### 6. Partial Update with `PATCH` (`200 OK`)
```bash
curl -i -X PATCH http://127.0.0.1:8000/v1/books/R09 \
  -H "Content-Type: application/json" \
  -d '{"price":499}'
```

### 7. Delete Book & Verify Idempotency (`204 No Content`, then `404 Not Found`)
```bash
curl -i -X DELETE http://127.0.0.1:8000/v1/books/R09
curl -i -X DELETE http://127.0.0.1:8000/v1/books/R09
```

*(Note on PowerShell: In Windows PowerShell 5.1, `curl` is an alias for `Invoke-WebRequest` — use **`curl.exe`** explicitly in PowerShell so the standard `-i`, `-X`, `-H`, `-d` flags work identically!)*

---

## Lab Questions to Answer
1. What status code and `Location` header did `POST /v1/books` return on success?
2. Which three distinct error status codes (`400`, `422`, `409`) did Step 5 trigger, and why was each chosen?
3. What happened on the 1st vs 2nd `DELETE /v1/books/R09`, and how does that relate to **idempotency**?
4. How does the response JSON wrapper (`{"data": [...], "pagination": {...}}`) make pagination clean for frontend apps?

## Quick revision
- Test every REST endpoint for **happy paths (`200`, `201`, `204`)** AND **failure paths (`400`, `404`, `409`, `422`)**.
- Use **`curl.exe`** on Windows PowerShell when running standard `curl` commands.
- Always cap pagination limits (`1..50`) and return consistent JSON error objects.
