# 50. `justify-content`, `align-items`, `align-self`, Wrapping, and `gap`

## Learning objectives
- Align items along the **Main Axis** (`justify-content`) and **Cross Axis** (`align-items`, `align-self`).
- Allow multi-line flex layouts with **`flex-wrap: wrap`** and **`align-content`**.
- Space flex items cleanly using **`gap`** instead of messy margins.

---

## 1. Main-Axis Alignment: `justify-content`
Controls how extra space is distributed **along the Main Axis**:

| Value | Behavior (in `row`) |
|---|---|
| `flex-start` *(default)* | Packed at the start (`[1][2][3]          `) |
| `flex-end` | Packed at the end (`          [1][2][3]`) |
| `center` | Centered (`     [1][2][3]     `) |
| `space-between` | First at start edge, last at end edge, equal gaps between (`[1]    [2]    [3]`) |
| `space-around` | Equal space on left & right of each item (outer edges = half inner gap) |
| `space-evenly` | Strictly equal gap between edges and every item |

```css
.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

---

## 2. Cross-Axis Alignment: `align-items` & `align-self`

### `align-items` (Container-level for all items)
| Value | Behavior (in `row`) |
|---|---|
| **`stretch`** *(default!)* | Stretches all items in a row to match the tallest item's height! |
| **`center`** | Vertically centers items regardless of height |
| **`flex-start`** | Pins items to top edge |
| **`flex-end`** | Pins items to bottom edge |
| **`baseline`** | Aligns text baselines across items with different font sizes |

### `align-self` (Override for ONE specific flex item)
Overrides `align-items` on an individual child:
```css
.navbar {
  display: flex;
  align-items: center;
}

.logout-btn {
  align-self: flex-end; /* Pins only this item to the bottom! */
}
```

### Easiest Centering Pattern in Modern CSS!
```css
.center-box {
  display: flex;
  justify-content: center; /* Main axis center */
  align-items: center;     /* Cross axis center */
  min-height: 300px;
}
```

---

## 3. Wrapping with `flex-wrap` and `align-content`
By default, **`flex-wrap: nowrap`** tries to squeeze *every* item onto **one single line**, even if items shrink awkwardly or overflow horizontally!

Set `flex-wrap: wrap` so items wrap cleanly onto new rows when space runs out:

```css
.tag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}
```

- When multiple wrapped rows exist and the container has extra height, **`align-content`** (`flex-start`, `center`, `space-between`, `stretch`) distributes space **between the wrapped rows** (note: `align-content` has *zero effect* on a single-line `nowrap` container!).

---

## 4. Spacing with `gap` (Better Than Margins!)
Old CSS used `margin-right: 16px` + `.item:last-child { margin-right: 0; }` hacks that broke whenever items wrapped onto two rows.
**`gap`** applies space **strictly between** flex items (never on the outer edges!):

```css
.card-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;            /* Same row-gap and column-gap */
  /* Or individually: row-gap: 1.5rem; column-gap: 1rem; */
}
```

### Bonus Alignment Trick: `margin-left: auto` inside Flex
Want one right-aligned button while everything else stays on the left?
```css
.nav-item-login {
  margin-left: auto; /* Consumes all remaining Main Axis free space before this item! */
}
```

## Common mistakes
- Writing `justify-items: center` in Flexbox (that property does **nothing** in Flexbox — use `justify-content`!).
- Using `align-content: center` on a single-line `nowrap` flex container expecting vertical centering (single-line containers need `align-items: center`!).
- Leaving `flex-wrap: nowrap` on a horizontal nav or tag list, causing horizontal overflow on 360px phone screens.
- Putting `margin-right` on flex items instead of `gap` on the container.

## Practical exercise
1. Build a centered hero card inside a `min-height: 60dvh` container using `display: flex`, `justify-content: center`, and `align-items: center`.
2. Build a `.tag-cloud` containing 10 tags with `flex-wrap: wrap` and `gap: 0.5rem`, then resize the browser narrow to watch tags wrap cleanly.
3. Align a `.nav` bar with `Logo` on the left, 3 center links, and a `Login` button pushed to the far right using `margin-left: auto`.

## Knowledge check
1. What is the difference between `space-between` and `space-evenly`?
2. Which alignment property is the default for `align-items` (`stretch` vs `center`)?
3. Why does `gap` replace old `margin-right` + `:last-child` hacks?
4. When does `align-content` actually take effect in Flexbox?
5. What does setting `margin-left: auto` on the 3rd flex item inside a 4-item row do?

## Quick revision
- **`justify-content`** aligns on the Main Axis; **`align-items`** / **`align-self`** align on the Cross Axis.
- Use **`flex-wrap: wrap`** so items wrap on small viewports instead of overflowing.
- Always prefer **`gap`** on the container for spacing between flex items.
