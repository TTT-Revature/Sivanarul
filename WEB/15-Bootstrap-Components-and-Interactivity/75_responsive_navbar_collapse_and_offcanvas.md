# 75. Responsive Navbar, Collapse, and Offcanvas Navigation

## Learning objectives
- Build a responsive **Bootstrap 5 `.navbar`** that expands cleanly at a chosen breakpoint (`navbar-expand-md` / `lg`) and collapses into a hamburger menu on smaller screens.
- Control expandable/collapsible sections with **`.collapse`** (`data-bs-toggle="collapse"`) and keep `aria-expanded` synchronized automatically.
- Implement sliding drawer navigation and filter sidebars with **`.offcanvas`** (and responsive `.offcanvas-{bp}`) with proper focus and dismiss behavior.

---

## 1. Responsive Navbar (`.navbar`)

A Bootstrap navbar pairs `.navbar` with **`.navbar-expand-{sm|md|lg|xl|xxl}`** to decide *when* links expand horizontally instead of sitting behind the `.navbar-toggler` menu button.

```html
<nav class="navbar navbar-expand-lg bg-body-tertiary border-bottom" aria-label="Primary navigation">
  <div class="container">
    <a class="navbar-brand fw-bold" href="#">BookNest</a>

    <button
      class="navbar-toggler"
      type="button"
      data-bs-toggle="collapse"
      data-bs-target="#primaryNavbar"
      aria-controls="primaryNavbar"
      aria-expanded="false"
      aria-label="Toggle navigation"
    >
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="primaryNavbar">
      <ul class="navbar-nav me-auto mb-2 mb-lg-0">
        <li class="nav-item">
          <a class="nav-link active" aria-current="page" href="#">Courses</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="#labs">Labs</a>
        </li>
        <li class="nav-item">
          <a class="nav-link" href="#pricing">Pricing</a>
        </li>
      </ul>

      <form class="d-flex gap-2" role="search">
        <input class="form-control" type="search" placeholder="Search modules" aria-label="Search modules" />
        <button class="btn btn-outline-primary" type="submit">Search</button>
      </form>
    </div>
  </div>
</nav>
```

### Navbar Customization & Positioning
| Class | Behavior |
|---|---|
| **`.navbar-expand-lg`** | Collapses below `992px`; expands into a single horizontal bar at `>= 992px` |
| **`.bg-body-tertiary`** / **`data-bs-theme="dark"`** | Adapts navbar text & toggler icon contrast cleanly for light or dark backgrounds |
| **`.sticky-top`** / **`.fixed-top`** | Keeps navbar pinned at the top while scrolling (add body top padding when using `.fixed-top`!) |
| **`.navbar-nav-scroll`** | Limits mobile expanded menu height (`--bs-scroll-height`) and scrolls cleanly inside short viewports |

---

## 2. The Collapse Component (`.collapse`)

Collapse powers expandable sections (hint drawers, filter panels, mobile navs) without writing JS toggle code:

```html
<p class="mb-2">
  <button
    class="btn btn-outline-secondary"
    type="button"
    data-bs-toggle="collapse"
    data-bs-target="#prereqNote"
    aria-expanded="false"
    aria-controls="prereqNote"
  >
    Show Prerequisites
  </button>
</p>

<div class="collapse" id="prereqNote">
  <div class="card card-body">
    Complete Modules 31–60 (HTML5, CSS Flexbox, and CSS Grid) before starting Bootstrap 5.
  </div>
</div>
```

### How Collapse CSS States Transition
```text
Closed (.collapse)
   |  user clicks trigger (data-bs-toggle="collapse")
   v
Transitioning (.collapsing)   <-- Bootstrap JS measures scrollHeight & animates height
   |  transition ends
   v
Open (.collapse.show)         <-- Trigger gets aria-expanded="true"
```
- **Horizontal collapse:** Add `.collapse-horizontal` on `.collapse` (and give the inner element a fixed width like `style="width: 280px;"`) to slide open sideways.
- **Keep `aria-expanded` accurate:** Always set initial `aria-expanded="false"` when hidden (or `"true"` if `.show` is present initially); Bootstrap JS updates it dynamically on every toggle.

---

## 3. Offcanvas Navigation (`.offcanvas`)

Unlike `.collapse` (which pushes page content down), **Offcanvas** slides in over the viewport edge like an accessible drawer — ideal for mobile site menus, shopping carts, or course lesson sidebars!

