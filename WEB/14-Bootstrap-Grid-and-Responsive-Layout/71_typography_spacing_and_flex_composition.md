# 71. Typography, Spacing, and Flex Utilities for Consistent Page Composition

## Learning objectives
- Establish clear visual hierarchy using Bootstrap 5 **heading classes (`.h1`–`.h6`)**, **display titles (`.display-1`–`.display-6`)**, **`.lead`**, and text helpers.
- Maintain consistent vertical and horizontal page rhythm with **spacing utilities** (`py-5`, `mb-4`, `g-4`) across sections, headers, and cards.
- Combine **Flexbox utilities** (`.d-flex`, `.justify-content-*`, `.align-items-*`, `.flex-grow-1`, `.mt-auto`, `.ms-auto`) inside grid columns and navbars for cohesive page composition.

---

## 1. Typography Utilities & Semantic Hierarchy

Always choose HTML heading tags (`<h1>`–`<h6>`) for **document outline & accessibility**, then use Bootstrap typography classes whenever visual scale needs adjusting without skipping heading levels!

### Heading Classes vs. Display Headings
| Feature | Classes | Typical Use |
|---|---|---|
| **Visual heading scale** | `.h1` through `.h6` | Make an `<h2>` look like `h4` (`<h2 class="h4">`) without breaking screen-reader `h1 → h2 → h3` order! |
| **Display headings** | `.display-1` through `.display-6` | Extra-large, lighter-weight hero titles (`font-weight: 300`, responsive `calc()` sizing via RFS) |
| **Lead paragraph** | `.lead` | Slightly larger (`1.25rem`), lighter (`300`) intro summary directly below a hero or section title |
| **Font size / weight / line-height** | `.fs-1`..`.fs-6`, `.fw-bold` / `.fw-semibold`, `.lh-1` / `.lh-sm` / `.lh-base` / `.lh-lg` | Fine-tune UI labels, card metadata, and tight badges |
| **Text alignment & wrapping** | `.text-start` / `.text-center` / `.text-end` (plus `-md-*`), `.text-truncate`, `.text-nowrap` | Responsive alignment (`text-center text-md-start`) and ellipsis truncation on single-line titles |

```html
<header class="mb-4">
  <p class="text-uppercase fw-semibold text-primary small mb-1">Module 14 Track</p>
  <h1 class="display-5 fw-bold mb-2">Bootstrap Grid &amp; Page Composition</h1>
  <p class="lead text-body-secondary mb-0">
    Combine 12-column grids, rhythmic spacing, and Flex alignment for clean multi-device layouts.
  </p>
</header>
```

### Editorial Elements (`blockquote`, lists, muted metadata)
```html
<figure class="p-4 bg-body-tertiary border-start border-primary border-4 rounded-end-3">
  <blockquote class="blockquote mb-2">
    <p class="mb-0">Consistent spacing and typography turn raw grid boxes into readable interfaces.</p>
  </blockquote>
  <figcaption class="blockquote-footer mb-0">BookNest UI Guide</figcaption>
</figure>
```
- Strip bullets cleanly in footer link columns with **`.list-unstyled`** (`padding-left: 0; list-style: none;`) or render horizontal tag rows with **`.list-inline`** + **`.list-inline-item`**.

---

## 2. Spacing Rhythm Across Sections

Consistent pages rely on a **predictable vertical cadence** rather than arbitrary pixel numbers (`13px`, `27px`, `41px`):

```text
Page Composition Rhythm (using $spacer = 1rem):
  Navbar:            py-2 / py-3
  Major Sections:    py-5 (3rem top & bottom) + border-top/bottom or alternating bg-body-tertiary
  Section Headers:   mb-4 (1.5rem below title+lead before card grid)
  Grid Gutters:      g-4  (1.5rem horizontal + vertical between cards)
  Card Internals:    p-4  (1.5rem card padding), mb-2 (title), mb-3 (body), mt-auto (bottom CTA)
```

Notice how **alternating section backgrounds** (`bg-white` → `bg-body-tertiary` → `bg-white`) with matching **`py-5`** padding creates natural visual separation without cluttering the page with extra horizontal `<hr>` dividers!

---

## 3. Composing Grid Columns + Flex Utilities Together

A classic pattern in real Bootstrap layouts:
1. **Outer structure (2D):** `.container` → `.row` → `.col-*` (or `.row-cols-*`) handles multi-column layout.
2. **Inner alignment (1D):** `.d-flex` inside section headers, card bodies, navbar toolbars, and footers aligns items seamlessly!

