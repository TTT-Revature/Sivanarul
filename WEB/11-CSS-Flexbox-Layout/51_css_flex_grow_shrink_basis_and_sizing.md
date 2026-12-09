# 51. `flex-grow`, `flex-shrink`, `flex-basis`, and Content Sizing

## Learning objectives
- Understand the **`flex` shorthand** (`flex-grow`, `flex-shrink`, `flex-basis`).
- Control how flex items expand to fill free space or shrink inside tight containers.
- Avoid the **`min-width: auto` flex overflow trap** on long text/code blocks.

---

## 1. The Three Sizing Properties of Flex Items

While `justify-content` works on the container, **`flex-grow`**, **`flex-shrink`**, and **`flex-basis`** are placed directly on **flex items**:

| Property | Default | What It Controls |
|---|---|---|
| **`flex-basis`** | `auto` | Ideal starting size along the Main Axis *before* growing/shrinking (replaces `width` in `row` or `height` in `column`) |
| **`flex-grow`** | `0` | Proportion of **extra positive free space** this item absorbs (`0` = don't grow) |
| **`flex-shrink`** | `1` | Proportion an item **shrinks** when total items exceed container width (`0` = never shrink!) |

---

## 2. How `flex-grow` Distributes Free Space
Suppose a `1000px` container has three `200px` items (`400px` free space remaining):
- If all items have `flex-grow: 0` (default): `400px` stays empty on the right.
- If Item 1 has `flex-grow: 1` and Items 2 & 3 have `flex-grow: 0`: Item 1 absorbs ALL `400px` → `600px`, while 2 & 3 stay `200px`.
- If Item 1 has `flex-grow: 1` and Item 2 has `flex-grow: 2`: free space splits `1/3` (`+133px`) vs `2/3` (`+267px`)!

---

## 3. Common `flex` Shorthand Recipes

Always prefer the **`flex` shorthand** (`flex: <grow> <shrink> <basis>`) because it sets intelligent defaults for omitted values!

| Shorthand | Expands To | Behavior & Use Case |
|---|---|---|
| **`flex: 1;`** | `1 1 0%` | **Equal-width columns!** Ignores content width differences and shares space equally |
| **`flex: auto;`** | `1 1 auto` | Grows & shrinks proportionally starting from each item's natural content size |
| **`flex: none;`** | `0 0 auto` | Strictly fixed to content/`width` — never grows, never shrinks (icons, avatars, buttons!) |
| **`flex: 0 0 250px;`** | `0 0 250px` | Fixed `250px` sidebar that neither expands nor squishes |

### `flex: 1` vs `flex: 1 1 auto` (Why `0%` basis matters!)
Look closely:
- If Card A has 2 words and Card B has 20 words:
  - With `flex: 1 1 auto`: Card B starts wider than Card A and remains wider after growing!
  - With **`flex: 1`** (`flex-basis: 0%`): both start from `0%`, absorb equal free space, and become **strictly equal width**!

### Responsive wrapped card grid without media queries
```css
.card-row {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.card {
  /* Never shrink below 260px; grow equally to fill remaining space on the row! */
  flex: 1 1 260px;
}
```

---

## 4. The `flex-shrink: 0` Rule for Avatars & Buttons
Inside a narrow header (`360px`), `flex-shrink: 1` (the default!) squishes an `<img>` avatar or `<button>` sideways unless you lock it:

```css
.avatar {
  width: 48px;
  height: 48px;
  flex-shrink: 0; /* Keeps circular avatar crisp even when adjacent text is huge! */
}
```

---

## 5. The Classic `min-width: 0` Overflow Trap
By default, flex items have `min-width: auto` — they refuse to shrink smaller than their longest unbreakable word, `<code>` block, or URL (`https://very-long-unbroken-domain-example.com/...`), blowing out the page horizontally!

**Fix:** Put **`min-width: 0;`** on the flex item containing overflowing text or scrollable `<pre>`/`<table>`:
```css
.main-column {
  flex: 1;
  min-width: 0; /* Allows text-overflow: ellipsis or overflow-x: auto inside child! */
}
```

## Common mistakes
- Assuming `flex: 1` means `flex-grow: 1` only (it sets `flex-basis: 0%` too, which is actually why equal-width cards work!).
- Forgetting `flex-shrink: 0` on fixed icons/avatars next to long titles (causes squished oval icons).
- Debugging why `text-overflow: ellipsis` or `overflow-x: auto` fails inside a flex child (`min-width: 0` on the flex child fixes it instantly!).

## Practical exercise
1. Build a 3-card row using `flex: 1 1 240px` + `flex-wrap: wrap` and resize the browser slowly from `1200px` down to `320px`. Watch cards transition automatically from 3-up → 2-up → 1-up!
2. Put a 60-character unbroken URL inside a flex item alongside a fixed `80px` badge, observe the overflow, and fix it using `min-width: 0; overflow-wrap: anywhere;`.

## Knowledge check
1. What are the default values of `flex-grow`, `flex-shrink`, and `flex-basis`?
2. What three values does `flex: 1` expand to?
3. Why does `flex: 1` produce equal-width columns better than `flex: 1 1 auto`?
4. How do you stop a `48px` circular avatar from getting squished inside a tight flex row?
5. Why does adding `min-width: 0` to a flex item stop long unbroken code/URLs from breaking layout?

## Quick revision
- Use **`flex: 1`** (`1 1 0%`) for equal-width flexible columns and **`flex: 1 1 260px`** with `wrap` for responsive cards.
- Add **`flex-shrink: 0`** on fixed icons/buttons/sidebars (`flex: 0 0 250px`).
- Set **`min-width: 0`** on flex items holding long text or scrollable content.
