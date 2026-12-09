# 44. Font Families, Web Fonts, Font Sizing, Line Height, and Text Hierarchy

## Learning objectives
- Build resilient **font stacks** and load **web fonts** cleanly without hurting page speed.
- Set **font sizes**, **weights**, **line-height**, and **measure (line length)** for effortless reading.
- Establish clear visual **typographic hierarchy** matching semantic headings.

---

## 1. Font Families and Fallback Font Stacks

Because you cannot guarantee every user has `"Inter"` or `"Segoe UI"` installed, CSS reads **`font-family`** left-to-right until it finds an available font, ending in a generic fallback (`sans-serif`, `serif`, `monospace`):

```css
/* System UI stack: fast (zero download!), crisp on Windows, Mac, Android, Linux */
body {
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}

/* Monospace stack for code snippets */
code, pre {
  font-family: ui-monospace, "Cascadia Code", Consolas, "Courier New", monospace;
}
```
*(Wrap font names containing spaces like `"Segoe UI"` in quotes.)*

---

## 2. Loading Web Fonts (`@font-face` & Google Fonts)

When using custom brand fonts (e.g., **Inter**, **Plus Jakarta Sans**):

### Option A: Google Fonts `<link>` in `<head>`
```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet" />
```

### Option B: Self-hosted `@font-face` (Fastest & privacy-friendly!)
```css
@font-face {
  font-family: "Inter";
  src: url("../fonts/inter-var.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;
}
```

### Why `font-display: swap` matters
Without `swap`, some browsers hide text completely (**FOIT — Flash of Invisible Text**) while waiting 2 seconds for a slow font download! `font-display: swap` shows the system fallback font immediately and swaps smoothly once the custom `.woff2` arrives.

---

## 3. Font Sizing, Line Height, and Line Length (Measure)

| Property | Best Practice | Why |
|---|---|---|
| **Base body `font-size`** | `1rem` (typically `16px`) | Never shrink primary prose below `14px–16px` |
| **Body `line-height`** | **`1.5` to `1.7`** (unitless!) | Gives lines breathing room; unitless scales cleanly with nested sizes |
| **Heading `line-height`** | **`1.15` to `1.3`** | Large titles look disjointed if given `1.6` line-height |
| **Line length (`max-width`)** | **`60ch` to `75ch`** (`ch` = character width) | Lines longer than ~80 characters tire readers' eyes when scanning back |

### Why unitless `line-height: 1.5`?
- `line-height: 24px` (fixed!) stays `24px` even inside a `36px` `<h1>` — causing lines to crash vertically into each other!
- `line-height: 1.5` (unitless!) multiplies dynamically by each element's own `font-size` (`1.5 * 16 = 24px` on `<p>`, `1.5 * 36 = 54px` on `<h1>` if inherited).

---

## 4. Building Clear Text Hierarchy

```css
body {
  font-size: 1rem;
  line-height: 1.6;
  color: #1e293b;
}

h1, h2, h3 {
  line-height: 1.2;
  color: #0f172a;
  letter-spacing: -0.02em; /* Subtle tightening for large display text */
}

h1 { font-size: 2.25rem; font-weight: 700; }
h2 { font-size: 1.5rem;  font-weight: 700; }
h3 { font-size: 1.2rem;  font-weight: 600; }

p {
  max-width: 65ch;         /* Comfortable reading measure */
}

.muted {
  font-size: 0.875rem;
  color: #475569;          /* Still >= 4.5:1 contrast on white! */
}
```

## Common mistakes
- Putting `line-height: 20px` or `1.5em` on `body` instead of unitless `1.6` (causes broken spacing inside larger headings).
- Loading 8 different font weights and italic variants (`100`, `200`, `300`, ..., `900`) — adds megabytes of slow downloads; load only the 2–3 weights you actually use (`400`, `600`, `700`).
- Letting full-width paragraphs stretch `1400px` wide across widescreen monitors (`max-width: 65ch` keeps articles comfortable!).
- Skipping `WOFF2` format and serving huge uncompressed `.ttf` files.

## Practical exercise
1. Configure a `system-ui` font stack on `body` with unitless `line-height: 1.6` and `max-width: 65ch` on `<p>`.
2. Test temporarily changing `line-height: 1.6` to `line-height: 24px` on `body` and adding a 2-line `<h1>` (`font-size: 40px`) to observe why fixed `px` line-heights overlap!
3. Build a clean 4-level type scale (`h1`, `h2`, `h3`, `body`, `.small`) using `rem` units.

## Knowledge check
1. Why should every `font-family` list end with a generic family like `sans-serif`?
2. What does `font-display: swap` prevent?
3. Why is a **unitless** `line-height: 1.6` far safer than `line-height: 24px` or `1.6em`?
4. What does `max-width: 65ch` achieve on article text?
5. Which compressed font format is the modern standard for web `@font-face`?

## Quick revision
- Always declare a fallback font stack and use **`WOFF2` + `font-display: swap`** for custom fonts.
- Use **unitless `line-height`** (`1.5–1.7` body, `1.15–1.3` headings) and keep prose around **`60ch–75ch`** wide.
- Combine size, weight, spacing, and contrast to make hierarchy obvious at a glance.
