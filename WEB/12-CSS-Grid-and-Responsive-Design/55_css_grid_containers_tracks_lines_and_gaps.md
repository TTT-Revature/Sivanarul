# 55. Grid Containers, Tracks, Lines, Gaps, and Explicit vs. Implicit Grids

## Learning objectives
- Understand **CSS Grid** as a true **2-dimensional** layout system (rows AND columns simultaneously).
- Identify **grid containers**, **grid items**, **tracks** (columns/rows), **grid lines** (1-indexed), **cells**, and **`gap`**.
- Distinguish between **explicit** tracks (`grid-template-*`) and **implicit** tracks (`grid-auto-rows` / `grid-auto-flow`).

---

## 1. CSS Grid vs. Flexbox
- **Flexbox (`display: flex`)** excels at **1D** alignment (a row of nav links, or stacking card contents vertically).
- **CSS Grid (`display: grid`)** excels at **2D** page and dashboard layouts where **both rows and columns** align cleanly across a structured grid!

```css
.grid-container {
  display: grid;
  grid-template-columns: 240px 1fr 1fr; /* 3 explicit columns */
  grid-template-rows: auto 1fr;        /* 2 explicit rows */
  gap: 1.5rem;                         /* Clean gaps between cells */
}
```

---

## 2. Grid Terminology Visualized

```text
Column Lines:   1          2          3          4
Row Line 1 ---->+----------+----------+----------+
                |  Cell    |  Cell    |  Cell    |  <-- Row Track 1
Row Line 2 ---->+----------+----------+----------+
                |  Cell    |  Cell    |  Cell    |  <-- Row Track 2
Row Line 3 ---->+----------+----------+----------+
                 \________/ \________/ \________/
                  Col Track 1 Col Track 2 Col Track 3
```

| Term | Meaning |
|---|---|
| **Grid Container** | Element with `display: grid;` |
| **Grid Item** | Direct child of the Grid Container |
| **Grid Track** | One full row or one full column (`grid-template-columns` / `grid-template-rows`) |
| **Grid Line** | Dividing lines numbered **`1, 2, 3...`** from start (or `-1, -2...` from the end!) |
| **Grid Cell** | Single intersection of 1 row track and 1 column track |
| **Grid Area** | Any rectangular group of 1 or more cells |
| **`gap`** | Gutter spacing between tracks (`row-gap` & `column-gap`, never outside edges!) |

---

## 3. Explicit vs. Implicit Grids

### Explicit Grid
Tracks you explicitly declare with **`grid-template-columns`** and **`grid-template-rows`**:
```css
.gallery {
  display: grid;
  grid-template-columns: 200px 200px 200px; /* 3 columns explicitly defined */
  grid-template-rows: 150px;                /* ONLY 1st row explicitly sized */
  gap: 1rem;
}
```

### Implicit Grid (Overflowing items!)
What happens if `.gallery` has **7 items**?
- Items 1–3 fit into Row 1 (`150px` tall).
- Items 4–7 overflow! CSS Grid automatically creates **implicit rows** (`Row 2` and `Row 3`) to hold them!
- By default, implicit tracks size to **`auto`** (content height). Control their height cleanly with **`grid-auto-rows`** (prefer `minmax(150px, auto)` so text doesn't overflow!):

```css
.gallery {
  display: grid;
  grid-template-columns: 200px 200px 200px;
  grid-auto-rows: minmax(150px, auto); /* Styles ALL auto-generated rows! */
  gap: 1rem;
}
```

### `grid-auto-flow`
- `row` *(default)*: fills Row 1 left-to-right, then creates new rows downward.
- `column`: fills Column 1 top-to-bottom, creating new implicit columns horizontally!
- `dense`: backfills small gaps left behind by larger spanning cards (watch accessibility/DOM order!).

---

## 4. Inspecting Grids in Browser DevTools
Click the **`grid` badge** next to a Grid container inside Chrome/Edge/Firefox DevTools **Elements** panel to display:
- Exact line numbers (`1`, `2`, `3`, `-1`)
- Track widths and `gap` hatching overlays right on screen!

## Common mistakes
- Assuming Grid line numbers start at `0` (Grid lines are strictly **1-based**: `1`, `2`, `3`..., and `-1` is the final line!).
- Setting fixed `grid-template-rows: 150px 150px` without realizing a 3rd row gets `auto` height unless `grid-auto-rows` is set (or letting rows size naturally!).
- Putting `gap` on items instead of the Grid container.

## Practical exercise
1. Create a `.grid-demo` with 7 `<div>` items, `grid-template-columns: 1fr 1fr 1fr`, `grid-template-rows: 120px`, and `grid-auto-rows: 90px`. Inspect the Grid overlay in DevTools to see Row 1 (`120px`) vs. implicit Rows 2 & 3 (`90px`).
2. Change `grid-auto-flow: column` temporarily and observe how implicit column tracks are created horizontally instead.

## Knowledge check
1. How does CSS Grid differ from Flexbox in dimensionality?
2. What number does the first Grid line start at? What does `-1` mean?
3. When does CSS Grid create **implicit** tracks?
4. Which property controls the height of automatically created overflow rows?
5. How can you view Grid line numbers visually in Browser DevTools?

## Quick revision
- `display: grid` aligns direct children across **rows and columns**.
- **`grid-template-columns` / `grid-template-rows`** define **explicit** tracks; overflowing items create **implicit** tracks sized via **`grid-auto-rows`**.
- Grid lines start at **`1`** (or **`-1`** from the end), separated cleanly by **`gap`**.