```html
<!-- 1. Section Header composed with Flex utilities -->
<div class="d-flex flex-column flex-md-row justify-content-between align-items-start align-items-md-end gap-3 mb-4">
  <div>
    <h2 class="h3 fw-bold mb-1">Available Courses</h2>
    <p class="text-body-secondary mb-0">Filter by track or inspect weekly live schedule below.</p>
  </div>
  <div class="d-flex gap-2 flex-shrink-0">
    <button type="button" class="btn btn-outline-secondary btn-sm">Reset</button>
    <button type="button" class="btn btn-primary btn-sm">View All</button>
  </div>
</div>

<!-- 2. Equal-height Card composed with Flex inside Grid -->
<div class="row row-cols-1 row-cols-md-3 g-4">
  <div class="col">
    <article class="card h-100">
      <div class="card-body d-flex flex-column p-4">
        <div class="d-flex justify-content-between align-items-center mb-2">
          <span class="badge text-bg-primary rounded-pill">Track 01</span>
          <span class="small text-body-secondary">12 Labs</span>
        </div>
        <h3 class="h5 fw-bold mb-2">Python &amp; DSA</h3>
        <p class="text-body-secondary mb-4">Trees, graphs, sorting, and clean OOP packages.</p>
        <div class="mt-auto d-flex justify-content-between align-items-center pt-3 border-top">
          <span class="fw-semibold">Beginner</span>
          <a href="#" class="btn btn-outline-primary btn-sm">Enroll</a>
        </div>
      </div>
    </article>
  </div>
</div>
```

### Essential Flex Utility Toolkit
| Utility | Meaning | Common Composition Role |
|---|---|---|
| **`.d-flex .flex-column`** | Vertical Flex stack | Card body (`h-100`) or sticky-footer `<body>` (`min-vh-100`) |
| **`.flex-grow-1`** | Grows to consume remaining space | Pushes main content down so footer sticks to bottom |
| **`.flex-shrink-0`** | Refuses to shrink on tight rows | Keeps icons, avatars, and action buttons from squishing |
| **`.ms-auto` / `.mt-auto`** | Auto margin along main axis | Pushes navbar links right (`ms-auto`) or card footers down (`mt-auto`) |
| **`.gap-2` / `.gap-3`** | Uniform space between flex items | Buttons, pill tags, icon + label rows |

---

## Common mistakes
- Jumping from `<h1>` directly to `<h4>` just to get a smaller font size — keep `<h2 class="h4">` so the heading hierarchy stays accessible!
- Forgetting `mb-0` on the last `<p>` inside a padded callout/banner (Reboot leaves `margin-bottom: 1rem` on `<p>`, making bottom padding look thicker than top padding!).
- Using `.text-truncate` (`white-space: nowrap; overflow: hidden; text-overflow: ellipsis;`) without ensuring the element has block/flex-item width constraints (`min-width: 0` on a flex child if inside `.d-flex`).
- Using custom `<br><br>` tags or empty `<div class="mb-5"></div>` spacer divs instead of clean `py-*` / `mb-*` / `g-*` utilities.

## Practical exercise
1. Build a hero + 2-column feature layout using `.display-5`, `.lead`, `py-5`, and a `.d-flex .justify-content-between` section toolbar header.
2. Put a card with a top metadata row (`badge` left + `duration` right), short vs. long descriptions across 2 sibling cards, and a `.mt-auto .pt-3 .border-top` bottom bar so both cards align cleanly.
3. Add a `<footer>` using `.list-unstyled` link columns inside a 3-column `.row` and test its layout at `360px` and `1024px`.

## Knowledge check
1. How can you render an `<h2>` element visually sized like an `<h5>` without skipping heading levels in accessibility trees?
2. Why do padded callout boxes often look uneven at the bottom unless the final `<p>` includes `.mb-0`?
3. Explain the difference between `.display-4` and `.h4`.
4. How do **Grid (`.row` / `.col-*`)** and **Flex utilities (`.d-flex` / `.mt-auto` / `.gap-*`)** complement each other inside a single card grid?
5. What does `.flex-shrink-0` prevent when placing an avatar or button beside a long title inside a `.d-flex` row?

## Quick revision
- Match **semantic `<h1–h6>` tags** with visual **`.h1`–`.h6` / `.display-*` / `.lead`** classes for clean hierarchy.
- Keep consistent rhythm with **`py-5`** sections, **`mb-4`** headers, **`g-4`** gutters, and **`mb-0`** on trailing paragraphs.
- Combine **`.row` + `.col-*`** for 2D page structure with **`.d-flex`**, **`.flex-column`**, **`.mt-auto`**, and **`.flex-shrink-0`** inside components.
