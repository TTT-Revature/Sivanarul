# 63. Starter Document, Viewport Settings, Reboot, and Browser Support Checks

## Learning objectives
- Assemble a complete, valid **Bootstrap 5 HTML5 starter document** with required `<!doctype html>` and `<meta name="viewport">` settings.
- Understand what **Bootstrap Reboot** normalizes automatically on elements (`box-sizing`, headings, paragraphs, lists, tables, and forms).
- Verify Bootstrap 5's **browser & device support matrix** (`.browserslistrc`) and perform quick compatibility checks in DevTools.

---

## 1. The Official Bootstrap 5 Starter Document

Every Bootstrap 5 page starts with a clean HTML5 skeleton so browsers run in **Standards Mode** and mobile viewports measure CSS pixels accurately:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>BookNest Academy — Bootstrap Starter</title>
    <link
      href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
      rel="stylesheet"
      integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
      crossorigin="anonymous"
    />
  </head>
  <body>
    <main class="container py-4">
      <h1>Hello, BookNest!</h1>
      <p>Bootstrap 5 starter template with Reboot and responsive viewport.</p>
    </main>

    <script
      src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/js/bootstrap.bundle.min.js"
      integrity="sha384-WyOxWvTyr1QaMPfiPJSv76iReVthorl5uWlFtZPyK0IEB0hGzo9y5Bp9mYanr8Bu"
      crossorigin="anonymous"
    ></script>
  </body>
</html>
```

### Mandatory Requirements in the Starter Template
1. **`<!doctype html>`:** Required at line 1. Without it, browsers fall back to **Quirks Mode** and break Bootstrap's Flexbox, Grid, and box-model sizing.
2. **`<html lang="en">`:** Declares document language for screen readers, hyphenation, and search engines.
3. **`<meta charset="utf-8" />`:** Prevents character encoding glitches (`₹`, `—`, emojis).
4. **`<meta name="viewport" content="width=device-width, initial-scale=1" />`:** Mandatory for Bootstrap's mobile-first breakpoints (`sm`, `md`, `lg`, `xl`, `xxl`) to activate on phones instead of zooming out to a `~980px` virtual canvas. *(Never add `user-scalable=no` or `maximum-scale=1`, which block pinch-zoom accessibility!)*

---

## 2. What Is Bootstrap Reboot?

Different browsers ship slightly different default **User-Agent stylesheets** (Chrome vs. Firefox vs. Safari margin sizes, form input heights, heading sizes). **Reboot** builds on **Normalize.css** to establish one clean, opinionated baseline across all browsers using element selectors alone (zero extra classes required!).

### Key Things Reboot Automatically Changes

| Element / Feature | Plain Browser Default | Bootstrap Reboot Behavior |
|---|---|---|
| **Box model** | `content-box` (width excludes padding & border) | **`box-sizing: border-box`** globally on `*, *::before, *::after` |
| **Root & `<body>`** | `body { margin: 8px; }`, serif font (`Times New Roman`) | **`margin: 0`**, native system sans-serif stack (`system-ui`), `1rem` (`16px`) base font, `line-height: 1.5` |
| **Headings & Paragraphs** | Both `margin-top` and `margin-bottom` (causes margin collapse quirks) | **`margin-top: 0`** removed! Uses bottom margins only (`margin-bottom: 0.5rem` on headings, `1rem` on `<p>`) |
| **`<ul>`, `<ol>`, `<dl>`** | Both top and bottom `1em` margin | **`margin-top: 0`**, keeps `margin-bottom: 1rem`; nested lists drop bottom margin (`0`) |
| **`<table>`** | Spaced cell borders (`border-collapse: separate`) | `border-collapse: collapse`, clean minimal baseline until you add `.table` |
| **Form elements (`<button>`, `<input>`)** | Browsers ignore parent font-family/font-size | `margin: 0; font-family: inherit; font-size: inherit; line-height: inherit;` |
| **Clickable `<button>` / `[role="button"]`** | Default arrow cursor on some elements | `cursor: pointer;` on non-disabled buttons |

```text
Plain HTML Margin Model:          Bootstrap Reboot Margin Model:
  [ top margin ]                    (margin-top: 0 everywhere)
  <h1>Heading</h1>                  <h1>Heading</h1>
  [ collapsing margin ]             [ clean margin-bottom: 0.5rem ]
  <p>Paragraph</p>                  <p>Paragraph</p>
  [ bottom margin ]                 [ clean margin-bottom: 1rem ]
