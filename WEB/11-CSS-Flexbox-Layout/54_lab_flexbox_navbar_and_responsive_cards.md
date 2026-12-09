# 54. Lab — Build a Flexible Navigation Bar and Responsive Card Layout Without Fixed Widths

## Learning objectives
- Build a **responsive Flexbox navbar** and **equal-height course card layout** using zero fixed `px` card widths.
- Ensure smooth wrapping on `360px` phones, aligned bottom CTAs on uneven descriptions, and clean keyboard `Tab` order.

---

## Step 1: Create `flex-lab/index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BookNest Flexible Catalog</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <header class="site-header">
    <a href="#" class="brand">BookNest</a>
    <nav aria-label="Main navigation">
      <ul class="nav-list">
        <li><a href="#" aria-current="page">Catalog</a></li>
        <li><a href="#tracks">Tracks</a></li>
        <li><a href="#support">Support</a></li>
      </ul>
    </nav>
    <a href="#enroll" class="btn btn-primary">Get Started</a>
  </header>

  <main class="container" id="tracks">
    <h1>Engineering Tracks</h1>
    <p class="subtitle">Resize your browser from 360px to 1200px — cards adapt automatically with zero fixed widths.</p>

    <div class="card-grid">
      <article class="card">
        <span class="tag">Module 01–11</span>
        <h2>Python &amp; Testing</h2>
        <p>Core syntax, OOP, and unit tests.</p>
        <a href="#" class="btn btn-outline card-cta">View Syllabus</a>
      </article>

      <article class="card">
        <span class="tag">Module 01–46</span>
        <h2>MongoDB Architecture</h2>
        <p>Document modeling, schema design patterns, ESR indexing, aggregation pipelines, ACID transactions, and zero-downtime migrations.</p>
        <a href="#" class="btn btn-outline card-cta">View Syllabus</a>
      </article>

      <article class="card">
        <span class="tag">Module 01–60</span>
        <h2>Web, HTTP &amp; CSS</h2>
        <p>Networking, REST APIs, TLS security, semantic HTML, and responsive layouts.</p>
        <a href="#" class="btn btn-outline card-cta">View Syllabus</a>
      </article>
    </div>
  </main>

  <footer class="site-footer" id="support">
    <p>&copy; 2026 BookNest Academy</p>
  </footer>
</body>
</html>
```

---

## Step 2: Create `flex-lab/styles.css`

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  font-family: system-ui, -apple-system, sans-serif;
  line-height: 1.6;
  color: #0f172a;
  background-color: #f8fafc;
}

/* 1. Flexible Navbar (no fixed widths!) */
.site-header {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 1rem 1.5rem;
  padding: 1rem 1.5rem;
  background-color: #ffffff;
  border-bottom: 1px solid #e2e8f0;
}

.brand {
  font-size: 1.25rem;
  font-weight: 700;
  color: #0f172a;
  text-decoration: none;
  margin-right: auto;
}

.nav-list {
  display: flex;
  flex-wrap: wrap;
  list-style: none;
  margin: 0;
  padding: 0;
  gap: 0.75rem 1.25rem;
}

.nav-list a {
  text-decoration: none;
  color: #334155;
  font-weight: 500;
}

.nav-list a[aria-current="page"] {
  color: #1d4ed8;
  font-weight: 700;
}

/* 2. Sticky main content wrapper */
.container {
  flex: 1;
  width: 100%;
  max-width: 1100px;
  margin-inline: auto;
  padding: 2rem 1.5rem;
}

/* 3. Responsive Flex Card Layout (NO fixed widths!) */
.card-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 1.5rem;
  margin-top: 1.5rem;
}

.card {
  flex: 1 1 260px;          /* Wraps automatically below 260px, grows equally on each row */
  min-width: 0;             /* Prevents long unbroken words from causing horizontal scroll */
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  padding: 1.5rem;
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgb(15 23 42 / 0.06);
}

.card h2 {
  margin: 0;
  font-size: 1.25rem;
}

.card p {
  margin: 0;
  color: #475569;
}

.tag {
  width: fit-content;
  font-size: 0.8rem;
  font-weight: 600;
  padding: 0.2rem 0.65rem;
  border-radius: 9999px;
  background-color: #dbeafe;
  color: #1e40af;
}

/* 4. Buttons & Bottom-Aligned CTAs */
.btn {
  display: inline-block;
  width: fit-content;
  padding: 0.55rem 1.1rem;
  border-radius: 8px;
  text-decoration: none;
  font-weight: 600;
}

.btn-primary {
  background-color: #1d4ed8;
  color: #ffffff;
  flex-shrink: 0;
}

.btn-outline {
  border: 2px solid #1d4ed8;
  color: #1d4ed8;
}

.card-cta {
  margin-top: auto; /* Pushes every button cleanly to the bottom of its card! */
}

a:focus-visible {
  outline: 3px solid #d97706;
  outline-offset: 3px;
}

.site-footer {
  text-align: center;
  padding: 1rem;
  border-top: 1px solid #e2e8f0;
  color: #475569;
  font-size: 0.875rem;
}
```

---

## Step 3: Verify & Stress-Test in DevTools
1. Serve `flex-lab/` with `python -m http.server 8000` and open `http://localhost:8000`.
2. **Test 3 viewport widths** (`Ctrl + Shift + M` in DevTools):
   - **`1100px`:** All 3 cards sit side by side; all 3 `"View Syllabus"` buttons line up cleanly along the bottom even though the middle card has far more text!
   - **`680px`:** Two cards sit on Row 1, the 3rd card wraps cleanly to Row 2 and grows to fill cleanly.
   - **`360px`:** Navbar wraps neatly without horizontal scrollbars, and cards stack 1 per row.
3. **Keyboard test:** Press **`Tab`** repeatedly from top to bottom and verify visual focus order matches DOM order seamlessly.

## Quick revision
- **`flex: 1 1 260px` + `flex-wrap: wrap` + `min-width: 0`** creates fluid responsive card grids without hardcoded `px` card widths.
- **Sticky footer** (`body` flex column + `main { flex: 1 }`) + **pinned card buttons** (`margin-top: auto`) keep layouts balanced on any content length.
