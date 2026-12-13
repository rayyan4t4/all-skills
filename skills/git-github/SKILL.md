---
name: git-github
description: Use when working with git or GitHub: commits, branches, pull requests, merge conflicts, or repos.
---

# Git & GitHub

## When to use
- Committing, branching, merging, or fixing a git problem.
- Creating or managing a GitHub repo, PR, or issue.

## Workflow
1. Commit small and often, with a message that says what and why ('fix login crash on empty password').
2. Branch per feature/fix; never commit directly to main on a shared repo.
3. Pull before you push; resolve conflicts by understanding both sides, not by picking one blindly.
4. Never commit secrets, keys, .env files, or large binaries — use .gitignore and check with git status first.
5. For PRs: small, focused, with a description of what changed and how to test it.
6. If history is broken, stop and inspect (git log/status) before force-pushing anything.

## Deliverable
- Clean commits / PR on the right branch, with a clear message.
- A note on what was merged and what is still open.

## Pitfalls
- One giant commit with everything ('updates'); force-pushing to a shared branch.
- Committing secrets or binaries to the repo.
- Resolving a conflict by deleting the other side's work.

## Tools
- git CLI, GitHub web UI / gh CLI. Note: some GitHub Apps cannot create repos — create the repo in the browser first.
