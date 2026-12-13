---
name: code-review
description: Use when reviewing code for quality, security, readability, and maintainability before it ships.
---

# Code Review

## When to use
- Reviewing a pull request, a file, or a whole project.
- Checking code for bugs, security holes, or bad practice.

## Workflow
1. Read the code as a user of it first: what does it claim to do, and does it?
2. Check correctness: edge cases, error handling, off-by-one, null/empty input.
3. Check security: user input into queries/commands, secrets, auth checks, unsafe deserialisation.
4. Check readability: names that explain, functions that do one thing, no dead code or copy-paste blocks.
5. Check tests: does the change have a test, and do the tests actually cover the new behaviour?
6. Give findings in order: blockers (wrong/insecure), then improvements, then nits. Suggest the fix, don't just complain.

## Deliverable
- A review: blockers, improvements, and nits, each with file/line and a suggested fix.
- A verdict: ship, ship with fixes, or needs work.

## Pitfalls
- Nitpicking style while missing a security hole.
- Reviewing without running the code or its tests.
- Vague feedback ('this is bad') with no concrete suggestion.
