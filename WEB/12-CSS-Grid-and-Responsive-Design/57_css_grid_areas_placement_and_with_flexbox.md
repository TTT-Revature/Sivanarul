# 57. Grid Areas, Item Placement, and Combining Grid with Flexbox

## Learning objectives
- Place and span items across columns and rows using **Grid Line numbers** and **`span`**.
- Design readable page layouts with named **`grid-template-areas`**.
- Combine **CSS Grid (macro 2D page structure)** with **Flexbox (micro 1D components)** cleanly.

---

## 1. Line-Based Item Placement (`grid-column` & `grid-row`)

Suppose you have a 3-column grid (lines `1`, `2`, `3`, `4`):
- `grid-column: 1 / 3;` → starts at line `1`, ends at line `3` (**spans 2 columns**).
- `grid-column: 1 / -1;` → spans from the very first line to the very last line (**full width!**).
- `grid-column: span 2;` → spans 2 tracks from wherever the item naturally lands!
- `grid-row: 1 / 3;` → spans 2 rows vertically.

```css
.featured-banner {
  grid-column: 1 / -1; /* Spans every column across the top */
}

.wide-chart {
  grid-column: span 2; /* Takes 2 columns */
  grid-row: span 2;    /* Takes 2 rows */
}
```

---

## 2. Named Grid Areas (`grid-template-areas`)
For whole-page layouts (`header`, `sidebar`, `main`, `footer`), **ASCII-art `grid-template-areas`** makes your CSS immediately readable and trivial to rearrange at breakpoints!

```css
.app-shell {
  min-height: 100dvh;
  display: grid;
  gap: 1.5rem;
  /* Mobile-first: single column stacked cleanly */
  grid-template-columns: 1fr;
  grid-template-areas:
    "header"
    "main"
    "sidebar"
    "footer";
}

/* Assign each semantic HTML element to its named area */
.app-header  { grid-area: header; }
.app-sidebar { grid-area: sidebar; }
.app-main    { grid-area: main; }
.app-footer  { grid-area: footer; }

/* Desktop breakpoint: 2-column dashboard shell */
@media (min-width: 768px) {
  .app-shell {
    grid-template-columns: 240px minmax(0, 1fr);
    grid-template-rows: auto 1fr auto;
    grid-template-areas:
      "header  header"
      "sidebar main"
      "footer  footer";
  }
}
```

*(Rules for `grid-template-areas`: every row string must have the **exact same number of columns**; every named area must form a **single rectangle**; use a period `.` for an intentionally empty cell!)*

---

## 3. Combining CSS Grid + Flexbox Together
You never choose *"Grid OR Flexbox"* for an entire site — modern UIs **combine both**:
- **Use CSS Grid** for the **macro 2D skeleton**: page shell (`header / sidebar / main / footer`), KPI metric card grids, photo galleries.
- **Use Flexbox** *inside* those grid areas for **micro 1D alignment**: horizontal links inside `.app-header`, vertical stack + bottom-pinned button inside each `.card`, icon + label rows!

```text
+-------------------------------------------------------+
| .app-header  (Grid Area: header | display: flex!)     |
| [BookNest]                 [Catalog] [Docs] [Profile] |
+------------+------------------------------------------+
| .sidebar   | .app-main (Grid Area: main)              |
| (Flex col) |  +----------------+  +----------------+  |
|            |  | Card (Grid     |  | Card (Grid     |  |
| - Overview |  |  item, inner   |  |  item, inner   |  |
| - Courses  |  |  flex column!) |  |  flex column!) |  |
| - Progress |  +----------------+  +----------------+  |
+------------+------------------------------------------+
| .app-footer (Grid Area: footer)                       |
+-------------------------------------------------------+
```

---

## 4. Alignment Inside Grid Cells (`place-items` & `place-self`)
CSS Grid supports both `justify-*` (horizontal/row axis) and `align-*` (vertical/column axis):
- `place-items: center;` → shorthand for `align-items: center; justify-items: center;` (centers every child inside its Grid cell!).
- `place-self: end center;` → aligns one specific Grid item inside its cell.

## Common mistakes
- Making an L-shaped area inside `grid-template-areas` (Grid areas must strictly be **rectangles**, otherwise the entire `grid-template-areas` declaration becomes invalid!).
- Putting mismatched numbers of tokens across rows in `grid-template-areas` (e.g., 2 columns on row 1 and 3 columns on row 2).
- Using `grid-template-areas` with quotation marks around `grid-area: "header"` (don't quote the identifier in `grid-area: header;`!).
- Remembering accessibility (Module 53): keep `header`, `main`, `sidebar`, `footer` changes in `grid-template-areas` intuitive for keyboard `Tab` users!

## Practical exercise
1. Build the 4-region `.app-shell` layout (`header`, `sidebar`, `main`, `footer`) using `grid-template-areas` (1 column on mobile, `240px 1fr` on `>= 768px`).
2. Inside `.app-header`, use Flexbox (`justify-content: space-between; align-items: center`).
3. Inside `.app-main`, place a `repeat(auto-fit, minmax(min(220px, 100%), 1fr))` KPI grid where one featured summary card spans `grid-column: 1 / -1` on wide screens.

## Knowledge check
1. What does `grid-column: 1 / -1;` do regardless of how many columns exist?
2. What shape restriction applies to every named region inside `grid-template-areas`?
3. How do you leave an empty placeholder cell inside `grid-template-areas`?
4. When building a web dashboard, which layout tool typically handles the outer 2D shell vs. inner navbar links?
5. What two properties does `place-items: center;` combine in CSS Grid?

## Quick revision
- Use **`grid-column: 1 / -1`** or **`span 2`** for line-based spanning, and **`grid-template-areas`** for clear multi-region shells.
- Combine **CSS Grid (2D layout)** + **Flexbox (1D alignment inside regions)**.
- Keep named areas rectangular and match column counts across every row string.
