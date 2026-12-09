# 43. Color Formats, Backgrounds, Borders, Shadows, and Readable Contrast

## Learning objectives
- Use CSS color formats (**Hex**, **RGB/RGBA**, **HSL/HSLA**, modern **`rgb()`/`hsl()`** space syntax).
- Style **backgrounds**, **gradients**, **borders**, **`border-radius`**, and **`box-shadow`**.
- Guarantee readable accessibility using **WCAG color contrast ratios** (`4.5:1` / `3:1`).

---

## 1. CSS Color Formats

| Format | Syntax Example | Notes |
|---|---|---|
| **Hexadecimal** | `#2563eb` or `#fff` (`#2563eb80` for alpha) | Compact `#RRGGBB` pairs (`00`–`FF`); widely used for brand colors |
| **RGB / RGBA** | `rgb(37 99 235)` / `rgb(37 99 235 / 0.8)` | Red, Green, Blue (`0–255`) + optional alpha opacity (`0–1`) |
| **HSL / HSLA** *(Most human-friendly!)* | `hsl(221 83% 53%)` / `hsl(221 83% 53% / 0.15)` | **Hue** (`0–360°`), **Saturation** (`0–100%`), **Lightness** (`0–100%`) |
| **Named keywords** | `transparent`, `currentColor`, `white` | `currentColor` inherits the element's text `color` for icons/borders! |

### Why designers love HSL
Need a hover color that's 10% darker than `hsl(221 83% 53%)`? Just lower the 3rd number (`53%` → **`43%`**) — impossible to guess intuitively with `#2563eb`!

---

## 2. Backgrounds & Gradients

```css
.hero {
  background-color: #1e293b;                  /* Fallback color if image/gradient fails */
  background-image: linear-gradient(135deg, #1e3a8a, #2563eb);
  color: #ffffff;
}

.banner-photo {
  background-image: url("../images/campus.jpg");
  background-size: cover;      /* Fill container without distorting aspect ratio */
  background-position: center; /* Keep focal point centered */
  background-repeat: no-repeat;
}
```

---

## 3. Borders, `border-radius`, and Shadows

```css
.card {
  border: 1px solid #cbd5e1;       /* width | style (solid/dashed/dotted) | color */
  border-radius: 12px;             /* Rounded corners (use 9999px or 50% for pills/circles) */
  box-shadow: 0 4px 12px rgb(15 23 42 / 0.08);
}
```

### `box-shadow` syntax
`box-shadow: <offset-x> <offset-y> <blur-radius> <spread-radius> <color>;`
- Subtle, low-opacity shadows (`0 4px 12px rgb(0 0 0 / 0.08)`) look clean and modern; harsh heavy shadows (`0 10px 10px black`) make UI look dated.
- Combine `box-shadow` with `border` carefully when creating cards on light backgrounds.

---

## 4. Readable Contrast (WCAG Standards)
Poor contrast (like light gray `#94a3b8` text on white `#ffffff`) makes text unreadable on bright sunlight screens and for users with low vision.

| Text Type | Minimum WCAG **AA** Contrast Ratio | Enhanced **AAA** Ratio |
|---|---|---|
| **Normal body text** (`< 18px` or `< 14px bold`) | **`4.5 : 1`** | `7 : 1` |
| **Large text** (`>= 24px` or `>= 18.66px bold`) & UI borders/icons | **`3.0 : 1`** | `4.5 : 1` |

### How to check contrast effortlessly
1. Open Chrome/Edge DevTools (`F12`) → **Inspect element**.
2. Click the color swatch in the **Styles** panel (or hover over the element with the DevTools Inspector pointer) — Chrome shows the live **`Contrast: 8.59 ✅`** score right inside the popup!

## Common mistakes
- Putting white text directly over a busy background photo without adding a dark gradient overlay (contrast fails across bright spots of the image!).
- Using light pastel colors (`#9ca3af`) on white backgrounds for important labels or placeholders.
- Using `opacity: 0.4` on a whole container when only a semi-transparent background (`rgb(0 0 0 / 0.4)`) was needed (`opacity` fades child text too!).
- Relying on color **alone** to convey meaning (`green` = paid, `red` = failed) without accompanying text or icons (fails for color-blind users!).

## Practical exercise
1. Take `hsl(221 83% 53%)` and create three harmonious shades (light tint background, base button, dark hover state) by adjusting only **Lightness**.
2. Style a `.hero-banner` with a dark linear gradient fallback plus white text, and verify its WCAG contrast ratio (`>= 4.5:1`) in Browser DevTools.
3. Style a `.pill-badge` using `border-radius: 9999px` and `currentColor` for its border.

## Knowledge check
1. Which CSS color model makes deriving darker/lighter shades easiest?
2. What does `currentColor` represent in a property like `border: 1px solid currentColor;`?
3. What is the difference between `background-color: rgb(0 0 0 / 0.5)` and `opacity: 0.5`?
4. What are the minimum WCAG **AA** contrast ratios for normal text vs. large text?
5. Why should error states pair red color with an icon or explicit text message?

## Quick revision
- Use **HSL** (`hsl(hue sat% light%)`) or **Hex** for clean color palettes, and `rgb(... / alpha)` for subtle shadows.
- Always pair `background-size: cover` and `background-position: center` with dark overlays under white text on images.
- Verify **WCAG AA contrast (`>= 4.5:1` for body text)** directly in DevTools.