```html
<!-- Trigger button inside navbar or toolbar -->
<button
  class="btn btn-primary"
  type="button"
  data-bs-toggle="offcanvas"
  data-bs-target="#syllabusDrawer"
  aria-controls="syllabusDrawer"
>
  Open Course Index
</button>

<!-- Offcanvas Drawer -->
<div
  class="offcanvas offcanvas-end"
  tabindex="-1"
  id="syllabusDrawer"
  aria-labelledby="syllabusDrawerLabel"
>
  <div class="offcanvas-header border-bottom">
    <h2 class="offcanvas-title h5" id="syllabusDrawerLabel">Module Index</h2>
    <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
  </div>
  <div class="offcanvas-body">
    <p class="text-body-secondary">Jump directly to any Bootstrap 5 guide:</p>
    <div class="list-group list-group-flush">
      <a href="#73" class="list-group-item list-group-item-action">73. Buttons &amp; Alerts</a>
      <a href="#74" class="list-group-item list-group-item-action">74. Cards &amp; Pagination</a>
      <a href="#75" class="list-group-item list-group-item-action">75. Navbar &amp; Offcanvas</a>
    </div>
  </div>
</div>
```

### Placement, Responsive Mode & Options
| Feature | Class / Attribute | Behavior |
|---|---|---|
| **Edge placement** | `.offcanvas-start`, `.offcanvas-end`, `.offcanvas-top`, `.offcanvas-bottom` | Slides from left, right, top, or bottom |
| **Responsive sidebar** | `.offcanvas-lg` *(or `-sm`, `-md`, `-xl`)* | Acts as an inline sidebar on `lg+`, and turns into a slide-out offcanvas drawer `< lg`! |
| **Background scroll** | `data-bs-scroll="true"` | Allows scrolling the underlying page while the drawer is open |
| **Backdrop mode** | `data-bs-backdrop="false"` or `"static"` | Disables backdrop dimming or ignores outside clicks (`static`) |

### Built-in Offcanvas Accessibility
- **`tabindex="-1"`** lets Bootstrap move keyboard focus into the drawer programmatically upon opening.
- **`aria-labelledby`** connects the drawer title to assistive technologies.
- Pressing **`Esc`** closes the offcanvas and automatically restores focus to the trigger button!

---

## Common mistakes
- Putting `.container` **outside** `.navbar` instead of **inside** `.navbar` — putting it outside clips background color and bottom borders at `max-width` instead of stretching full width.
- Omitting `navbar-expand-{bp}` completely on a navbar expecting horizontal links — without `navbar-expand-*`, the navbar stays collapsed in mobile hamburger mode at **all** viewport widths!
- Putting `<div class="offcanvas">` inside a parent with `overflow: hidden` or `transform` (CSS containing-block rules can trap fixed offcanvas drawers — place `.offcanvas` directly as a child of `<body>` or outside transformed containers!).
- Forgetting `tabindex="-1"` on `.offcanvas`, breaking keyboard focus entry and `Esc` handling.

## Practical exercise
1. Build a `.navbar .navbar-expand-md` with `data-bs-theme="dark"` and `.bg-dark` containing a brand, 3 links, and a search form; verify collapse/expand at `767px` vs `768px`.
2. Add a `.collapse` `"Hint"` panel triggered by a `<button>` and inspect how `aria-expanded` flips between `"false"` and `"true"` in DevTools **Elements**.
3. Convert a desktop filter sidebar into a responsive **`.offcanvas-lg .offcanvas-start`** so it sits visibly beside main content on `1200px` screens and turns into a slide-in drawer on `360px` phones.

## Knowledge check
1. What happens if you write `<nav class="navbar bg-light">` without any `.navbar-expand-*` class?
2. Why should `.container` sit *inside* `.navbar` rather than wrapping around `.navbar`?
3. What three ARIA/accessibility attributes connect a `.navbar-toggler` (or collapse button) to its target panel?
4. How does `.offcanvas-lg` behave differently below `992px` vs. at `>= 992px`?
5. Why does `.offcanvas` require `tabindex="-1"` and `aria-labelledby`?

## Quick revision
- **`.navbar` + `.navbar-expand-{bp}`** toggles cleanly between a mobile hamburger menu (`.collapse.navbar-collapse`) and a horizontal bar.
- **`.collapse`** animates height/width inline via `data-bs-toggle="collapse"` while syncing `aria-expanded`.
- **`.offcanvas`** provides edge-sliding drawers (or responsive `.offcanvas-{bp}` sidebars) with built-in **`Esc` close**, **backdrop**, and **focus management**.
