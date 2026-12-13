# Contributing to all-skills

## Adding a new skill
1. Create `skills/<skill-name>/SKILL.md` with frontmatter (`name` + a
   one-line `description` that says when to use it) and a practical playbook:
   When to use, Workflow, Output, Pitfalls. No stubs — every skill must be
   usable standalone.
2. Add a row to `skills/INDEX.md` (name, one-line use, trigger keywords, path).
3. Add the skill to the routing table in the root `SKILL.md` and to the table
   in `README.md`.
4. If the skill genuinely needs a helper, put it in
   `skills/<skill-name>/scripts/` and document it in the SKILL.md.

## Style
- Original wording. Do not copy other projects' skill files verbatim.
- Short, actionable steps over theory. Name the deliverable and how to verify it.
- Keep each SKILL.md focused: one domain, 30–60 lines is usually enough.

## Pull requests
- One skill (or one fix) per PR, with a short description of what task it helps with.
- Test the skill by running a real task with it before submitting.
