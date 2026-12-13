---
name: python-dev
description: Use when writing, fixing, or improving a Python script, tool, or automation.
---

# Python Development

## When to use
- Writing a script, automation, scraper, or small tool in Python.
- Fixing or extending existing Python code.

## Workflow
1. Clarify input, output, and the edge cases (empty input, bad data, missing files) before writing code.
2. Write small functions with clear names; one function, one job; no extra comments, only the code asked for.
3. Handle errors explicitly: validate input, catch expected failures, and fail with a clear message.
4. Use the standard library first; add a dependency only when it saves real work, and pin it.
5. Test with real inputs, including the awkward ones (empty file, huge file, weird characters).
6. Run it end to end and show the actual output before calling it done.

## Deliverable
- Working Python code (file or snippet) that runs, plus how to run it.
- A short note on inputs, outputs, and what was tested.

## Pitfalls
- No error handling — the script dies on the first bad row.
- Hard-coded paths and secrets in the code; use arguments or environment variables.
- A 200-line function that does everything and cannot be tested.

## Tools
- Python 3, pip/venv, requests, pandas, pytest.
