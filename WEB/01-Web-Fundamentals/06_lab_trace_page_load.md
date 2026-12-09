# 06. Lab — Trace a Page Load and Identify Document, Stylesheet, Script, and Image Requests

## Learning objectives
- Run a local multi-asset page and observe a full browser page load inside **DevTools → Network**.
- Distinguish **Document**, **Stylesheet**, **Script**, and **Image** requests by their headers, `Initiator`, and DevTools filter types.
- Observe how blocking scripts, missing files (`404`), and cached reloads appear in the waterfall.

---

## Lab Setup
Create a practice folder `lab-page-trace/` with 4 files:

### 1. `index.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>BookNest Trace Lab</title>
  <link rel="stylesheet" href="css/styles.css" />
  <script src="js/app.js" defer></script>
</head>
<body>
  <header>
    <img src="images/logo.svg" alt="BookNest Logo" width="60" />
    <h1>BookNest Storefront</h1>
  </header>
  <p id="status">Loading...</p>
</body>
</html>
```

### 2. `css/styles.css`
```css
body {
  font-family: system-ui, sans-serif;
  max-width: 720px;
  margin: 2rem auto;
  background-color: #f8fafc;
}
header {
  display: flex;
  align-items: center;
  gap: 1rem;
}
```

### 3. `js/app.js`
```javascript
document.getElementById("status").textContent = "Catalog ready (JS executed!)";
console.log("app.js executed after DOM parsing");
```

### 4. `images/logo.svg`
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="12" fill="#2563eb" />
  <text x="50%" y="56%" text-anchor="middle" fill="#ffffff" font-size="28" font-family="sans-serif">B</text>
</svg>
```

---

## Step-by-Step Lab Procedure

### Step 1: Start the server and open DevTools
1. In your terminal inside `lab-page-trace/`:
   ```powershell
   python -m http.server 8000
   ```
2. Open Chrome/Edge, press **`F12`** to open DevTools, and click the **Network** tab.
3. Check **Disable cache** at the top of the Network tab.
4. Visit `http://localhost:8000`.

### Step 2: Inspect every request in the Network table
You should see **4 main requests** (plus possibly `/favicon.ico`):

| Order | Request URL | Type Filter | `Content-Type` Response Header | Initiator |
|---|---|---|---|---|
| 1 | `http://localhost:8000/` | `Doc` (`document`) | `text/html` | Other (Address bar) |
| 2 | `.../css/styles.css` | `CSS` (`stylesheet`) | `text/css` | `index.html` (line 6) |
| 3 | `.../js/app.js` | `JS` (`script`) | `text/javascript` | `index.html` (line 7) |
| 4 | `.../images/logo.svg` | `Img` (`image`) | `image/svg+xml` | `index.html` (line 11) |

Click each row and examine:
- **Headers tab:** Check `Request URL`, `Request Method` (`GET`), `Status Code` (`200 OK`), and `Response Headers -> Content-Type`.
- **Initiator tab:** Trace the dependency chain showing `index.html` triggered `styles.css`, `app.js`, and `logo.svg`.
- **Timing tab:** Notice why `styles.css`, `app.js`, and `logo.svg` start only **after** `index.html` starts arriving!

### Step 3: Test a broken asset (`404`)
1. Temporarily rename `images/logo.svg` to `images/logo-old.svg` (or change `<img src="images/missing.svg">`).
2. Refresh (`Ctrl + R`).
3. Watch `/images/missing.svg` turn red with **`404 File not found`**, while `index.html`, `styles.css`, and `app.js` still succeed (`200`).
4. Fix the filename back to `logo.svg`.

### Step 4: Observe HTTP Caching (`304 Not Modified`)
1. **Uncheck** `Disable cache` in DevTools.
2. Refresh normally (`Ctrl + R`).
3. Check the **Status** and **Size** columns — you'll see **`304 Not Modified`** or **`(memory cache)` / `(disk cache)`** instead of downloading full bytes again!

---

## Lab Questions to Answer
1. Which request arrived first, and why couldn't `styles.css` start before it?
2. What `Content-Type` header did the server return for `.html`, `.css`, `.js`, and `.svg`?
3. What happened in the **Network** tab when an image path was misspelled?
4. What changed in the **Size** and **Status** columns when `Disable cache` was unchecked?

## Quick revision
- Every page load begins with a `document` (`text/html`) request, whose **Initiator** tree triggers `stylesheet`, `script`, and `image` sub-requests.
- **DevTools → Network** proves exact request order, `Content-Type`, failures (`404`), and caching (`304`).
