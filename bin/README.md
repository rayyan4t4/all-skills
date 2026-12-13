# bin/ — the npx installer

This folder holds the installer that `npx @rayyanstein/all-skills` runs.
It is plain Node.js, no dependencies, Node >= 18.

## Files

- `install.js` — the installer (declared as the `all-skills` bin in
  `package.json`). Run it with `node bin/install.js --help` from a checkout,
  or `npx @rayyanstein/all-skills` once the package is published on npm.

## What it installs, per target directory

```
<target>/
  all-skills/
    SKILL.md                  <- the @all-skills router (repo root SKILL.md)
    skills/
      INDEX.md                <- registry, human-readable
      index.json              <- registry, machine-readable
      <name>/SKILL.md         <- all 312 skills, inside the router folder
  <name>/SKILL.md             <- each skill on its own, usable directly
```

The router folder keeps the repo layout (`SKILL.md` + `skills/INDEX.md`),
so the router's relative path `skills/INDEX.md` still works after install.
The top-level copies exist so a user can also call one skill by name.

## Targets

- `claude` — `~/.claude/skills` (Claude Code)
- `codex` — `~/.codex/skills` (Codex)
- `muse` — `~/.muse/skills` (Muse / generic agent)
- `antigravity` — `~/.gemini/config/skills` (Google Antigravity, all projects)
- `all` — all of the above
- `custom` — `--dir <path>`, any agent with a skills folder

### Antigravity path — read this

Antigravity's global skills path is `~/.gemini/config/skills/` — the path
shared by the Antigravity App, CLI and IDE, and the one Google's own codelab
leads with. That is the path this installer uses, and it is the
best-supported location, **not** a path verified against Antigravity's live
official docs: Google's docs disagree with each other on surface-specific
paths (the IDE also still reads the legacy `~/.gemini/antigravity/skills/`,
the CLI also reads `~/.gemini/antigravity-cli/skills/` and
`~/.gemini/skills/`), and `~/.antigravity/skills` is **not** a documented
Antigravity path — do not use it. If Antigravity does not pick the skills up
from `~/.gemini/config/skills/`, use the per-project fallback instead:

```bash
npx @rayyanstein/all-skills --dir <your-project>/.agents/skills
```

`.agents/skills` (plural) is the workspace path every Antigravity surface
reads; `.agent/skills` (singular) is the legacy form it still supports.

Default (no `--target`): every target directory that already exists on the
machine. If none exist, Claude Code's path is used and the installer says so.

## Safety

- Only writes inside the target skill folders (`all-skills/` and `<name>/`).
- Never deletes anything.
- Without `--force`, files already identical to the package copy are skipped.
- `--dry-run` prints what would be copied and changes nothing.
- `--list` prints the skills that would be installed, then exits.
- Missing source files fail loudly before anything is copied.

## For contributors

- Adding a skill? The installer reads skill names from
  `skills/index.json` (falling back to scanning `skills/`), so a skill
  added to the registry is installed automatically — no installer change.
- Keep this installer dependency-free: it must work from a bare `npx`
  download with nothing else installed.
