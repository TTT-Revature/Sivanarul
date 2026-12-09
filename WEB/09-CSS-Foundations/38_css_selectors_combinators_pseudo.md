# 38. CSS Selectors, Combinators, Attribute Selectors, Pseudo-Classes, and Pseudo-Elements

## Learning objectives
- Target elements accurately using **type**, **class**, **ID**, and **universal** selectors.
- Select elements by DOM relationships with **combinators** (` `, `>`, `+`, `~`).
- Use **attribute selectors**, **pseudo-classes (`:hover`, `:focus-visible`, `:nth-child`)**, and **pseudo-elements (`::before`, `::after`)**.

---

## 1. Basic Selectors

| Selector | Syntax | Targets | Best Practice |
|---|---|---|---|
| **Universal** | `*` | Every element on the page | Use sparingly (e.g., `box-sizing` reset) |
| **Type / Element** | `h1`, `p`, `a` | All elements of that HTML tag | Good for base defaults |
| **Class** *(Preferred)* | `.course-card` | Elements with `class="course-card"` | Primary reusable styling hook |
| **ID** | `#main-content` | Single unique element with `id="main-content"` | Use mainly for anchor targets/JS; avoid in CSS for lower specificity |
| **Grouping** | `h1, h2, h3` | Multiple selectors sharing identical rules | Prevents duplicating CSS declarations |

---

## 2. Combinators (Targeting by Relationship)

| Combinator | Syntax | Meaning | Example |
|---|---|---|---|
| **Descendant** | `A B` (space) | Any `B` nested *anywhere* inside `A` | `nav a { text-decoration: none; }` |
| **Child** | `A > B` | Only **direct** children `B` of `A` | `.menu > li { display: inline-block; }` |
| **Next-sibling** | `A + B` | Immediately following sibling `B` right after `A` | `h2 + p { margin-top: 0.25rem; }` |
| **Subsequent-sibling** | `A ~ B` | Any following sibling `B` sharing the same parent after `A` | `h2 ~ p { color: #334155; }` |

---

## 3. Attribute Selectors
Match elements based on their HTML attributes and values — great for inputs, external links, and status tags:

| Pattern | Meaning | Example |
|---|---|---|
| `[disabled]` | Has attribute `disabled` | `button[disabled] { opacity: 0.5; }` |
| `[type="email"]` | Exact attribute match | `input[type="email"] { border-color: #2563eb; }` |
| `[href^="https://"]` | Attribute **starts with** | `a[href^="https://"]::after { content: " ↗"; }` |
| `[href$=".pdf"]` | Attribute **ends with** | `a[href$=".pdf"] { font-weight: 600; }` |
| `[class*="btn-"]` | Attribute **contains substring** | `[data-status*="warn"] { color: #b45309; }` |

---

## 4. Pseudo-Classes (`:` — Element State & Position)
A **pseudo-class** uses a **single colon `:`** to style an element based on **user interaction**, **form state**, or **structural position**:

### Interactive & Form States
- `:hover` — pointer moves over element.
- `:focus-visible` — element receives keyboard focus (`Tab`) — crucial for accessibility!
- `:active` — mouse button / key is currently pressed.
- `:disabled`, `:checked`, `:invalid`, `:required`.

```css
.btn:hover {
  background-color: #1d4ed8;
}
.btn:focus-visible {
  outline: 3px solid #f59e0b;
  outline-offset: 2px;
}
```

### Structural & Logical Pseudo-Classes
- `:first-child`, `:last-child`
- `:nth-child(even)` / `:nth-child(odd)` / `:nth-child(3n)` (zebra-striping tables!)
- `:not(.featured)` (negation: match everything *except* `.featured`)
- `:is(h1, h2, h3)` (clean selector grouping without duplicating long prefixes!)
- `:has(...)` (parent selector — e.g., `.card:has(img)` styles a card only if it contains an image!)

```css
tbody tr:nth-child(even) {
  background-color: #f8fafc;
}
nav a:not([aria-current="page"]) {
  opacity: 0.85;
}
```

---

## 5. Pseudo-Elements (`::` — Virtual Parts of an Element)
A **pseudo-element** uses a **double colon `::`** to style a specific sub-part of an element or insert decorative generated content:

| Pseudo-Element | What It Targets |
|---|---|
| `::before` | Creates a virtual first child inside the element (requires `content: "..."`) |
| `::after` | Creates a virtual last child inside the element (requires `content: "..."`) |
| `::first-line` / `::first-letter` | First line or drop-cap letter of a paragraph |
| `::placeholder` | Placeholder hint text inside `<input>` / `<textarea>` |
| `::selection` | Highlighted text when a user drags their mouse across text |

```css
/* Decorative badge before required labels (visual only; avoid critical text in ::before) */
.badge::before {
  content: "• ";
  color: #2563eb;
}
```

*(Rule: Never place critical text or accessible content solely inside `::before` / `::after`, because some assistive tools and copy-paste ignore generated CSS content!)*

## Common mistakes
- Writing `.card.featured` (element with BOTH classes) when you meant `.card .featured` (`.featured` *inside* `.card`).
- Confusing `:hover` (state, single `:`) with `::before` (pseudo-element, double `::`).
- Using `::before` without declaring `content: ""` — the pseudo-element does not render unless `content` is specified!
- Overusing ID selectors (`#header ul li a`) — makes overriding styles messy later.

## Practical exercise
1. Write a selector targeting only `<input>` elements with `type="text"` or `type="email"` inside `.signup-form` without touching checkboxes.
2. Zebra-stripe odd vs. even `<tbody>` rows using `:nth-child(even)`.
3. Append `" (PDF)"` visually after links ending in `.pdf` using an attribute selector and `::after`.

## Knowledge check
1. What is the difference between `ul li` (space) and `ul > li` (`>`)?
2. Which selector targets an `<input>` immediately following a `<label>`?
3. What is the difference between a single-colon pseudo-class (`:`) and a double-colon pseudo-element (`::`)?
4. Why is `:focus-visible` preferred over removing `outline` completely?
5. What property is mandatory for `::before` and `::after` to appear?

## Quick revision
- Prefer **class selectors** (`.card`), **combinators** (`>`, `+`, `~`), and **attribute selectors** (`[href^="https://"]`).
- **`:pseudo-classes`** react to state/position (`:hover`, `:focus-visible`, `:nth-child()`, `:not()`, `:has()`).
- **`::pseudo-elements`** style virtual parts (`::before`, `::after`, `::placeholder`, `::selection`).
