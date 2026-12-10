# 74. Cards, List Groups, Breadcrumbs, and Pagination

## Learning objectives
- Structure flexible content containers using **Bootstrap cards** (header, body, footer, images, and equal-height alignments).
- Display structured item lists, interactive selections, and flushed card menus with **list groups**.
- Build accessible hierarchical trails and multi-page navigation using **breadcrumbs** and **pagination** with `aria-current="page"`.

---

## 1. Cards (`.card`)

A **Card** is a flexible bordered container (`display: flex; flex-direction: column`) designed for course tiles, user profiles, pricing tiers, and summary panels.

### Full Card Anatomy
```html
<article class="card h-100">
  <img src="images/python-track.jpg" class="card-img-top" alt="Python engineering workspace" />
  <div class="card-header d-flex justify-content-between align-items-center">
    <span class="fw-semibold">Module 01–11</span>
    <span class="badge text-bg-success rounded-pill">Beginner Friendly</span>
  </div>
  <div class="card-body d-flex flex-column">
    <h3 class="card-title h5">Python &amp; Unit Testing</h3>
    <p class="card-subtitle mb-2 text-body-secondary small">Core Language Track</p>
    <p class="card-text">Master functions, OOP design, pytest suites, and async concurrency.</p>
    <a href="courses/python.html" class="btn btn-primary mt-auto align-self-start">Open Course</a>
  </div>
  <div class="card-footer text-body-secondary small">
    Updated December 2026
  </div>
</article>
```

### Useful Card Patterns
- **Equal-height rows:** Put `.h-100` on `.card` inside a CSS Grid or Flex row, and `.d-flex .flex-column` on `.card-body` with `.mt-auto` on the button so CTAs align along the bottom regardless of paragraph length!
- **Card Navigation / `.stretched-link`:** Adding `.stretched-link` to one link inside `.card` makes the *entire card* clickable via a `::after` pseudo-element (`card` already has `position: relative`). *(Avoid putting multiple clickable buttons inside a `.stretched-link` card unless higher links set `position-relative z-2`.)*
- **`.card-group`:** Wraps multiple `.card` elements into connected equal-width, equal-height columns with shared touching borders on `sm+` viewports.

---

## 2. List Groups (`.list-group`)

List groups render clean stacked lists of syllabus topics, settings rows, or notification feeds:

```html
<div class="list-group">
  <a href="#m1" class="list-group-item list-group-item-action active d-flex justify-content-between align-items-center" aria-current="true">
    <span>1. HTTP Request &amp; Response Anatomy</span>
    <span class="badge text-bg-light rounded-pill">15 min</span>
  </a>
  <a href="#m2" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center">
    <span>2. REST Architectural Constraints</span>
    <span class="badge text-bg-primary rounded-pill">25 min</span>
  </a>
  <button type="button" class="list-group-item list-group-item-action" disabled aria-disabled="true">
    3. Final Capstone Review (Locked)
  </button>
</div>
```

### Key List Group Variants
| Class | Effect |
|---|---|
| **`.list-group-item-action`** | Adds hover, focus, and active states on `<a>` and `<button>` items |
| **`.list-group-flush`** | Strips outer borders & rounded corners so a list group fits seamlessly edge-to-edge inside a `.card` |
| **`.list-group-numbered`** | Automatically numbers `<ol class="list-group list-group-numbered">` items via CSS counters |
| **`.list-group-horizontal{-md}`** | Displays items side by side horizontally (great for step indicators or summary KPIs) |

---

## 3. Breadcrumbs (`.breadcrumb`)

Breadcrumbs reveal the user's current position inside a multi-level site hierarchy (`Home / Tracks / Bootstrap`).

```html
<nav aria-label="breadcrumb">
  <ol class="breadcrumb mb-3">
    <li class="breadcrumb-item"><a href="index.html">Home</a></li>
    <li class="breadcrumb-item"><a href="tracks.html">Web Engineering</a></li>
    <li class="breadcrumb-item active" aria-current="page">Bootstrap Components</li>
  </ol>
</nav>
```

