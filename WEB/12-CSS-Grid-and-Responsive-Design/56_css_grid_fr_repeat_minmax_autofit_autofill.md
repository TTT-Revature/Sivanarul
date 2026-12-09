# 56. `fr` Units, `repeat()`, `minmax()`, `auto-fit`, and `auto-fill`

## Learning objectives
- Distribute flexible track space cleanly with **`fr` (fraction)** units.
- Eliminate repetition using **`repeat()`** and set safe size bounds with **`minmax()`**.
- Build responsive, media-query-free grids and explain the exact difference between **`auto-fit`** and **`auto-fill`**.

---

## 1. The `fr` (Fraction) Unit
An **`fr`** unit represents **one fraction of the remaining free space** in the Grid container *after* subtracting fixed widths and `gap`!

```css
/* 240px sidebar, remaining space split 1/3 and 2/3 cleanly */
.dashboard {
  display: grid;
  grid-template-columns: 240px 1fr 2fr;
  gap: 1.5rem;
}
```

### Why `1fr` beats `33.33%`!
- With `width: 33.33%` + `gap: 24px`, `33.33% * 3 + 48px > 100%` → overflows!
- With **`1fr 1fr 1fr`** + `gap: 24px`, CSS Grid subtracts the `48px` gaps *first*, then divides the remaining width into three exact equal parts!

*(Tip: Just like `flex: 1` has `min-width: auto`, `1fr` actually means `minmax(auto, 1fr)`! If a grid item contains a huge unbroken URL or `<pre>`, use **`minmax(0, 1fr)`** so it can shrink smoothly without overflowing!)*

---

## 2. `repeat()` Function
Avoid repeating identical track sizes manually:

```css
/* Instead of: 1fr 1fr 1fr 1fr */
grid-template-columns: repeat(4, minmax(0, 1fr));
```

You can also mix fixed tracks with `repeat()`:
```css
grid-template-columns: 200px repeat(3, 1fr);
```

---

## 3. `minmax(min, max)`
Sets a strict **minimum** and **maximum** size on a track so it never gets unreadably narrow or awkwardly giant:

```css
/* Sidebar stays at least 200px, never wider than 300px; main takes the rest */
grid-template-columns: minmax(200px, 300px) minmax(0, 1fr);
```

And on rows so cards always have at least `160px` height while expanding if text grows:
```css
grid-auto-rows: minmax(160px, auto);
```

---

## 4. The Famous Responsive Grid One-Liner (`auto-fit` vs. `auto-fill`)

Build a fully responsive multi-column card grid **without writing a single `@media` breakpoint**:

```css
.course-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr));
  gap: 1.5rem;
}
```
*(Notice `min(260px, 100%)`! Even on a super narrow `240px` screen, the column shrinks to `100%` instead of overflowing `260px`!)*

### `auto-fit` vs. `auto-fill` — What Is the Difference?
Suppose the container is `1000px` wide (fits up to 4 × `240px` columns), and you currently have **only 2 cards**:

```text
auto-fill (keeps empty ghost tracks!):
[  Card 1  ] [  Card 2  ] [ empty col ] [ empty col ]

auto-fit (collapses empty tracks to 0px and stretches real cards!):
[        Card 1        ] [        Card 2        ]
```

| Keyword | Behavior When Fewer Items Exist Than Fit in a Row | Best Used When... |
|---|---|---|
| **`auto-fit`** | Collapses empty columns to `0px`, allowing existing cards to expand and fill the whole row | You want cards to stretch cleanly edge-to-edge |
| **`auto-fill`** | Preserves empty invisible columns so existing cards keep the exact max column width as full rows | You want strict uniform card sizing even on sparse last/single rows |

## Common mistakes
- Writing `repeat(3, 1fr)` on columns holding long code blocks without `minmax(0, 1fr)` — causes a grid column to blow out wider than `1/3`!
- Using `minmax(300px, 1fr)` without `min(300px, 100%)` — causes a `20px` horizontal overflow on `280px` tiny screens!
- Confusing `auto-fit` and `auto-fill` when testing with 6 items (when the row is full, both look identical — you only see the difference when fewer items exist than columns!).

## Practical exercise
1. Build two grids inside `1000px` containers, each containing **only 2 cards**, using `repeat(auto-fit, minmax(220px, 1fr))` vs `repeat(auto-fill, minmax(220px, 1fr))`. Turn on the DevTools Grid overlay to see the collapsed vs. preserved empty tracks!
2. Wrap a long unbroken 70-character string inside one column of `grid-template-columns: 1fr 1fr`, watch it distort the columns, then fix it with `minmax(0, 1fr)` + `overflow-wrap: anywhere`.

## Knowledge check
1. Why is `1fr 1fr 1fr` + `gap: 1rem` safer than `33.33% 33.33% 33.33%` + `gap: 1rem`?
2. What does `minmax(0, 1fr)` prevent that plain `1fr` sometimes fails on?
3. What happens if you use `minmax(280px, 1fr)` on a `250px`-wide container unless wrapped in `min(280px, 100%)`?
4. When do `auto-fit` and `auto-fill` look identical, and when do they look different?
5. Which keyword stretches 2 cards to fill a wide row instead of leaving blank space on the right?

## Quick revision
- **`fr`** divides remaining space *after* `gap` and fixed tracks.
- Use **`repeat()`** + **`minmax(min(260px, 100%), 1fr)`** for responsive grids without media queries.
- **`auto-fit`** collapses empty tracks (stretching items); **`auto-fill`** keeps empty tracks.
