# all-skills

**One repo. One mention. The right skill, picked automatically.**

People who use AI agents normally give the agent one skill per job — a UI
skill for UI work, a video skill for video work, and so on. This repo flips
that: install it once, then just write `@all-skills` in your prompt and the
agent picks the right skill(s) itself. You never have to name a skill again.

```text
@all-skills make a landing page for my bakery
@all-skills audit my site's SEO
@all-skills build a chatbot over my PDFs
@all-skills review my code before I merge
```

## How routing works — one file, no full scan

This is the core design, and it is deliberate:

1. You write `@all-skills` + your task.
2. The agent loads the **router** (`SKILL.md` at the repo root).
3. The router reads **only one file** — the registry:
   `skills/INDEX.md` (human-readable) or `skills/index.json`
   (machine-readable, same content). It does **NOT** list, open, or scan
   every folder under `skills/`, and it does **NOT** read all 50 skill files.
4. It matches your prompt against the registry's **trigger keywords**,
   checks each entry's *when to use / when NOT to use*, and picks the top
   **1–3 skills**.
5. It then reads **only those 1–3 `skills/<name>/SKILL.md` files** and
   follows them.
6. It tells you which skills it used, e.g.
   "Routed via @all-skills → frontend-ui-engineering + boring-marketing-seo-content."

Why one file? Reading 50 skill files on every request is slow, expensive,
and noisy. The registry is compact enough to read in one go, so routing is
fast — and each skill file stays detailed, because it is only loaded when
it is actually needed. If no skill matches, the router says so and falls
back to general best practice.

## Install

### Install with npx (recommended)

```bash
npx @rayyan4t4/all-skills
```

That installs the `@all-skills` router and all 50 skills into every agent
skills directory already on the machine — Claude Code (`~/.claude/skills`),
Codex (`~/.codex/skills`), Muse / generic agent (`~/.muse/skills`), and
Google Antigravity (`~/.gemini/config/skills/`, the global path shared by
the Antigravity App, CLI and IDE). If none of those exist yet, it installs
to Claude Code's location and says so.

Pick targets explicitly, or install somewhere custom:

```bash
npx @rayyan4t4/all-skills --target antigravity
npx @rayyan4t4/all-skills --target claude,codex
npx @rayyan4t4/all-skills --target all
npx @rayyan4t4/all-skills --dir /path/to/your/agent/skills
npx @rayyan4t4/all-skills --dir <your-project>/.agents/skills   # Antigravity, one project only
npx @rayyan4t4/all-skills --dry-run   # see what would be copied, change nothing
npx @rayyan4t4/all-skills --list      # list the skills, then exit
```

Why the scoped name? Plain `all-skills` on npm was published before and
then unpublished, so that name is taken — `@rayyan4t4/all-skills` is the
name to use.

> **Not published yet.** The npm package is built and ready in this repo
> (`package.json` + `bin/install.js`), but publishing to npm needs the
> owner's npm login — run `npm publish --access public` once from this repo
> and the command above goes live.

### Install by cloning

```bash
git clone https://github.com/rayyan4t4/all-skills.git
```

Then point your agent at it — pick the method your agent system supports:

| Agent system | How to install |
|---|---|
| **Claude Code** | Copy or symlink the repo's `skills/` folders into `~/.claude/skills/`, or add the repo path as a skill source. The root `SKILL.md` is the `all-skills` skill. |
| **Codex** | Copy or symlink the repo's `skills/` folders into `~/.codex/skills/`. |
| **Google Antigravity** | Copy or symlink the repo's `skills/` folders into `~/.gemini/config/skills/` (all projects), or into `<project>/.agents/skills/` for one project. Note: Antigravity's docs disagree on surface-specific legacy paths — `~/.gemini/config/skills/` is the best-supported global path; if it does not pick skills up there, use the per-project `.agents/skills` folder. `~/.antigravity/skills` is not a documented path. |
| **Muse / generic agent with a skills folder** | Copy/symlink `skills/*` into your agent's skills directory, and the root `SKILL.md` as the `all-skills` skill. |
| **Any agent that reads a repo** | Clone it, then tell the agent once: "Use `@all-skills` from `<path>/all-skills` — read its root SKILL.md as the router and its `skills/INDEX.md` as the registry." |

After install, test it:

```text
@all-skills audit my site's SEO
```

You should see it route to `boring-marketing-site-audit` (and say so) — without you naming it.

## Skills included (50 in v2 — all vendored, none written by us)

These skills are **vendored verbatim from their upstream authors** — famous,
widely-used prebuilt skills, copied with attribution. See [`SOURCES.md`](SOURCES.md)
for the exact upstream repo, path, and license of every skill. To update a
skill, pull the latest version from upstream; do not edit the vendored copy.