### Accessibility & Customization Rules
1. Wrap the `<ol>` inside **`<nav aria-label="breadcrumb">`**.
2. Use an ordered list **`<ol>`** (breadcrumbs represent sequential hierarchy).
3. Mark the current page item with **`.active`** AND **`aria-current="page"`**, and render plain text (not a dead link).
4. Change the separator character cleanly via CSS variable `--bs-breadcrumb-divider` without editing Sass:
   ```html
   <nav style="--bs-breadcrumb-divider: '>';" aria-label="breadcrumb">
     ...
   </nav>
   ```

---

## 4. Pagination (`.pagination`)

Pagination links multi-page tables, catalogs, or search results cleanly:

```html
<nav aria-label="Course catalog pages">
  <ul class="pagination justify-content-center">
    <li class="page-item disabled">
      <a class="page-link" href="#" tabindex="-1" aria-disabled="true">Previous</a>
    </li>
    <li class="page-item"><a class="page-link" href="?page=1">1</a></li>
    <li class="page-item active" aria-current="page">
      <a class="page-link" href="?page=2">2</a>
    </li>
    <li class="page-item"><a class="page-link" href="?page=3">3</a></li>
    <li class="page-item">
      <a class="page-link" href="?page=3">Next</a>
    </li>
  </ul>
</nav>
```

### Pagination Accessibility & Layout Details
- Give each `<nav>` a **unique `aria-label`** (e.g., `"Course catalog pages"`, `"Lesson pagination"`) so screen-reader landmark lists distinguish it from the primary navbar!
- Place **`aria-current="page"`** on the `.active` `.page-item` (or active `<a>`).
- For disabled controls (`Previous` on page 1), use `<span>` inside `.page-item.disabled` OR `<a tabindex="-1" aria-disabled="true">` so keyboard users skip inactive links.
- Size options: `.pagination-sm`, `.pagination-lg`; align with `.justify-content-center` or `.justify-content-end`.

---

## Common mistakes
- Placing `.list-group-item-action` on a static `<li>` instead of `<a>` or `<button>` (static `<li>` is not keyboard-focusable!).
- Forgetting `aria-current="page"` on the active `.breadcrumb-item` or `.page-item`.
- Giving a breadcrumb or pagination `<nav>` a duplicate `aria-label="Main navigation"` (each `<nav>` landmark should describe its specific role: `"breadcrumb"`, `"Course pages"`).
- Putting a plain `.list-group` inside `.card` without `.list-group-flush`, resulting in ugly double-thick borders along card edges.

## Practical exercise
1. Build a `.card` containing a `.card-header`, a `.list-group .list-group-flush` syllabus of 4 modules (one `.active`, one `disabled`), and a `.card-footer` with a primary action button.
2. Add a `<nav aria-label="breadcrumb">` above the heading using `--bs-breadcrumb-divider: '›';` and verify in DevTools Accessibility tree that the final item exposes `current: page`.
3. Add a centered `.pagination` bar below the card with `Previous` disabled and Page 2 active (`aria-current="page"`).

## Knowledge check
1. How do you ensure buttons inside uneven-text `.card` elements stay aligned along the bottom edge?
2. What does `.list-group-flush` fix when placing a list group inside a Bootstrap `.card`?
3. Why should interactive list-group rows use `<a>` or `<button>` with `.list-group-item-action` rather than plain `<li>`?
4. Which element wraps `.breadcrumb`, which list element holds its items, and what attribute marks the current page?
5. Why should disabled `<a class="page-link">` links include `tabindex="-1"` and `aria-disabled="true"` (or use a `<span>`)?

## Quick revision
- **`.card`** supports structured headers/footers, `.h-100` + `.mt-auto` CTA alignment, and `.stretched-link` click areas.
- **`.list-group`** handles interactive `.list-group-item-action` items, `.list-group-flush` inside cards, and `.list-group-numbered`.
- Wrap **`.breadcrumb`** (`<ol>`) and **`.pagination`** (`<ul>`) in distinctly labeled `<nav>` landmarks with **`aria-current="page"`** on active items.
