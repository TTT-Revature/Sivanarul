# 05. Web Development Setup — Editor, Project Folders, Local Server, and Browser DevTools

## Learning objectives
- Set up a clean web project folder structure.
- Understand why you should serve static/web files through a **local HTTP server** instead of `file://` URLs.
- Use **Browser DevTools** (`Elements`, `Console`, `Network`, `Application`) effectively during development.

---

## 1. Code Editor & Project Folder Structure
A clean editor (such as **VS Code**) paired with predictable folders keeps HTML, CSS, JS, and assets easy to locate and serve:

```text
my-web-app/
├── index.html          # Main entry HTML page served at "/"
├── css/
│   └── styles.css      # Page styling
├── js/
│   └── app.js          # Client-side JavaScript logic
├── images/
│   └── logo.png        # Static image assets
└── README.md
```

**Good habits:**
- Keep filenames **lowercase without spaces** (`styles.css`, not `My Styles.css`).
- Name the root HTML entry page **`index.html`** — every web server automatically looks for `index.html` when visiting `/`.
- Reference assets using root-relative or relative paths cleanly (`/css/styles.css` or `css/styles.css`).

---

## 2. Why Use a Local Server Instead of Opening `index.html` (`file://`)?
Double-clicking `index.html` opens it as `file:///C:/Users/.../index.html`. While basic HTML works, **`file://` breaks real web behavior**:
- `fetch()` requests to local JSON files or APIs are blocked by **CORS / origin null** restrictions (`Origin: null`).
- Root-relative paths like `/css/styles.css` point to `C:\css\styles.css` instead of your project folder!
- ES Modules (`<script type="module">`) and cookies do not behave like real HTTP origins.

### Starting a quick local server in 5 seconds (Python built-in!)
Inside your project folder (`my-web-app/`):

```powershell
# Serves the current folder at http://localhost:8000
python -m http.server 8000
```

Or using VS Code's **Live Server** extension (auto-reloads on save).
Now visit `http://localhost:8000` in your browser! *(Press `Ctrl + C` in the terminal to stop the server.)*

---

## 3. Essential Browser DevTools Panels
Open DevTools anytime in Chrome / Edge / Firefox with **`F12`** or **`Ctrl + Shift + I`** (Windows) / **`Cmd + Option + I`** (Mac):

| Panel | What You Use It For |
|---|---|
| **Elements** | Inspect live DOM HTML, edit text, toggle CSS rules in real time |
| **Console** | View `console.log()` output, JavaScript runtime errors, test JS snippets |
| **Network** | Watch every HTTP request, status code (`200`, `404`), headers, JSON payloads, and timing |
| **Application** | Inspect `Cookies`, `localStorage`, `sessionStorage`, and cache |
| **Sources** | Set JS breakpoints and step through code line by line |

### Essential Network Tab Tips
- Check **"Disable cache"** (while DevTools is open) so you don't accidentally test stale CSS/JS files.
- Check **"Preserve log"** if a form submit or redirect navigates to a new page so earlier requests aren't wiped.
- Filter by **`Fetch/XHR`**, **`Doc`**, **`CSS`**, **`JS`**, or **`Img`** to cut through noise quickly.

---

## 4. Mini Practice: Verify Your Setup
1. Create a tiny `demo-site/` folder with:
   - `index.html`:
     ```html
     <!DOCTYPE html>
     <html lang="en">
     <head>
       <meta charset="UTF-8" />
       <title>BookNest Local Demo</title>
       <link rel="stylesheet" href="styles.css" />
     </head>
     <body>
       <h1>BookNest Local Server Works!</h1>
       <script src="app.js" defer></script>
     </body>
     </html>
     ```
   - `styles.css`: `body { font-family: sans-serif; padding: 2rem; }`
   - `app.js`: `console.log("Loaded from http://localhost:8000");`
2. Run `python -m http.server 8000` inside `demo-site/` and open `http://localhost:8000`.
3. Open DevTools (`F12`) → check **Console** for the log message and **Network** for `200 OK` on `index.html`, `styles.css`, and `app.js`.

## Common mistakes
- Opening `index.html` via `file://` and wondering why `fetch("./data.json")` fails with CORS errors.
- Running `python -m http.server` in the wrong parent directory so `/styles.css` returns `404 Not Found`.
- Testing CSS/JS edits without **"Disable cache"** enabled in DevTools and thinking code changes didn't take effect.

## Practical exercise
1. Launch `python -m http.server 8000` in a temporary test folder with `index.html`, `styles.css`, and `app.js`.
2. Intentionally misspell `<link rel="stylesheet" href="style.css">` and observe the red `404` entry in the DevTools **Network** tab.
3. Inspect the DOM inside the **Elements** tab and change the `<h1>` color live in the Styles pane.

## Knowledge check
1. Why is `index.html` treated specially by web servers?
2. Give two reasons why serving via `http://localhost:8000` is better than opening a file via `file://`.
3. Which DevTools tab shows HTTP status codes, headers, and request timing?
4. What does checking **Disable cache** in DevTools Network do?
5. Which command starts a zero-dependency local HTTP server using Python?

## Quick revision
- Organize assets cleanly (`index.html`, `css/`, `js/`, `images/`).
- Serve via a local HTTP server (`python -m http.server 8000`) so origins, paths, and `fetch()` behave realistically.
- Master DevTools **Elements**, **Console**, **Network**, and **Application** tabs.
