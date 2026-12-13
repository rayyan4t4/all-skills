---
name: debugging
description: Use when something is broken: an error, crash, wrong output, or 'it worked yesterday' problem.
---

# Debugging

## When to use
- An error, crash, or wrong result needs finding and fixing.
- A bug is intermittent or only happens in one environment.

## Workflow
1. Reproduce it first: the smallest input and steps that trigger it, every time. If you cannot reproduce it, you cannot prove you fixed it.
2. Read the actual error message and stack trace — the file, line, and value, not the summary.
3. Form a hypothesis, then test it with one change and one observation; change one thing at a time.
4. Check the usual suspects in order: wrong input/data, wrong version/config, wrong environment, recent change.
5. Use prints, logs, or a debugger to see the real values — never guess what a variable holds.
6. After the fix, re-run the reproduction and the surrounding tests; write down what the bug was and what fixed it.

## Deliverable
- The fix, plus the reproduction steps and a note of the root cause.
- Tests that now cover the bug, where possible.

## Pitfalls
- Changing three things at once and not knowing which one fixed it.
- Fixing the symptom (hiding the error) instead of the cause.
- 'It works on my machine' without checking the environment difference.

## Tools
- Logs, debugger, git bisect for 'worked yesterday' bugs.
