# 52. Responsive Navigation, Card Rows, and Common Flexbox Patterns

## Learning objectives
- Implement production-ready **Flexbox UI patterns**: responsive navbars, equal-height card rows with pinned footer buttons, media objects, and sticky page footers.
- Avoid fixed pixel widths so layouts adapt fluidly across screens.

---

## Pattern 1: Responsive Navigation Bar
A top header with Logo on the left, links wrapping gracefully on small screens, and CTA button pushed right:

```html
<header class="site-header">
  <a href="index.html" class="brand">BookNest</a>
  <nav aria-label="Main navigation">
    <ul class="nav-links">
      <li><a href="index.html" aria-current="page">Home</a></li>
      <li><a href="courses.html">Courses</a></li>
      <li><a href="pricing.html">Pricing</a></li>
    </ul>
  </nav>
  <a href="login.html" class="btn-login">Sign In</a>
</header>
```

```css
.site-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 1rem;
  padding: 1rem 1.5rem;
  background-color: #ffffff;
  border-bottom: 1px solid #e2e8f0;
}

.brand {
  font-weight: 700;
  font-size: 1.25rem;
  margin-right: auto; /* Pushes nav & sign-in cleanly to the right on wide screens! */
}

.nav-links {
  display: flex;
  flex-wrap: wrap;
  list-style: none;
  margin: 0;
  padding: 0;
  gap: 1rem;
}
```

---

## Pattern 2: Equal-Height Cards with Bottom-Aligned Buttons!
Every developer hits this classic problem: Card 1 has a 2-line description and Card 2 has a 5-line description, so Card 1's `"Enroll"` button floats high in the middle while Card 2's button sits at the bottom!

**Pure Flexbox Solution (Nested Flex Column):**
1. Outer `.card-row` uses `display: flex` (default `align-items: stretch` gives every card identical height!).
2. Each `.card` itself uses **`display: flex; flex-direction: column;`**.
3. Push the footer/button down with **`margin-top: auto;`** (or give `.card-body { flex: 1; }`)!

```css
.card-row {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
}

.card {
  flex: 1 1 260px;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  padding: 1.5rem;
  border: 1px solid #cbd5e1;
  border-radius: 12px;
  background-color: #ffffff;
}

.card-action {
  margin-top: auto; /* Pins every card's button cleanly to the bottom edge! */
}
```

---

## Pattern 3: Sticky Footer (Never Floats Mid-Screen on Short Pages!)
On a short page with only 3 lines of content, a normal `<footer>` rises awkwardly into the middle of the screen.

```css
body {
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  margin: 0;
}

main {
  flex: 1; /* Grows to push footer cleanly to the bottom edge on short pages! */
}
```

---

## Pattern 4: Media Object (Icon/Thumbnail + Text Side-by-Side)
Used everywhere for comments, notifications, and book search rows:

```css
.media-item {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}

.media-thumb {
  width: 64px;
  height: 64px;
  object-fit: cover;
  flex-shrink: 0;
  border-radius: 8px;
}

.media-body {
  flex: 1;
  min-width: 0;
}
```

---

## Pattern 5: Split Input Group (Search Bar + Button)
```css
.search-bar {
  display: flex;
  gap: 0.5rem;
}

.search-bar input {
  flex: 1;
  min-width: 0;
}

.search-bar button {
  flex-shrink: 0;
}
```

## Common mistakes
- Putting `align-items: flex-start` on `.card-row` when you wanted all cards on a row to stretch to equal height (`stretch` is the default!).
- Using fixed `height: 320px` on cards to align bottom buttons instead of nested `flex-direction: column` + `margin-top: auto` (breaks as soon as text grows on mobile!).
- Forgetting `flex-wrap: wrap` on `.nav-links` or `.card-row`, causing horizontal clipping on phones.

## Practical exercise
1. Build a 3-card course row with 1 short description, 1 medium, and 1 long description — verify all 3 `"Enroll Now"` buttons align cleanly along the exact same bottom edge using `flex-direction: column` + `margin-top: auto`.
2. Build a sticky footer layout on a short page with only 1 heading inside `<main>`, and confirm `<footer>` stays pinned to the bottom of `100dvh`.

## Knowledge check
1. How do nested Flex containers keep buttons aligned at the bottom of cards of uneven text length?
2. Which two CSS rules on `body` and `main` create a sticky page footer without `position: fixed`?
3. Why does `margin-right: auto` on `.brand` push all subsequent navbar items to the right?
4. What two properties protect a `.media-item` thumbnail and text from squishing or overflowing?
5. Why should card grids avoid fixed `height: 300px`?

## Quick revision
- **Equal-height cards + pinned buttons:** Outer `display: flex; flex-wrap: wrap`, inner `.card { display: flex; flex-direction: column; }`, button `{ margin-top: auto; }`.
- **Sticky footer:** `body { min-height: 100dvh; display: flex; flex-direction: column; }` + `main { flex: 1; }`.
- **Nav & Media rows:** Pair `flex-shrink: 0` on icons/buttons with `flex: 1; min-width: 0` on text/inputs.
