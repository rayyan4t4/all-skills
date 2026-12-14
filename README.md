# all-skills

**One repo. One mention. The right skill, picked automatically.**

![skills](https://img.shields.io/badge/skills-324-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![install](https://img.shields.io/badge/install-npx%20github%3Arayyan4t4%2Fall--skills-orange)

People who use AI agents normally give the agent one skill per job — a UI skill for UI work, a video skill for video work, and so on. This repo flips that: install it once, then just write `@all-skills` in your prompt and the agent picks the right skill itself. You never have to name a skill again.

## Try it

```text
@all-skills make a landing page for my bakery
@all-skills make my CV for a Python internship
@all-skills audit my site's SEO
@all-skills plan a trip to Istanbul and book the flights
@all-skills build a chatbot over my PDFs
```

## How it works

1. You write `@all-skills` + your task.
2. The agent loads the router (`SKILL.md` at the repo root).
3. The router reads **only one file** — the registry, `skills/INDEX.md` (or `skills/index.json`, same content). It does **not** scan every skill folder.
4. It matches your prompt against the registry's trigger keywords and picks the top **1–3 skills**.
5. It reads **only those 1–3 `skills/<name>/SKILL.md` files**, follows them, and tells you which skills it used.

Reading every skill file on every request would be slow and noisy. The registry is compact enough to read in one go, so routing is fast — and each skill stays detailed, because it is only loaded when actually needed. If no skill matches, the router says so and falls back to general best practice.

## Install

```bash
npx --yes github:rayyan4t4/all-skills
```

That installs the `@all-skills` router and all 324 skills into every agent skills directory already on the machine — Claude Code (`~/.claude/skills`), Codex (`~/.codex/skills`), Muse / generic agent (`~/.muse/skills`), and Google Antigravity (`~/.gemini/config/skills/`). If none of those exist yet, it installs to Claude Code's location and says so. No npm publish needed — it installs straight from this repo.

```bash
npx --yes github:rayyan4t4/all-skills --target claude   # one agent only
npx --yes github:rayyan4t4/all-skills --dir <path>       # a custom folder
npx --yes github:rayyan4t4/all-skills --list             # list all skills
npx --yes github:rayyan4t4/all-skills --dry-run          # preview, change nothing
```

**npm (coming soon):** once publishing finishes, the short form will be `npx @rayyanstein/all-skills`. It is not published yet — use the GitHub command above until then.

**Clone instead:**

```bash
git clone https://github.com/rayyan4t4/all-skills.git
cd all-skills
node bin/install.js
```

## Browse skills by category

324 skills in 13 categories. The full list lives in [`skills/INDEX.md`](skills/INDEX.md) (with trigger keywords) and [`SOURCES.md`](SOURCES.md) (with every skill's upstream source).

| Category | Skills | Examples |
|---|---|---|
| Business & finance | 58 | `cash-flow-forecast`, `pakistan-payments-stack`, `pricing-strategy`, `invoices-billing` |
| UI & frontend | 46 | `frontend-ui-engineering`, `design`, `impeccable`, `spline-3d-integration` |
| Productivity & life | 37 | `gws-gmail`, `task-management`, `plan-trip`, `meal-planning` |
| Coding & dev | 36 | `test-driven-development`, `systematic-debugging`, `git-workflow-and-versioning`, `claude-code-guide` |
| Communication & documents | 31 | `public-speaking`, `email-drafter`, `copywriting`, `apply-impromptu-speaking-practice` |
| Marketing & SEO | 27 | `blitz-seo`, `boring-marketing-seo-content`, `boring-marketing-site-audit`, `boring-marketing-keyword-research` |
| Research | 17 | `deep-research`, `literature-review`, `paper-lookup`, `market-research-reports` |
| Education & learning | 18 | `learn`, `language-tutor`, `interview-prep`, `examprep-ai` |
| Data & AI | 17 | `rag-implementation`, `scikit-learn`, `llm-evaluation`, `ollama-stack` |
| Career & jobs | 11 | `tech-resume`, `linkedin-profile-optimizer`, `salary-negotiation-prep`, `academic-cv-builder` |
| Video & media | 11 | `hyperframes`, `media-use`, `reverse-any-video`, `local-voice-mcp` |
| Security & review | 9 | `security-and-hardening`, `web-perimeter-owasp-2025-audit`, `django-security`, `browser-automation` |
| Documents | 6 | `docx`, `pdf`, `pptx`, `xlsx` |

## Where the skills come from

Every skill here is **vendored verbatim from its upstream author** — real, famous, widely-used skills from collections like Matt Pocock's, Superpowers, Anthropic's official skills, Addy Osmani's, and many more. Nothing in `skills/` was written by us. Each skill is attributed to its upstream repo and license in [`SOURCES.md`](SOURCES.md) (MIT, Apache-2.0, or CC0 only). To update a skill, pull the latest version from its upstream repo and replace the folder contents, keeping the license notice intact. See [`SELECTION-2.md`](SELECTION-2.md) for how the 153 gap-filling skills were chosen and [`SELECTION-3.md`](SELECTION-3.md) for the latest 12 Instagram-topic skills.

## Update

Re-run the install command. It copies new and changed files and skips files that are already up to date — it never deletes anything.

```bash
npx --yes github:rayyan4t4/all-skills
```

## Contributing

Propose a new skill by opening an issue or pull request with the upstream repo URL and its license. It must be a real, prebuilt skill from a public repo under MIT, Apache-2.0, or CC0, with its source and license verifiable — self-written skills are not accepted. The router reads only `skills/INDEX.md` / `skills/index.json`, so a new skill also needs a registry entry: name, description, trigger keywords, when to use, and when not to use, taken from the upstream skill itself.

## License

MIT — see [LICENSE](LICENSE).
