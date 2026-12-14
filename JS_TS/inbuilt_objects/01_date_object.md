# 01. The `Date` Object

## Learning objectives
- Create **`Date`** instances cleanly across current time, Unix milliseconds, ISO-8601 strings, and numeric components (including JavaScript's **0-indexed months**).
- Read and mutate date components safely using **local vs. UTC getters/setters**, **auto-rollover**, and cloning (`new Date(existingDate)`).
- Format dates consistently with **`toISOString()`** and **`Intl.DateTimeFormat`**, and compare timestamps accurately.

---

## 1. How JavaScript Stores Dates

Internally, every `Date` instance stores a single integer: the number of **milliseconds** since the **Unix Epoch (`1970-01-01T00:00:00.000Z` UTC)**.

### Four Ways to Create a `Date`
```javascript
// 1. Current local date & time
const now = new Date();

// 2. From milliseconds since Unix epoch (watch out: some APIs return seconds -> multiply by 1000!)
const fromMs = new Date(1_765_440_000_000);

// 3. From ISO-8601 string (recommended string format!)
const utcDate = new Date("2026-12-11T10:30:00Z"); // 'Z' = UTC timezone
const localDate = new Date("2026-12-11T10:30:00"); // No 'Z' -> local timezone

// 4. From numeric parts: new Date(year, monthIndex, day, hours, minutes, seconds)
// ⚠️ CRUCIAL: monthIndex is 0-BASED (0 = Jan, 11 = Dec)!
const dec11 = new Date(2026, 11, 11, 16, 45, 0); // December 11, 2026 at 4:45 PM local
```

### Fast Timestamp Without Creating a `Date` Object
```javascript
const startedAt = Date.now(); // Returns current epoch milliseconds directly (number)
```
*(Useful for benchmarking elapsed duration: `const elapsedMs = Date.now() - startedAt;`.)*

---

## 2. Reading Components (Local vs. UTC)

| Method | Returns | Important Range / Note |
|---|---|---|
| `getFullYear()` | 4-digit year (`2026`) | Always use `getFullYear()`, NEVER deprecated `getYear()` |
| `getMonth()` | Month index **`0`–`11`** | Add `+ 1` when displaying to users (`11` = December!) |
| `getDate()` | Day of the month (`1`–`31`) | Actual calendar date (`11`) |
| `getDay()` | Day of the week **`0`–`6`** | **`0` = Sunday**, `1` = Monday ... `6` = Saturday! |
| `getHours()` / `getMinutes()` / `getSeconds()` | Local time parts | `0–23`, `0–59`, `0–59` |
| `getTime()` | Epoch milliseconds | Identical to `Number(date)` |
| `getTimezoneOffset()` | Minutes behind UTC | Example: IST (UTC+5:30) returns **`-330`**! |

*(Every getter has a UTC twin: `getUTCFullYear()`, `getUTCMonth()`, `getUTCDate()`, `getUTCHours()`, etc.)*

---

## 3. Mutability & Safe Date Arithmetic

### Watch Out: `Date` Objects Are Mutable!
Setter methods (`setDate`, `setMonth`, `setHours`) mutate the `Date` object **in place**. Always clone first (`new Date(original)`) when keeping the original date intact!

### Built-In Auto-Rollover
Setters automatically handle month and year boundaries cleanly:
```javascript
const start = new Date(2026, 11, 28); // Dec 28, 2026
const due = new Date(start);          // Clone so `start` stays untouched!

due.setDate(due.getDate() + 7);       // Rolls cleanly into Jan 4, 2027!
console.log(start.toDateString());    // Mon Dec 28 2026
console.log(due.toDateString());      // Mon Jan 04 2027
```

---

## 4. Formatting & Comparing Dates

### A. Formatting (`toISOString()` vs. `Intl.DateTimeFormat`)
```javascript
const d = new Date("2026-12-11T11:15:00Z");

// Storage / API transport format (always UTC)
console.log(d.toISOString()); // "2026-12-11T11:15:00.000Z"

// User-facing locale formatting
const formatter = new Intl.DateTimeFormat("en-IN", {
  dateStyle: "medium",
  timeStyle: "short",
  timeZone: "Asia/Kolkata",
});
console.log(formatter.format(d)); // "11 Dec 2026, 4:45 pm"
```

### B. Comparing Dates & Invalid Dates
Never compare two `Date` objects with `===` or `==` (`new Date(0) === new Date(0)` is `false` because they are separate object references!). Compare numeric timestamps with `.getTime()` or `<` / `>`:
```javascript
const a = new Date("2026-12-01T00:00:00Z");
const b = new Date("2026-12-11T00:00:00Z");

console.log(a.getTime() === b.getTime()); // false (compares numeric ms!)
const diffDays = (b - a) / (1000 * 60 * 60 * 24); // 10 days

// Checking invalid dates (`new Date("not-a-date")`)
const bad = new Date("invalid");
console.log(Number.isNaN(bad.getTime())); // true ✅
```

---

## Common mistakes
- Passing `12` for December in `new Date(2026, 12, 11)` — month index `12` rolls over into **January 2027**!
- Confusing **`getDate()`** (day of month `1–31`) with **`getDay()`** (day of week `0–6`).
- Comparing dates with `d1 === d2` (compares object memory references — use `d1.getTime() === d2.getTime()`!).
- Mutating an original `Date` accidentally with `.setDate()` instead of cloning via `new Date(orig)` first.
- Parsing date-only string `"2026-12-11"` expecting local midnight — ECMAScript parses `"YYYY-MM-DD"` as **UTC midnight**, which displays as the *previous evening* in US timezones!

## Practical exercise
1. Create a `Date` for `December 31, 2026` using numeric constructor arguments, clone it, add 5 days via `setDate()`, and log both dates.
2. Calculate the exact number of days remaining from today (`new Date()`) to `new Date("2027-01-01T00:00:00Z")` using millisecond subtraction.
3. Format a `Date` cleanly in both `toISOString()` and `Intl.DateTimeFormat("en-IN", { dateStyle: "full" })`.

## Knowledge check
1. Why does `new Date(2026, 0, 15)` represent January 15 instead of throwing an error?
2. What is the difference between `date.getDate()` and `date.getDay()`?
3. Why does `new Date("2026-12-11") === new Date("2026-12-11")` evaluate to `false`, and how should you compare two `Date` objects for equality?
4. How do you test whether a parsed `Date` instance is `"Invalid Date"`?
5. Why should you clone a `Date` (`new Date(d)`) before calling `.setDate()` or `.setHours()`?

## Quick revision
- `Date` wraps **Unix epoch milliseconds**; use **`Date.now()`** for raw timestamps and **ISO-8601 (`toISOString()`)** for APIs.
- Watch out for **0-indexed months (`getMonth()` `0–11`)** and **`getDay()` (`0–6`) vs. `getDate()` (`1–31`)**.
- Always **clone before mutating** with setters, compare via **`.getTime()`**, and format UI strings with **`Intl.DateTimeFormat`**.
