# 37. Stylesheet Linking, CSS Rule Syntax, and Separation of Structure from Presentation

## Learning objectives
- Connect CSS cleanly using **external stylesheets** (`<link rel="stylesheet">`) vs. embedded `<style>` and inline `style`.
- Dissect the exact syntax of a **CSS rule** (selector, declaration block, property, value).
- Understand why separating **HTML structure** from **CSS presentation** improves maintainability, caching, and accessibility.

---

## 1. Separation of Structure from Presentation

In modern web engineering:
- **HTML** defines **meaning and structure** (*what* the content is: `<h1>`, `<nav>`, `<article>`, `<table>`).
- **CSS (Cascading Style Sheets)** defines **visual presentation** (*how* it looks: colors, fonts, spacing, responsive grids).

### Why keep them separate?
1. **Maintainability:** Change one `.card` rule in `styles.css` and update 50 pages simultaneously.
2. **Browser caching:** HTML pages update often, while `styles.css` can be cached once (`Cache-Control: max-age=...`) and reused across every page visit!
3. **Device flexibility & accessibility:** The same semantic HTML can render nicely on wide monitors, phones, print views (`@media print`), and screen readers without rewriting HTML markup.

---

## 2. Three Ways to Apply CSS

### 1. External Stylesheet (`<link>`) — ✅ Recommended
Place CSS in a `.css` file and link it inside `<head>` on every page:

```html
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest Academy</title>
  <link rel="stylesheet" href="css/styles.css" />
</head>
```
*(Remember from Module 34: pages inside subfolders like `courses/python.html` link with `../css/styles.css`!)*

### 2. Internal / Embedded `<style>`
Placed inside `<head>` for single-page prototypes or small critical CSS:
```html
<head>
  <style>
    body { font-family: system-ui, sans-serif; }
  </style>
</head>
```

### 3. Inline `style="..."` Attribute — ❌ Avoid for general styling
```html
<p style="color: red; font-size: 18px;">Warning text</p>
```
Inline styles mix presentation into HTML, repeat everywhere, cannot use `:hover` or `@media` queries, and have very high specificity that makes overrides painful. Reserve inline styles only for dynamic JS values (such as progress bar widths or custom CSS variables).

---

## 3. Anatomy of a CSS Rule

```text
  Selector       Declaration Block
  \______/  /-------------------------\
  h1, h2   {
    color: #1e293b;        <-- Declaration (Property: Value;)
    margin-bottom: 1rem;   <-- Semicolon terminates each declaration
  }
```

| Part | Role | Example |
|---|---|---|
| **Selector** | Targets which HTML elements receive these styles | `h1`, `.card`, `#main-nav` |
| **Opening/Closing Braces `{}`** | Encloses all declarations for that selector | `{ ... }` |
| **Property** | Visual attribute to change (always lowercase + hyphens) | `background-color`, `font-size` |
| **Value** | Exact setting for that property | `#2563eb`, `1.25rem`, `bold` |
| **Declaration** | One `property: value;` pair ending in `;` | `color: #0f172a;` |

### CSS Comments & Whitespace
- Comments use `/* ... */` (NOT `//`!).
- Whitespace does not affect CSS execution; always format declarations one per line for readability.
- Unknown properties or invalid values are **silently ignored** by browsers (CSS fails gracefully rather than crashing the page!).

```css
/* Primary course card styling */
.course-card {
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  padding: 1.25rem;
}
```

---

## 4. Linking Multiple Stylesheets
When `<head>` includes multiple `<link>` sheets, later stylesheets can extend or override earlier ones:
```html
<link rel="stylesheet" href="css/reset.css" />
<link rel="stylesheet" href="css/styles.css" />
```

## Common mistakes
- Putting `// single line comment` in `.css` (CSS only supports `/* ... */`; `//` breaks the next rule!).
- Missing the semicolon `;` between declarations — causes both lines to be discarded by the CSS parser.
- Linking CSS inside `<body>` or forgetting `rel="stylesheet"` on `<link>`.
- Using `href="/css/styles.css"` when testing via `file://` instead of a local server (`python -m http.server 8000`).

## Practical exercise
1. Create a folder with `index.html` and `css/styles.css`, link them with `<link rel="stylesheet" href="css/styles.css" />`, and style `body` and `h1`.
2. Intentionally leave out a `;` after a property in `styles.css` and inspect DevTools → **Elements → Styles** to see the yellow warning triangle (**Invalid property value**).
3. Explain why external `.css` files outperform inline `style="..."` attributes for a 10-page website.

## Knowledge check
1. Why is an external stylesheet `<link>` preferred over inline `style` attributes?
2. Which HTML tag connects an external `.css` file, and where should it live?
3. What syntax does CSS use for comments?
4. What happens if a browser encounters an unrecognized CSS property name or syntax error in one declaration?
5. Identify the selector, property, and value in: `p { line-height: 1.6; }`.

## Quick revision
- Separate **HTML structure** from **CSS presentation** using `<link rel="stylesheet" href="...">` in `<head>`.
- A CSS rule = `selector { property: value; }`.
- Use `/* comments */`, end every declaration with `;`, and inspect failed declarations in DevTools Styles.
