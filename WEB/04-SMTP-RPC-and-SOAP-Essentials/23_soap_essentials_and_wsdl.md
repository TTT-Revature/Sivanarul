# 23. SOAP Essentials — XML Envelope, Header, Body, Fault, and WSDL Contracts

## Learning objectives
- Understand what **SOAP (Simple Object Access Protocol)** is and where it is still used today (banking, healthcare, enterprise ERP).
- Read the exact XML structure of a SOAP message: **`Envelope`**, **`Header`**, **`Body`**, and **`Fault`**.
- Explain how a **WSDL** document defines an enterprise SOAP service contract.

---

## 1. What Is SOAP?
**SOAP (Simple Object Access Protocol)** is a formal, strongly typed messaging protocol based strictly on **XML**, usually transmitted over HTTP/HTTPS `POST` (though it can also run over SMTP or JMS).

While modern web startups prefer REST+JSON or gRPC, **SOAP remains widespread** in banks, payment networks, airlines, healthcare (`HL7`), and government gateways because of its strict XML contracts, mature security extensions (**WS-Security**), and formal compliance guarantees.

---

## 2. Anatomy of a SOAP XML Message

Every SOAP message is an XML document containing up to four standard elements:

```text
+--------------------------------------------------+
| soap:Envelope (Root wrapper + XML namespaces)    |
|  +--------------------------------------------+  |
|  | soap:Header (Optional: Auth, TxnID, Routing)|  |
|  +--------------------------------------------+  |
|  +--------------------------------------------+  |
|  | soap:Body (Required: Operation + Data)     |  |
|  |   +--------------------------------------+ |  |
|  |   | soap:Fault (Only if an error occurs) | |  |
|  |   +--------------------------------------+ |  |
|  +--------------------------------------------+  |
+--------------------------------------------------+
```

### Example SOAP Request (Check Book Price)
```http
POST /ws/bookstore HTTP/1.1
Host: soap.booknest.com
Content-Type: text/xml; charset=utf-8
SOAPAction: "http://booknest.com/GetBookPrice"

<?xml version="1.0" encoding="utf-8"?>
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
                  xmlns:bk="http://booknest.com/schema">
  <soapenv:Header>
    <bk:AuthToken>secret-partner-token</bk:AuthToken>
  </soapenv:Header>
  <soapenv:Body>
    <bk:GetBookPriceRequest>
      <bk:Code>T01</bk:Code>
    </bk:GetBookPriceRequest>
  </soapenv:Body>
</soapenv:Envelope>
```

### Example SOAP Success Response
```xml
<?xml version="1.0" encoding="utf-8"?>
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"
                  xmlns:bk="http://booknest.com/schema">
  <soapenv:Body>
    <bk:GetBookPriceResponse>
      <bk:Code>T01</bk:Code>
      <bk:Title>Python Programming</bk:Title>
      <bk:Price>550.00</bk:Price>
    </bk:GetBookPriceResponse>
  </soapenv:Body>
</soapenv:Envelope>
```

### Example SOAP Fault (Standard Error Representation)
When an error happens in SOAP, the response returns a **`<Fault>`** block inside `<Body>` (often paired with HTTP `500` in SOAP 1.1/1.2):

```xml
<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/">
  <soapenv:Body>
    <soapenv:Fault>
      <faultcode>soapenv:Client</faultcode>
      <faultstring>Book code 'Z99' does not exist.</faultstring>
      <detail>
        <ErrorCode>BOOK_NOT_FOUND</ErrorCode>
      </detail>
    </soapenv:Fault>
  </soapenv:Body>
</soapenv:Envelope>
```

---

## 3. WSDL (Web Services Description Language)
How does a client know what operations a SOAP server offers, what XML tags to send, and what tags come back?
Through a machine-readable XML file called a **WSDL** (usually fetched at `?wsdl`, e.g., `https://soap.booknest.com/ws/bookstore?wsdl`).

A WSDL acts like an **OpenAPI/Swagger or `.proto` contract for SOAP**, describing:
1. **`types` (XSD):** Exact XML data types (`string`, `decimal`, `int`, required elements).
2. **`message`:** Input and output payloads (`GetBookPriceRequest`, `GetBookPriceResponse`).
3. **`portType` / `interface`:** Available operations (functions).
4. **`binding`:** Transport protocol (`HTTP`) and encoding rules (`SOAP`).
5. **`service`:** The exact endpoint URL where requests are sent.

Developers import a `.wsdl` file into Java, C#/.NET, Python (`zeep`), or **SoapUI** to auto-generate client code directly!

## Common mistakes
- Sending SOAP XML with `Content-Type: application/json` instead of `text/xml` (SOAP 1.1) or `application/soap+xml` (SOAP 1.2).
- Mixing up XML namespaces (`xmlns:soapenv`, `xmlns:bk`), causing schema validation rejections.
- Expecting SOAP to use HTTP `GET`/`PUT`/`DELETE` verbs — SOAP almost always sends `HTTP POST` even for read-only lookups like `GetBookPrice`!

## Practical exercise
1. Identify the four core structural elements of a SOAP XML message and explain which one is optional.
2. Modify the `GetBookPriceRequest` XML above to include a `<bk:Currency>INR</bk:Currency>` field.
3. Explain what a developer gains by downloading `?wsdl` from a legacy banking API.

## Knowledge check
1. What data format does SOAP strictly require?
2. Which SOAP element holds authentication tokens or tracing metadata separately from the main operation data?
3. How does SOAP report errors inside an XML reply?
4. What does **WSDL** stand for, and what does it describe?
5. Why does SOAP usually use `HTTP POST` for every operation rather than `GET`?

## Quick revision
- **SOAP** exchanges formal **XML** messages structured as `Envelope` → optional `Header` + required `Body` (containing data or `Fault`).
- **WSDL** provides the formal XML/XSD contract describing operations, types, and endpoint URLs.
- Common in enterprise, banking, and legacy B2B integrations needing WS-Security and strict XSD contracts.
