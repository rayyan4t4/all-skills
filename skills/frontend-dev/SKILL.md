---
name: frontend-dev
description: Use when building or fixing a website front end with HTML, CSS, JavaScript, or a framework such as React, Vue, or Next.js.
---

# Frontend Development

## When to use
- Building a site, page, or interactive component.
- Making a site responsive, fast, or accessible.
- Fixing layout, styling, or browser bugs.

## Workflow
1. Confirm the stack already in use; never introduce a new framework for one page.
2. Build mobile-first: base styles for small screens, then add breakpoints (640/768/1024px).
3. Keep structure (HTML), style (CSS), and behaviour (JS) separate; use semantic tags (header, nav, main, button).
4. Make it fast: optimise images, avoid huge libraries for small jobs, lazy-load below the fold.
5. Make it accessible: real <button> and <a>, labels on inputs, alt text, visible focus, colour never the only signal.
6. Test in a real browser at 360px, 768px, and 1280px, and with JS disabled if the page must still read.

## Deliverable
- Working page(s) plus a short note on how to run and test them.
- A list of what was checked (sizes, browsers, accessibility).

## Pitfalls
- Pixel-perfect on one screen size, broken on all others.
- Copy-pasting a heavy component library for a one-line feature.
- Inline styles and !important everywhere — unmaintainable within weeks.

## Tools
- HTML/CSS/JS, React/Next.js, Tailwind, Vite, browser DevTools.
