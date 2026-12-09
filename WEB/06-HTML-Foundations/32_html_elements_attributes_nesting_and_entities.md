# 32. HTML Elements, Attributes, Nesting, Comments, and Character References

## Learning objectives
- Understand the anatomy of **HTML elements** (standard vs. **void elements**).
- Use global, specific, and boolean **attributes** properly.
- Write clean, properly **nested** markup, safe **comments**, and **character references (HTML entities)**.

---

## 1. Anatomy of an HTML Element

Most HTML elements consist of an opening tag, attributes, inner content, and a closing tag:

```text
<a href="books.html" class="nav-link">Browse Books</a>
 \_________________________________/ \__________/ \__/
      Opening Tag + Attributes         Content    Closing Tag
```

### Void Elements (Empty / Self-Closing Elements)
Certain HTML elements **cannot wrap inner content** and therefore have **no closing tag**:

| Void Element | Purpose | Example |
|---|---|---|
| `<img>` | Displays an image | `<img src="logo.png" alt="BookNest logo">` |
| `<meta>` | Page metadata inside `<head>` | `<meta charset="UTF-8">` |
| `<link>` | Links stylesheets or icons | `<link rel="stylesheet" href="styles.css">` |
| `<br>` | Line break inside addresses/poems | `12 Main Street<br>Chennai 600001` |
| `<hr>` | Thematic horizontal break | `<hr>` |
| `<input>` | Form input control | `<input type="email" required>` |

*(Note: In HTML5, writing `<meta ...>` or `<meta ... />` are both parsed cleanly, though `<p></p>` is NOT a void element — never write `<p />` or `<script src="app.js" />`!)*

---

## 2. HTML Attributes
Attributes live inside the **opening tag** as `name="value"` pairs to configure behavior or identify elements:

### Common Global Attributes (Usable on any element)
- **`id`**: Unique identifier on the entire page (`id="pricing"` — must NOT repeat on two elements!).
- **`class`**: Reusable space-separated CSS/JS styling hooks (`class="btn btn-primary"`).
- **`title`**: Short advisory tooltip shown on mouse hover (not reliable for touch/keyboard users!).
- **`hidden`**: Hides the element from display and screen readers.
- **`data-*`**: Custom application metadata (`data-book-id="T01"`).

### Boolean Attributes
Presence = `true`; absence = `false` (writing `disabled="false"` is STILL `true` in HTML because the attribute itself is present!):
```html
<button type="submit" disabled>Out of Stock</button>
<input type="text" name="title" required />
```

---

## 3. Proper Nesting (LIFO Rule)
Tags must close in the **exact reverse order** they were opened (Last-In, First-Out):

```html
<!-- ✅ Correct nesting -->
<p>Learn <strong>Python and <em>MongoDB</em></strong> step by step.</p>

<!-- ❌ Broken overlapping tags -->
<p>Learn <strong>Python and <em>MongoDB</strong></em> step by step.</p>
```

### Structural nesting rules to avoid bugs
1. Never put block elements (`<div>`, `<p>`, `<h2>`, `<ul>`) inside a `<p>` tag — the browser automatically closes `<p>` prematurely!
2. Never nest an interactive link `<a>` inside another `<a>` or `<button>`.
3. Always quote attribute values with double quotes (`class="card active"`), especially when values contain spaces.

---

## 4. HTML Comments (`<!-- ... -->`)
Comments leave notes for developers and are ignored by rendering:

```html
<!-- Main storefront navigation -->
<nav>...</nav>
```

**Critical security warning:** Anyone can press **Ctrl+U (View Source)** or open DevTools to read HTML comments!
- **Never** write passwords, database hostnames, API keys, or embarrassing client notes inside HTML comments.
- Also avoid putting `--` inside comment text (like `<!-- don't do -- this -->`).

---

## 5. Character References (HTML Entities)
What if you want to display `<p>` or `&` as literal text on a programming tutorial page instead of HTML parsing it as a tag? Use **character references (HTML entities)**:

| Character | Entity Name | Why Escaped |
|---|---|---|
| `<` | `&lt;` | Prevents browser from starting an HTML tag |
| `>` | `&gt;` | Closes angle bracket safely in prose |
| `&` | `&amp;` | Prevents browser from interpreting `&` as an entity start |
| `"` | `&quot;` | Safely puts quotes inside double-quoted attributes |
| Non-breaking space | `&nbsp;` | Keeps two words together on one line (e.g., `Rs.&nbsp;450`) |
| `©` | `&copy;` | Copyright symbol (`&copy; 2026 BookNest`) |
| `—` | `&mdash;` | Typographic em-dash |

Example displaying raw HTML syntax safely on screen:
```html
<p>Use <code>&lt;h1&gt;</code> for the main page heading &amp; keep hierarchy clean.</p>
```

## Common mistakes
- Writing self-closing `<script src="app.js" />` or `<div />` — HTML5 ignores the trailing slash on non-void elements, swallowing everything underneath into the unclosed `<script>` or `<div>`!
- Writing `disabled="false"` expecting the button to be enabled (remove `disabled` completely instead).
- Reusing the same `id="card"` on multiple cards instead of `class="card"`.
- Putting unescaped `<` or `&` inside tutorial code examples (`<script>` executes instead of displaying as text!).

## Practical exercise
1. Fix all mistakes in this broken snippet:
   ```html
   <div id="box"><p><b>Hello</div></b></p>
   <script src="app.js" />
   <button disabled="false">Buy</button>
   ```
2. Write an HTML paragraph that displays the literal text `2 < 5 & 10 > 3` using HTML character references.

## Knowledge check
1. Name four **void elements** in HTML5.
2. Why does `<script src="app.js" />` break an HTML page?
3. What happens if you write `<input type="text" required="false">`?
4. Why should developer secrets never appear inside `<!-- ... -->` comments?
5. What HTML entities render `<`, `>`, and `&` safely as text?

## Quick revision
- Standard elements wrap content (`<tag>...</tag>`); **void elements** (`<img>`, `<meta>`, `<link>`, `<br>`, `<hr>`, `<input>`) have no closing tag.
- Close nested tags in strict **LIFO** order and keep `id` unique per page.
- Escape `<`, `>`, `&` with `&lt;`, `&gt;`, `&amp;` and keep secrets out of `<!-- comments -->`.
