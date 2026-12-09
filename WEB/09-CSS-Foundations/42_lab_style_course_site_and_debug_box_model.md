# 42. Lab — Style the HTML Course Website and Debug Cascade & Box-Model Issues

## Learning objectives
- Attach an external stylesheet (`css/styles.css`) to the multi-page `course-site/` built in Module 36.
- Practice **selectors**, **specificity**, **`box-sizing: border-box`**, **positioning**, and **table overflow**.
- Intentionally reproduce and debug common **cascade** and **box-model** bugs in Browser DevTools.

---

## Step 1: Create `course-site/css/styles.css`
Inside your `course-site/` folder from Module 36, create `css/styles.css`:

```css
/* 1. Box-model reset */
*,
*::before,
*::after {
  box-sizing: border-box;
}

/* 2. Base inherited styles */
body {
  margin: 0;
  font-family: system-ui, -apple-system, sans-serif;
  line-height: 1.6;
  color: #1e293b;
  background-color: #f8fafc;
}

/* 3. Centered page container */
header,
main,
footer {
  max-width: 900px;
  margin-inline: auto;
  padding-inline: 1.25rem;
}

/* 4. Navigation styling with descendant & attribute selectors */
nav ul {
  list-style: none;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

nav a {
  text-decoration: none;
  color: #1d4ed8;
  padding: 0.35rem 0.75rem;
  border-radius: 6px;
}

nav a:hover {
  background-color: #dbeafe;
}

nav a[aria-current="page"] {
  background-color: #1d4ed8;
  color: #ffffff;
  font-weight: 600;
}

/* 5. Cards and sections */
section {
  background-color: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 1.25rem;
  margin-block: 1.25rem;
}

/* 6. Accessible table styling */
table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 0.75rem;
}

caption {
  font-weight: 700;
  text-align: left;
  margin-bottom: 0.5rem;
}

th,
td {
  border: 1px solid #cbd5e1;
  padding: 0.65rem 0.85rem;
  text-align: left;
}

thead th {
  background-color: #1e293b;
  color: #ffffff;
}

tbody tr:nth-child(even) {
  background-color: #f1f5f9;
}
```

---

## Step 2: Link `styles.css` in All 4 HTML Pages
Add the stylesheet `<link>` inside `<head>` on every page (notice relative path differences!):
- In `index.html` and `contact.html`:
  ```html
  <link rel="stylesheet" href="css/styles.css" />
  ```
- In `courses/python.html` and `courses/mongodb.html`:
  ```html
  <link rel="stylesheet" href="../css/styles.css" />
  ```

Serve with `python -m http.server 8000` inside `course-site/` and verify every page loads styled (`200 OK` for `styles.css` in Network tab!).

---

## Step 3: Debug Cascade & Box-Model Bugs (Hands-On)

### Bug Lab A: Specificity Conflict
1. Add these two rules to `styles.css`:
   ```css
   nav a { color: red; }
   a { color: green; }
   ```
2. Refresh and inspect a nav link in **DevTools → Elements → Styles**.
   - **Observe:** `nav a` (`0, 0, 2`) stays red and **crosses out** `a` (`0, 0, 1`) even though `a` came *after* `nav a`!
3. Remove those two test lines once observed.

### Bug Lab B: Missing `box-sizing: border-box` Overflow
1. Temporarily create two side-by-side test boxes (`display: inline-block; width: 50%; padding: 20px; border: 2px solid black;`) inside a container with `box-sizing: content-box`.
2. **Observe in DevTools Computed tab:** Total width of each box becomes `50% + 44px`, forcing the second box onto the next line!
3. Restore `box-sizing: border-box` (remember inline-block whitespace gap or switch to Flexbox!) and verify the exact box dimensions in DevTools' visual box diagram.

### Bug Lab C: Missing Parent `position: relative`
1. Add `<span class="badge">Updated</span>` inside `<section id="overview">` and style `.badge { position: absolute; top: 8px; right: 8px; }`.
2. Before adding `position: relative` to `section`, watch `.badge` jump to the top-right corner of the **entire browser window**!
3. Add `position: relative;` to `section` and see `.badge` snap cleanly inside `#overview`.

---

## Lab Questions to Answer
1. Why did `courses/python.html` require `../css/styles.css` instead of `css/styles.css`?
2. In DevTools **Styles**, what does a struck-through CSS declaration tell you?
3. What happened in Bug Lab B before and after `box-sizing: border-box`?
4. Why did `.badge` jump to the corner of the page before adding `position: relative` to `section`?

## Quick revision
- Use consistent relative paths (`css/styles.css` vs `../css/styles.css`) across multi-page folders.
- Debug **specificity** with DevTools' struck-through rule list and **dimensions** with the DevTools Box Model inspector.
