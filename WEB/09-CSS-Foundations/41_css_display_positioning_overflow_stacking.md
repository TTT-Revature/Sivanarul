# 41. Display, Normal Flow, Positioning, Overflow, and Stacking Contexts

## Learning objectives
- Understand **Normal Document Flow** (`block`, `inline`, `inline-block`, `none`).
- Compare CSS `position` modes (`static`, `relative`, `absolute`, `fixed`, `sticky`).
- Control clipped or scrollable content with **`overflow`**, and understand **`z-index` and stacking contexts**.

---

## 1. Normal Flow and `display` Values

By default, browsers lay out HTML in **Normal Flow** without CSS layout rules:
- **Block elements** (`<div>`, `<p>`, `<h1>`, `<section>`): start on a **new line**, stretch to fill `100%` available width, and respect `width`, `height`, `margin`, and `padding`.
- **Inline elements** (`<a>`, `<span>`, `<strong>`, `<code>`): flow **side by side** inside text lines; `width`, `height`, and vertical margins (`margin-top`/`bottom`) are **ignored**!

| `display` Value | Flow Behavior | Respects `width`/`height` & vertical `margin`? |
|---|---|---|
| `block` | Breaks onto new line; full width by default | **Yes** |
| `inline` | Sits inline with text; wraps across lines | **No** |
| `inline-block` | Flows side by side like inline, sizes like block! | **Yes** |
| `flex` / `grid` | Turns element into a Flex or Grid container | **Yes** |
| `none` | **Completely removes element** from visual layout & accessibility tree (takes zero space) | N/A |

*(Compare `display: none` vs `visibility: hidden`: `visibility: hidden` keeps the empty space reserved on screen!)*

---

## 2. CSS Positioning (`position`)

| Value | Removed from Normal Flow? | Positioned Relative To... | Typical Use Case |
|---|---|---|---|
| **`static`** *(default)* | No | Normal flow (`top`/`left` ignored) | Standard elements |
| **`relative`** | **No** (original space kept!) | Its **own normal position** (also becomes anchor for `absolute` children!) | Micro-nudges & anchoring badges |
| **`absolute`** | **Yes** (no space reserved) | Nearest **positioned ancestor** (`position` != `static`), else viewport | Top-right `"NEW"` badge on a card |
| **`fixed`** | **Yes** | The **browser viewport** (stays pinned during scroll!) | Sticky top navbar, chat FAB button |
| **`sticky`** | **Hybrid** | Normal flow until scroll hits `top: 0`, then sticks inside parent! | Sticky table header / section heading |

### Classic Card Badge Pattern (`relative` parent + `absolute` child)
```css
.course-card {
  position: relative;   /* Anchor! Without this, .badge flies to page corner! */
  padding: 1.5rem;
}

.badge {
  position: absolute;
  top: 0.75rem;
  right: 0.75rem;
}
```

---

## 3. Handling `overflow`
When content exceeds a container's width or height:

| Property Value | Behavior |
|---|---|
| `overflow: visible;` *(default)* | Content spills outside box borders |
| `overflow: hidden;` | Clips spilling content (no scrollbars; also creates subtle scroll/sticky edge cases!) |
| `overflow: auto;` *(Best for tables/code)* | Adds scrollbars **only when content overflows** |
| `overflow-x: auto;` | Horizontal scroll wrapper around wide tables on small phones! |

---

## 4. `z-index` and Stacking Contexts

`z-index` controls front-to-back paint order (**only works on positioned elements or Flex/Grid children**, NOT `position: static`!):
- Higher `z-index` sits in front of lower `z-index`.

### The Stacking Context Trap!
A **Stacking Context** is an isolated 3D group created by properties such as:
- `position: relative/absolute/fixed` **with a `z-index` value** (e.g., `z-index: 1`)
- `opacity < 1` (e.g., `opacity: 0.99`)
- `transform: translateY(...)` or `filter`

```text
Parent A (position: relative; z-index: 1)
  └── Modal inside A (z-index: 99999)  <-- TRAPPED inside Parent A (level 1)!
Parent B (position: relative; z-index: 2) <-- Still paints IN FRONT of Modal 99999!
```
If `z-index: 9999` refuses to sit above another section, check in DevTools whether a parent element created a lower stacking context!

## Common mistakes
- Putting `top: 10px` or `z-index: 10` on an element with default `position: static` (does nothing!).
- Setting `position: absolute` on a badge without putting `position: relative` on its card parent.
- Putting `overflow: hidden` on an ancestor wrapping a `position: sticky` header (breaks `position: sticky` — use `overflow: clip` instead when clipping visually without breaking sticky!).

## Practical exercise
1. Build a `.card` (`position: relative`) containing an `absolute` `"Featured"` pill in the top-right corner (`top: 12px; right: 12px;`).
2. Wrap a wide data table in `<div class="table-scroll">` with `overflow-x: auto` so narrow screens scroll cleanly instead of overflowing the whole page.
3. Observe in DevTools how adding `transform: scale(1)` or `z-index: 1` on a parent traps a child's `z-index: 999`.

## Knowledge check
1. Why do `width` and `height` fail to change the size of a `<span>` by default?
2. What is the difference between `display: none` and `visibility: hidden`?
3. When you give a child `position: absolute; top: 0; right: 0;`, which element does it position against?
4. Why does `position: sticky` often stop working if a parent uses `overflow: hidden`?
5. Can a child with `z-index: 9999` paint in front of an element outside its parent if the parent itself has `z-index: 1`?

## Quick revision
- Normal flow lays out **block** (vertical) and **inline** (horizontal) elements; `inline-block`, `flex`, and `grid` bridge both.
- Pair `position: relative` (parent) + `position: absolute` (child) for overlays; use `sticky`/`fixed` for pinned navs.
- Use `overflow-x: auto` for wide tables and watch out for nested **stacking contexts** when debugging `z-index`.
