# 35. Ordered, Unordered, and Description Lists; Accessible Data Tables

## Learning objectives
- Choose accurately between **unordered (`<ul>`)**, **ordered (`<ol>`)**, and **description (`<dl>`)** lists and nest sublists validly.
- Structure **accessible HTML data tables** using `<caption>`, `<thead>`, `<tbody>`, `<tfoot>`, `<th>`, and **`scope`**.
- Avoid misusing `<table>` for visual page layout.

---

## 1. The Three HTML List Types

### A. Unordered List (`<ul>`)
Used when bullet order does **not** change meaning (features, shopping lists, navigation menus):

```html
<ul>
  <li>Python &amp; OOP</li>
  <li>SQL &amp; Relational Design</li>
  <li>MongoDB Aggregation</li>
</ul>
```

### B. Ordered List (`<ol>`)
Used when sequence, ranking, or step numbers matter:

```html
<ol>
  <li>Install Python 3.12+</li>
  <li>Create a virtual environment</li>
  <li>Run your first script</li>
</ol>
```
Useful attributes: `start="4"` (start counting at 4), `reversed` (countdown), `type="1" | "A" | "a" | "I"`.

### C. Nesting Lists Correctly
A nested sublist **MUST live inside an `<li>`**, never as a direct child of `<ul>` or `<ol>`!

```html
<!-- ✅ Valid nesting -->
<ul>
  <li>Backend Modules
    <ul>
      <li>REST APIs</li>
      <li>SMTP &amp; gRPC</li>
    </ul>
  </li>
  <li>Databases</li>
</ul>

<!-- ❌ Invalid HTML (ul cannot directly contain another ul!) -->
<ul>
  <li>Backend Modules</li>
  <ul><li>REST APIs</li></ul>
</ul>
```

### D. Description List (`<dl>`, `<dt>`, `<dd>`)
Used for **term + definition** or **key + value** pairs (glossaries, course metadata, FAQs):

```html
<dl>
  <dt>Course Duration</dt>
  <dd>8 Weeks (Full-Time)</dd>

  <dt>Prerequisites</dt>
  <dd>Basic computer literacy</dd>
  <dd>Willingness to write code daily</dd>
</dl>
```
*(One `<dt>` term can have multiple `<dd>` descriptions, and multiple `<dt>` terms can share a `<dd>`.)*

---

## 2. Accessible Data Tables (`<table>`)

**Rule #1:** Use `<table>` **strictly for tabular 2D data** (schedules, price comparisons, sales reports) — **never** to build page layouts (use CSS Grid/Flexbox for layout!).

### Key accessibility tags & attributes
| Tag / Attribute | Role |
|---|---|
| **`<caption>`** | First child inside `<table>`; acts as the table's title/heading for screen readers |
| **`<thead>`, `<tbody>`, `<tfoot>`** | Logically separates header rows, body data, and footer totals |
| **`<tr>`** | Table Row |
| **`<th>`** | Table Header cell (bold + centered by default, announces column/row header to screen readers!) |
| **`<td>`** | Table Data cell |
| **`scope="col"` / `scope="row"`** | Explicitly binds a `<th>` header to its column (`col`) or row (`row`) |

### Example: Accessible Course Schedule Table
```html
<table>
  <caption>BookNest Academy — Weekly Live Schedule</caption>
  <thead>
    <tr>
      <th scope="col">Module</th>
      <th scope="col">Topic</th>
      <th scope="col">Duration</th>
      <th scope="col">Fee (INR)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Day 01–03</th>
      <td>Python &amp; OOP</td>
      <td>18 Hours</td>
      <td>4,500</td>
    </tr>
    <tr>
      <th scope="row">Day 08</th>
      <td>Relational SQL</td>
      <td>6 Hours</td>
      <td>2,000</td>
    </tr>
    <tr>
      <th scope="row">Day 09–11</th>
      <td>MongoDB &amp; Aggregation</td>
      <td>12 Hours</td>
      <td>3,500</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row" colspan="2">Total Program</th>
      <td>36 Hours</td>
      <td>10,000</td>
    </tr>
  </tfoot>
</table>
```

### Why `<caption>` and `scope` matter
Without `<th>` + `scope`, a blind user navigating cell `(Row 2, Column 3)` just hears `"6 Hours"` with no idea which module or column it belongs to! With `<th scope="col">` and `<th scope="row">`, the screen reader announces: **`"Day 08, Duration: 6 Hours"`**.

*(Notice `colspan="2"` in `<tfoot>` merges two horizontal cells; `rowspan="2"` merges vertical cells — use sparingly to keep tables easy to navigate.)*

## Common mistakes
- Putting a nested `<ul>` directly inside `<ul>` instead of inside an `<li>`.
- Using `<td><b>Header</b></td>` instead of `<th scope="col">Header</th>` (visually looks bold, completely loses semantic table headers!).
- Omitting `<caption>` on complex tables.
- Using `<table>` instead of CSS Flexbox/Grid to position navbars and sidebars.

## Practical exercise
1. Create a `<dl>` glossary defining 3 web terms (`DNS`, `HTTP`, `CORS`).
2. Create an ordered recipe/setup list `<ol>` where step 2 contains a nested `<ul>` of two sub-items properly inside `<li>`.
3. Build an accessible 3-column × 4-row book price comparison `<table>` containing `<caption>`, `<thead>`, `<tbody>`, `<th scope="col">`, and `<th scope="row">`.

## Knowledge check
1. When should you choose `<ol>` over `<ul>`?
2. Which three tags make up an HTML description list?
3. Where must a nested `<ul>` be placed inside a parent list?
4. Why is `<th scope="col">` far better than `<td><strong>` for table headers?
5. What element provides the accessible title for an HTML `<table>`?

## Quick revision
- Lists: **`<ul>`** (unordered), **`<ol>`** (ordered steps), **`<dl>`** (`<dt>`/`<dd>` key-value definitions); always nest sublists inside `<li>`.
- Tables: **`<table>` → `<caption>` → `<thead>`/`<tbody>`/`<tfoot>` → `<tr>` → `<th scope="col|row">` & `<td>`**.
- Never use tables for page layout.
