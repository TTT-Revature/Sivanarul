# 45. Relative Units — `rem`, `em`, Percentages, Viewport Units, and Intrinsic Sizing

## Learning objectives
- Understand why **`rem`** and **`em`** beat fixed **`px`** for accessible, user-scalable typography and spacing.
- Compare **`%`**, **`vw`/`vh`/`dvh`**, and **intrinsic sizing keywords (`min-content`, `max-content`, `fit-content`)**.
- Choose the right unit for fonts, padding, containers, and responsive sections.

---

## 1. Absolute (`px`) vs. Relative Units (`rem`, `em`)

Fixed `px` ignores the user's browser font-size accessibility settings (e.g., if a low-vision user sets Chrome default font size to `24px`, `font-size: 16px` stays stuck at `16px`!).

### `rem` (Root EM) — ✅ Best for `font-size` and consistent layout spacing
- Relative strictly to the **root `<html>` element's font size** (browser default = `16px`).
- `1rem` = `16px`, `1.5rem` = `24px`, `0.875rem` = `14px`.
- Predictable everywhere: `1.5rem` means the exact same size no matter how deeply nested an element is!

### `em` — Relative to the *Current* Element's `font-size`
- Useful for padding/icons inside a button so the button scales proportionally with its text size:
  ```css
  .btn {
    font-size: 1.125rem;
    padding: 0.5em 1.25em; /* Scales automatically if you create .btn-large { font-size: 1.5rem; }! */
  }
  ```
- **Caution:** Never use `em` for nested list/card `font-size` (`0.8em` inside `0.8em` compounds to `0.64em` = unreadable!). Use **`rem`** for `font-size`.

---

## 2. Percentages (`%`)
Percentages are always relative to **something on the parent** (or the box itself):
- `width: 50%` → 50% of the **parent container's width**.
- `max-width: 100%` on `<img>` → keeps images from ever overflowing narrow mobile screens!
- **Trap:** `height: 50%` fails (`auto`) unless the parent explicitly has a known height!

---

## 3. Viewport Units (`vw`, `vh`, `dvh`, `svh`)
Viewport units measure relative to the **browser screen window**:
- `1vw` = `1%` of viewport **width** (`100vw` = full screen width).
- `1vh` = `1%` of viewport **height** (`100vh` = full screen height).
- **`100dvh` (Dynamic Viewport Height):** Modern fix for mobile browsers where the address bar shrinks/expands as you scroll (`100vh` often clips behind mobile URL bars, while `min-height: 100dvh` adapts smoothly!).

```css
/* Full-screen hero section safe on mobile and desktop */
.hero {
  min-height: 75dvh;
}
```
*(Caution: Avoid `width: 100vw;` on pages with vertical scrollbars — `100vw` includes the scrollbar width, causing unwanted horizontal scrollbars! Prefer `width: 100%`.)*

---

## 4. Intrinsic Sizing Keywords (`min-content`, `max-content`, `fit-content`)
Instead of guessing fixed pixel widths, let the **content itself** determine box dimensions:

| Keyword | Meaning | Best Use Case |
|---|---|---|
| **`min-content`** | Shrinks box to the **widest unbreakable word/image** inside | Narrow table columns or tight captions |
| **`max-content`** | Expands box wide enough to fit all content on **one unbroken line** | Preventing short button/badge text from wrapping |
| **`fit-content`** | Acts like `max-content` up to available space, then wraps cleanly without overflowing! | Callout boxes, badges, centered card headers |

```css
.tag-pill {
  width: fit-content;   /* Hugs content tightly without overflowing narrow screens */
  padding: 0.25rem 0.75rem;
}
```

---

## Quick Unit Decision Guide

| What Are You Sizing? | Recommended Unit |
|---|---|
| `font-size` (headings, body, captions) | **`rem`** (or `clamp(...)` with `rem`) |
| Component internal `padding` scaling with button size | **`em`** or **`rem`** |
| Borders (`1px`, `2px`) | **`px`** |
| Text paragraph width | **`ch`** (`max-width: 65ch`) |
| Responsive image & container bounds | **`%`** (`max-width: 100%`) + `rem`/`px` `max-width` |
| Full-height sections | **`dvh`** (`min-height: 100dvh`) |
| Tight auto-wrapping wrappers | **`fit-content`** |

## Common mistakes
- Writing `html { font-size: 62.5%; }` without realizing third-party components expecting `1rem = 16px` will render tiny (stick to default `1rem = 16px`!).
- Using `em` for nested font sizes (`0.9em` inside `0.9em`).
- Using `width: 100vw` instead of `width: 100%`, causing an annoying horizontal scrollbar on Windows desktop browsers.
- Using fixed `height: 400px` on text cards instead of `min-height`, causing text to spill out on mobile screens or larger font sizes!

## Practical exercise
1. Build a `.btn` class using `rem` for `font-size` and `em` for `padding`, then test `.btn-lg { font-size: 1.5rem; }` to see padding scale automatically.
2. Contrast `width: min-content`, `width: max-content`, and `width: fit-content` on a short vs. long paragraph in a narrow `250px` box.

## Knowledge check
1. How do `rem` and `em` differ when nested 3 levels deep?
2. Why is `rem` better than `px` for `font-size` accessibility?
3. Why does `100dvh` work better than `100vh` on mobile phone browsers?
4. What does `width: fit-content` do compared to `width: max-content`?
5. Why can `width: 100vw` create an unwanted horizontal scrollbar on desktop?

## Quick revision
- **`rem`** scales from `<html>` (use for typography & layout spacing); **`em`** scales from the element's own font size (use for proportional button/icon spacing).
- Use **`max-width: 100%`** on media, **`ch`** on prose, **`dvh`** for full-height heroes, and **`fit-content`** to hug content safely.
