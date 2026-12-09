# 49. Flex Containers, Flex Items, Main/Cross Axes, and `flex-direction`

## Learning objectives
- Create a **Flexbox** layout context with `display: flex`.
- Distinguish between **flex containers** (parent) and **flex items** (direct children only).
- Master the **Main Axis** vs. **Cross Axis** and how `flex-direction` rotates both.

---

## 1. What Is Flexbox?
**Flexbox (Flexible Box Layout)** is a **1-dimensional** layout model built for arranging items neatly along a single row or column — distributing space evenly, aligning items vertically, and adapting automatically to screen widths without old-fashioned `float` hacks.

```css
.toolbar {
  display: flex;
}
```

### Container vs. Items (Direct Children Only!)
- Setting `display: flex` on `.toolbar` turns `.toolbar` into a **Flex Container**.
- Only its **immediate direct children** become **Flex Items**! Grandchildren inside a child behave normally unless that child itself also sets `display: flex`.

```html
<header class="toolbar">          <!-- Flex Container -->
  <div class="logo">BookNest</div> <!-- Flex Item 1 -->
  <nav class="menu">               <!-- Flex Item 2 (NOT the <a> inside unless .menu is flex!) -->
    <a href="/">Home</a>
  </nav>
</header>
```

---

## 2. Main Axis vs. Cross Axis

Every Flex container operates along two perpendicular axes:
- **Main Axis:** The primary direction items flow along (controlled by `flex-direction`).
- **Cross Axis:** Always **perpendicular (90°)** to the Main Axis!

```text
flex-direction: row (DEFAULT)           flex-direction: column
=============================           ======================
   MAIN AXIS (left -> right)               CROSS AXIS (left <-> right)
   +------+  +------+  +------+            +------------------+  |
   | Item |  | Item |  | Item |   |        |      Item 1      |  | MAIN AXIS
   +------+  +------+  +------+   | CROSS  +------------------+  | (top -> bottom)
                                  v AXIS   |      Item 2      |  v
                                           +------------------+
```

---

## 3. `flex-direction` Values

| Value | Main Axis Direction | Cross Axis Direction |
|---|---|---|
| **`row`** *(default)* | Horizontal (Left → Right in LTR languages) | Vertical (Top → Bottom) |
| **`column`** | Vertical (Top → Bottom) | Horizontal (Left → Right) |
| **`row-reverse`** | Horizontal (Right → Left) | Vertical |
| **`column-reverse`** | Vertical (Bottom → Top) | Horizontal |

### Crucial rule to remember
**`justify-content` ALWAYS moves items along the Main Axis, and `align-items` ALWAYS moves items along the Cross Axis!**
That means:
- When `flex-direction: row`: `justify-content` = horizontal; `align-items` = vertical.
- When `flex-direction: column`: they **swap**! `justify-content` = vertical; `align-items` = horizontal!

---

## 4. Responsive Direction Switching
A super clean pattern for mobile-first design: stack items vertically (`column`) on phones, switch to `row` on wider screens:

```css
.profile-header {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

@media (min-width: 640px) {
  .profile-header {
    flex-direction: row;
    align-items: center;
  }
}
```

## Common mistakes
- Expecting `justify-content: center` to center horizontally when `flex-direction: column` is active (`column` makes `justify-content` vertical and `align-items` horizontal!).
- Applying flex-item properties (`flex-grow`, `align-self`) to a *grandchild* instead of a direct child of the flex container.
- Using `row-reverse` or `column-reverse` without thinking about keyboard `Tab` order mismatch (covered in Module 53!).

## Practical exercise
1. Create a `.box-group` with 3 child `<div>`s (`A`, `B`, `C`) and toggle `flex-direction` between `row`, `column`, `row-reverse`, and `column-reverse` in DevTools.
2. Notice Chrome DevTools' **`flex` badge** inside the Elements tree — click it to toggle visual axis overlays on screen!

## Knowledge check
1. Is Flexbox primarily 1-dimensional or 2-dimensional?
2. Which elements automatically become flex items when you put `display: flex` on a `<ul>`?
3. What is the default `flex-direction`?
4. When `flex-direction` changes from `row` to `column`, what happens to the Main Axis and Cross Axis?
5. Along which axis does `justify-content` operate?

## Quick revision
- `display: flex` turns a parent into a **Flex Container** and its **direct children** into **Flex Items**.
- **`flex-direction`** sets the **Main Axis** (`row` horizontal by default, `column` vertical); the **Cross Axis** is always perpendicular.
