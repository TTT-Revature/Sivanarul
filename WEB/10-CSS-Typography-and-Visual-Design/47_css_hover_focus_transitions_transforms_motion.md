# 47. Hover/Focus States, Transitions, Transforms, and Reduced-Motion Preferences

## Learning objectives
- Style clear interactive states (`:hover`, `:focus-visible`, `:active`) for mouse **and** keyboard users.
- Animate property changes smoothly with CSS **`transition`** and GPU-friendly **`transform`**.
- Respect user health and accessibility settings with **`@media (prefers-reduced-motion: reduce)`**.

---

## 1. Accessible Interactive States

Every clickable element (`<a>`, `<button>`) should communicate clearly when pointed at, tabbed onto, or pressed:

```css
.btn {
  display: inline-block;
  padding: 0.65rem 1.25rem;
  border-radius: 8px;
  background-color: #2563eb;
  color: #ffffff;
  text-decoration: none;
  border: none;
  cursor: pointer;
  transition: background-color 180ms ease, transform 180ms ease, box-shadow 180ms ease;
}

.btn:hover {
  background-color: #1d4ed8;
  transform: translateY(-2px);
  box-shadow: 0 6px 14px rgb(37 99 235 / 0.25);
}

.btn:focus-visible {
  outline: 3px solid #f59e0b;
  outline-offset: 3px;
}

.btn:active {
  transform: translateY(0);
}
```

### Why `:focus-visible` beats `:focus` (and NEVER `outline: none` alone!)
- **Keyboard users** navigating via `Tab` *depend* on seeing the focus ring so they know where they are on the page!
- `:focus-visible` shows the crisp focus outline when navigating with the **keyboard**, without flashing an unwanted ring on ordinary mouse clicks.

---

## 2. Smooth Animations with `transition`
`transition` smoothly interpolates changes between states (e.g., normal → `:hover`):

```text
transition: <property> <duration> <timing-function> [delay];
```
- **Duration:** Keep UI micro-interactions snappy (**`150ms` to `250ms`**) — anything over `400ms` feels sluggish!
- **Timing functions:** `ease`, `ease-out` (fast start, gentle stop — great for entrances), `ease-in-out`.
- **Avoid `transition: all`!** Specify exact properties (`background-color`, `transform`, `opacity`) so unintended layout properties aren't animated accidentally.

---

## 3. High-Performance `transform` (60 FPS!)
Transforms visually move, scale, or rotate elements on the GPU compositor layer **without triggering expensive page layout/reflow**:

| Transform Function | Effect | Example |
|---|---|---|
| `translateY(-4px)` / `translateX(4px)` | Lift or nudge visually | Card hover lift |
| `scale(1.03)` | Subtle zoom | Image thumbnail hover |
| `rotate(180deg)` | Spin icon | Accordion chevron indicator |

**Performance rule:** Animate **`transform`** and **`opacity`** — avoid animating `width`, `height`, `top`, `left`, or `margin` during hover/animations because those force the browser to recalculate page layout every single frame!

---

## 4. Respecting `prefers-reduced-motion: reduce`
Users with vestibular disorders, motion sickness, or migraines can enable **"Reduce motion"** in Windows/macOS/iOS settings.

Always disable or tone down movement animations inside `@media (prefers-reduced-motion: reduce)`:

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```
Notice how color changes (`.btn:hover { background-color: ... }`) still work cleanly while dizzying slides/zooms stop!

## Common mistakes
- Writing `button:focus { outline: none; }` without replacing it with a custom `:focus-visible` ring — makes keyboard navigation invisible and fails WCAG accessibility!
- Using `transition: all 0.5s` (feels slow and can animate layout properties unintentionally).
- Animating `margin-top: -4px` on hover instead of `transform: translateY(-4px)` (causes surrounding siblings to jitter!).
- Ignoring `prefers-reduced-motion` on animated cards or smooth scrolling.

## Practical exercise
1. Style a `.course-card` with a subtle `transform: translateY(-4px)` lift and shadow increase on `:hover`, plus a clear `:focus-visible` outline on links inside it.
2. Add `@media (prefers-reduced-motion: reduce)` and test it in Chrome DevTools (**Rendering** drawer → **Emulate CSS media feature `prefers-reduced-motion: reduce`**) to watch transitions turn off cleanly!

## Knowledge check
1. Why should you NEVER write `outline: none` without providing a visible `:focus-visible` replacement?
2. How does `:focus-visible` behave differently from `:focus` for mouse vs. keyboard users?
3. Why is animating `transform: translateY(-4px)` vastly better than animating `margin-top` or `top`?
4. What is a comfortable duration range for button/link hover transitions?
5. How can you test `prefers-reduced-motion: reduce` directly inside Chrome DevTools?

## Quick revision
- Style `:hover`, `:focus-visible` (high-contrast focus ring!), and `:active` on every interactive control.
- Animate **`transform`** and **`opacity`** (`150ms–250ms`) instead of layout properties (`top`, `margin`, `width`).
- Always respect **`@media (prefers-reduced-motion: reduce)`**.
