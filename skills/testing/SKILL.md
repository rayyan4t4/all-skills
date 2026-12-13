---
name: testing
description: Use when writing tests, checking quality, or verifying that software actually works as intended.
---

# Testing & QA

## When to use
- Writing unit, integration, or end-to-end tests.
- Verifying a feature or a fix before it ships.

## Workflow
1. Test the behaviour the user cares about, not the implementation details.
2. Cover: the happy path, the edge cases (empty, huge, invalid), and the failure modes (no network, bad input).
3. Write the test before the fix when fixing a bug — it should fail first, then pass.
4. Keep tests fast and independent: no test should depend on another test's result.
5. Run the full suite before shipping; a passing suite that was never run proves nothing.
6. For manual QA, write a checklist of steps and expected results, and record what actually happened.

## Deliverable
- Tests (automated) or a QA checklist with pass/fail results.
- A note on what is covered and what is not.

## Pitfalls
- Tests that only test the happy path.
- Tests that depend on the network, the clock, or each other — flaky and ignored.
- No test for the bug that was just fixed — it will come back.

## Tools
- pytest/Jest/Vitest, Playwright for end-to-end, coverage tools.
