---
name: web-dev
description: Use when building a full website or web app: front end plus backend, database, and deployment.
---

# Web Development

## When to use
- Building a web app, tool site, dashboard, or API-backed site.
- Adding a backend, database, auth, or payments to a site.

## Workflow
1. Start from the user's actual need: who uses it, what they do, what data is stored. Keep the scope small.
2. Pick the simplest stack that fits: static site for content, a small framework (Flask/FastAPI/Next.js) when there is real logic.
3. Design the data first: what is stored, in what shape, and who can see or change it.
4. Build in thin slices: one working feature end to end, then the next — never a big-bang launch.
5. Validate all input on the server, never trust the client; hash passwords, use parameterised queries.
6. Test the happy path and the failures (bad input, no network, logged-out user) before deploying.

## Deliverable
- A working site/app with a README (how to run, where it is deployed).
- A short note on the stack, data model, and what is left out.

## Pitfalls
- Building a complex stack for a simple site; gold-plating before launch.
- Storing passwords in plain text or building SQL from user input.
- No validation — the app breaks or leaks on the first unexpected input.

## Tools
- Flask/FastAPI/Next.js, SQLite/Postgres, Vercel/Render for hosting.