| Skill | Use | Source | License |
|---|---|---|---|
| `accessibility-engineering` | Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `api-and-interface-design` | Guides stable API and interface design. Use when designing APIs, module boundaries, or… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `blitz-seo` | Plan a 30-day SEO sprint for one existing commercial page with search-intent checks,… | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-keyword-research` | Organize search queries into topic families, intent and prioritized content briefs. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-seo-content` | Draft or refresh search content using intent, firsthand evidence and citation gaps. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-site-audit` | Crawl a site and prioritize technical SEO fixes. Use to check robots.txt, sitemaps,… | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-start-here` | Build project marketing context from business evidence and route work to a matching skill. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `brainstorming` | You MUST use this before any creative work - creating features, building components,… | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `ci-cd-and-automation` | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `claude-api` | |- | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `code-review-and-quality` | Conducts multi-axis code review. Use before merging any change. Use when reviewing code… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `deep-research` | Run autonomous research tasks that plan, search, read, and synthesize information into… | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | Apache-2.0 |
| `design` | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation… | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT (repo-level LICENSE; no LICENSE file inside the skill folder) |
| `docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `doubt-driven-development` | Subjects every non-trivial decision to a fresh-context adversarial review before it… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `frontend-design` | Guidance for distinctive, intentional visual design when building new UI or reshaping an… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `frontend-ui-engineering` | Builds production-quality, accessible, responsive user-facing UIs. Use when building or… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `git-workflow-and-versioning` | Structures git workflow practices. Use when making any code change. Use when committing,… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `grilling` | Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to… | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `hyperframes` | Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `hyperframes-registry` | About 450 ready-made HyperFrames blocks and components installed as editable source -… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `impeccable` | Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing… | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 |
| `incremental-implementation` | Delivers changes incrementally in thin, verifiable slices. Use when implementing any… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `interview-me` | Extracts what the user actually wants instead of what they think they should want.… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `literature-review` | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv,… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `llm-evaluation` | Implement comprehensive evaluation strategies for LLM applications using automated… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `master-pitcher` | Audit, draft or roast a pitch deck against a VC's 3-minute scan: 18 checks across 6… | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `media-use` | Get or make any media for a HyperFrames video - music, sound effects, images, icons,… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `mle-workflow` | Production machine-learning engineering workflow for data contracts, reproducible… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `paper-lookup` | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text,… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `performance-optimization` | Optimizes application performance across frontend, backend, queries, and databases. Use… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `planning-and-task-breakdown` | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output,… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `rag-implementation` | Build Retrieval-Augmented Generation (RAG) systems for LLM applications with vector… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `scikit-learn` | Supports machine learning in Python with scikit-learn. Applies when working with… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `security-and-hardening` | Hardens code against vulnerabilities. Use when auditing an input handler for… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `source-driven-development` | Grounds every implementation decision in official documentation. Use when you want to… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `spec-driven-development` | Creates specs before coding. Use when starting a new project, feature, or significant… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `subagent-driven-development` | Use when executing implementation plans with independent tasks in the current session | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `systematic-debugging` | Use when encountering any bug, test failure, or unexpected behavior, before proposing… | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `test-driven-development` | Drives development with tests using the red-green-refactor loop. Use when implementing… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `verification-before-completion` | Use when about to claim work is complete, fixed, or passing, before committing or… | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `webapp-testing` | Toolkit for interacting with and testing local web applications using Playwright.… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| `writing-plans` | Use when you have a spec or requirements for a multi-step task, before touching code | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `writing-skills` | Use when creating new skills, editing existing skills, or verifying skills work before… | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |

Full trigger keywords and when/when-not-to-use for each skill live in
[`skills/INDEX.md`](skills/INDEX.md) / [`skills/index.json`](skills/index.json).

## Adding a new skill

This repo does **not** contain skills written by us. To add a skill:

1. Find a real prebuilt skill in a famous upstream collection (MIT, Apache-2.0,
   or CC0 licensed only — check the skill folder's own license, not just the
   repo README). Copy its folder **verbatim** from upstream into
   `skills/<skill-name>/`, including any `references/` or `scripts/` it needs.
2. Add a row to [`SOURCES.md`](SOURCES.md) with the skill name, upstream repo
   URL, upstream path, license, and date vendored.
3. Add the entry to **both** registry files — `skills/INDEX.md` and
   `skills/index.json` — with name, description (from the upstream frontmatter),
   trigger keywords, when to use, when NOT to use, and the exact path. Keep the
   entry short: the registry is read on every request, so it must stay compact.
4. Add the skill to the routing table in the root `SKILL.md` and the table
   above in this README.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guide.

## License

MIT — see [`LICENSE`](LICENSE). Use it, fork it, add your own skills.
