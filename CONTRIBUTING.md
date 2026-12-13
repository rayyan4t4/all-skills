# Contributing to all-skills

## What this repo is

Every skill here is **vendored verbatim from its upstream author** — a real,
famous, widely-used prebuilt skill. We do not write skills ourselves.

## Adding a new skill

1. Find a real prebuilt skill in a famous upstream collection. It must be
   MIT, Apache-2.0, or CC0 licensed — check the skill folder's own license
   file, not just the repo README. Do not vendor from a repo with no license
   file, and never from a share-alike (CC-BY-SA) collection.
2. Copy the skill folder **verbatim** from upstream into
   `skills/<skill-name>/`, including any `references/` or `scripts/` subfolders
   the SKILL.md needs. Do not edit the copied content.
3. Add a row to `SOURCES.md` (skill name, upstream repo URL, upstream path,
   license, date vendored).
4. Add an entry to **both** registry files — `skills/INDEX.md` and
   `skills/index.json` — with name, description (from the upstream
   frontmatter), trigger keywords, when to use, when NOT to use, and path.
5. Add the skill to the routing table in the root `SKILL.md`. The README's
   category table only needs a touch if the skill starts a new category or
   changes a count — it lists categories and examples, not every skill.

## Updating a skill

Pull the latest version from upstream and replace the folder contents
verbatim. Update the date in `SOURCES.md`. Do not hand-edit a vendored skill
to "improve" it — if upstream is wrong, fix it upstream or pick a different
skill.

## Pull requests

- One skill (or one fix) per PR, naming the upstream repo and license.
- Test by installing with `npx @rayyan4t4/all-skills --dry-run` and checking
  the skill appears in `--list`.