```

### Why Removing `margin-top` Matters
When components only push downward with `margin-bottom`, two adjacent elements never fight over vertical margin collapsing — predicting exact card or section padding becomes effortless!

---

## 3. Browser & Device Support Matrix (Bootstrap 5.3)

Bootstrap 5 targets modern evergreen browsers and drops legacy workarounds (no more CSS hacks or polyfills for Internet Explorer!).

### Supported Browsers (`.browserslistrc`)
Bootstrap compiles its CSS prefixes (`Autoprefixer`) against an explicit `.browserslistrc` configuration:

```text
>= 0.5%
last 2 major versions
not dead
Chrome >= 60
Firefox >= 60
Firefox ESR
iOS >= 12
Safari >= 12
not Explorer <= 11
not kaios <= 2.5
```

| Platform | Officially Supported | Explicitly Unsupported |
|---|---|---|
| **Desktop** | Latest Chrome, Firefox (+ Firefox ESR), Edge, Safari, Opera (Windows & macOS) | **Internet Explorer 11 and older** |
| **Mobile** | Android 6.0+ (Chrome/WebView), iOS 12+ (Safari & Chrome on iOS) | Proxy / data-saver browsers (Opera Mini, UC Browser Mini, Amazon Silk) |

### Practical Browser Support Checks
Because Bootstrap 5 relies heavily on **CSS Custom Properties (`--bs-*`)**, **Flexbox**, **CSS Grid**, and **ES6+ JavaScript** (`class`, `const`, `addEventListener`):
1. **Check DevTools Computed & Console:** Ensure zero `SyntaxError` or `CSS property ignored` warnings when testing in Chrome, Firefox, and Edge/Safari.
2. **Check Compatibility with Quirks Mode Audit:** In Chrome DevTools **Elements** panel, check `document.compatMode` in Console — it MUST return **`"CSS1Compat"`** (Standards Mode), never `"BackCompat"` (Quirks Mode!).
3. **Verify Viewport Emulation:** Toggle **Device Toolbar (`Ctrl + Shift + M`)** and confirm `<meta name="viewport">` reports the phone's logical width (`375px` / `390px`), not `980px`.
4. **Verify CSS Variable Support (Fallback Check):** Modern targets in `.browserslistrc` all support CSS Custom Properties natively; if an old embedded WebView fails to render colors, inspect `:root` in DevTools Styles to see whether `--bs-primary` resolves cleanly.

---

## Common mistakes
- Omitting `<!doctype html>` at the top of the file — triggers `"BackCompat"` Quirks Mode and breaks Bootstrap box sizing and grids.
- Leaving out `<meta name="viewport" content="width=device-width, initial-scale=1">` — prevents Bootstrap's responsive utilities and breakpoints from switching cleanly on mobile phones.
- Adding custom CSS *above* Reboot or fighting `body { margin: 8px; }` assumptions when Reboot already sets `margin: 0` and `box-sizing: border-box`.
- Writing a project requirement that still demands **Internet Explorer 11** support while selecting Bootstrap 5 (IE 11 is unsupported in Bootstrap 5; use Bootstrap 4 only for legacy IE constraints).

## Practical exercise
1. Build a minimal `starter.html` with `<!doctype html>`, `<meta name="viewport">`, and Bootstrap 5.3 CSS/JS CDN.
2. Open DevTools **Console** and run:
   - `document.compatMode` (confirm `"CSS1Compat"`).
   - `getComputedStyle(document.body).boxSizing` and `getComputedStyle(document.querySelector('h1')).marginTop` (observe Reboot's `0px` top margin and `border-box`!).
3. Temporarily delete `<!doctype html>` and `<meta name="viewport">`, reload in Device Toolbar (`375px`), and see `document.compatMode` switch to `"BackCompat"` and mobile text shrink! Restore both immediately.

## Knowledge check
1. Which four lines inside `<head>` and line 1 are essential in every Bootstrap 5 starter HTML document?
2. What does `document.compatMode === "CSS1Compat"` confirm?
3. Name four things **Bootstrap Reboot** resets or normalizes automatically without adding any CSS classes.
4. Why does Reboot strip `margin-top` from headings and paragraphs?
5. Is Internet Explorer 11 supported by Bootstrap 5.3? Which mobile browser category is explicitly unsupported?

## Quick revision
- Every Bootstrap 5 starter needs **`<!doctype html>`**, **`lang`**, **`charset="utf-8"`**, and **`<meta name="viewport" content="width=device-width, initial-scale=1">`**.
- **Reboot** builds on Normalize.css to give uniform **`box-sizing: border-box`**, zero body margins, clean **`margin-bottom`-only** vertical spacing, and inherited form typography.
- Bootstrap 5 supports **modern evergreen browsers** (Chrome >= 60, Firefox >= 60, Safari/iOS >= 12, Edge) and drops **IE 11** and proxy browsers.
