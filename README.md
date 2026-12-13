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

That installs the `@all-skills` router and all 159 skills into every agent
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

## Skills included (159 in v2 + expansion — all vendored, none written by us)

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
| `agent-development` | This skill should be used when the user asks to "create an agent", "add an agent", "write a subagent", "agent frontmatter", "when to use description", "agent examples", "agent tools", "agent colors",… | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 (plugin-level `LICENSE`, copied verbatim as `LICENSE`) |
| `ahrefs-research` | Use Ahrefs exports or an authorized connector to score competitor page gaps, qualify backlinks, cluster forum topics and find editorial fit. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `ai-multilingual-dubbing` | Install and use the official Multilingual Voiceover package, pinned by digest, for paid hosted work on the Beatra service. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT-0 |
| `algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generative art, algorithmic art, flow fields, or… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `architecture-patterns` | Implement proven backend architecture patterns including Clean Architecture, Hexagonal Architecture, and Domain-Driven Design. Use this skill when designing clean architecture for a new microservice,… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `async-python-patterns` | Master Python asyncio, concurrent programming, and async/await patterns for high-performance applications. Use when building async APIs, concurrent systems, or I/O-bound applications requiring non-blo… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `banner-design` | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with optional generated or supplied visuals. Actions: design, create, generate banner.… | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| `boring-marketing-ai-search` | Audit and improve a brand's citations in AI search results. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-audience-research` | Mine public conversations for audience segments and verbatim customer language. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-brand-voice` | Extract a brand voice profile with evidence and observable writing checks. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-competitive-intel` | Compare competitor positioning, offers, ads and public customer feedback. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-content-atomizer` | Adapt an existing asset into native social drafts for the brand's priority channels. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-direct-response-copy` | Draft conversion copy from customer language, evidence and offer constraints. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-email-sequences` | Draft lifecycle and sales email sequences with send timing and delivery checks. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-landing-page` | Build or audit a mobile-first offer page with message match and conversion checks. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `boring-marketing-long-form-article` | Research and draft a long-form guide with sourced facts and platform-specific edits. | [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | MIT |
| `brand` | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT (repo) |
| `brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand colors or style guidelines, visual formatting… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `brand-landingpage` | Brand-first landing page designer — runs a brand-identity interview (colors, typography, shape language), then generates and iterates on a polished landing page via Stitch with deployment-ready HTML.… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `build-mcp-app` | This skill should be used when the user wants to build an "MCP app", add "interactive UI" or "widgets" to an MCP server, "render components in chat", build "MCP UI resources", make a tool that shows a… | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 (plugin-level `LICENSE`, copied verbatim as `LICENSE`) |
| `build-mcp-server` | This skill should be used when the user asks to "build an MCP server", "create an MCP", "make an MCP integration", "wrap an API for Claude", "expose tools to Claude", "make an MCP app", or discusses b… | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 (plugin-level `LICENSE`, copied verbatim as `LICENSE`; repo root `LICENSE` is also Apache-2.0) |
| `canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, design, or other static piece. Create ori… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim); bundled fonts under `canvas-fonts/` each carry their own OFL license text (`*-OFL.txt`) |
| `citation-management` | Comprehensive citation management for academic research. Search OpenAlex, PubMed, and Google Scholar for papers, extract accurate metadata, validate citations, and generate properly formatted BibTeX e… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `code-review` | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what… | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `codebase-design` | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-n… | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `constraint-driven-development` | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds when they have no numbe… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `context-engineering` | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and context for a project. | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `data-scraper-agent` | Build a fully automated AI-powered data collection agent for any public source — job boards, prices, news, GitHub, sports, anything. Runs on a schedule, enriches data with a free LLM (Gemini Flash), s… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `database-migrations` | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurrent indexes, batched backfills, and per-tool workflows for PostgreSQL, Pris… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `dataset-curation` | Prepare, format, and validate datasets for supervised fine-tuning and preference training. Use when converting raw data into training format, applying chat templates, configuring sequence packing, gen… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `design-system` | Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and CSS custom properties with DES… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `design-taste-frontend` | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen, equal edg… | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT — provenance unverified |
| `diagnosing-bugs` | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow. | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `discernment-nudge` | After you give a substantive answer or draft that the user may act on — advice or recommendations, drafted artifacts such as goals, plans, pitches, proposals, or emails, estimates or projections, anal… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `dispatching-parallel-agents` | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `django-patterns` | Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. Use when building or reviewing Django apps, DRF APIs, ORM qu… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `django-security` | Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. Use when reviewing Django authentication… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `docker-patterns` | Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. Use when creating or reviewing Doc… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `documentation-and-adrs` | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture decision (ADR) or the reasoning behind a desig… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `domain-modeling` | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR. | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `dotnet-backend-patterns` | Master C#/.NET backend development patterns for building robust APIs, MCP servers, and enterprise applications. Covers async/await, dependency injection, Entity Framework Core, Dapper, configuration,… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `e2e-testing` | Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. Use when writing Playwright tests, structuring page objects, or fi… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `executing-plans` | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `experimental-design` | Designs experiments and studies BEFORE data is collected — choosing a design, randomizing, blocking, and laying out treatment combinations so results are interpretable. Use whenever someone is plannin… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `exploratory-data-analysis` | Performs bounded, local exploratory analysis of explicitly supported scientific files. Supports redacted CSV/TSV/JSON profiles; optional NumPy, HDF5, FASTA/FASTQ, and basic image metadata inspection;… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `fastapi-patterns` | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and testing with httpx and py… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `figma` | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion.… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `file-conversion` | Use when the user needs a local file converted between common image, audio, video, document, or data formats. Select installed tools, preserve originals, and verify the output. | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `finetuning-method-selection` | Decide whether to fine-tune at all, and route to the right method (SFT, DPO/ORPO/KTO, GRPO/RLVR, continued pretraining) and base model. Use when starting any fine-tuning effort, when unsure whether RA… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `finishing-a-development-branch` | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `frontend-patterns` | Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. Use when building or reviewing React or Next.js components, state, or render perfor… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `golang-patterns` | Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. Use when writing or reviewing Go code and idiomatic structure or conventions ar… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `grafana-dashboards` | Create and manage production Grafana dashboards for real-time visualization of system and application metrics. Use when building monitoring dashboards, visualizing metrics, or creating operational obs… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `hyperframes-cli` | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `hypothesis-generation` | Formulates evidence-bounded scientific questions, candidate hypotheses, rival explanations, causal or associational claims, discriminating predictions, measurements, and preregistration-ready analysis… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever asked to write some sort of internal com… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `javascript-testing-patterns` | Implement comprehensive testing strategies using Jest, Vitest, and Testing Library for unit tests, integration tests, and end-to-end testing with mocking, fixtures, and test-driven development. Use wh… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `k8s-security-policies` | Implement Kubernetes security policies including NetworkPolicy, PodSecurityPolicy, and RBAC for production-grade security. Use when securing Kubernetes clusters, implementing network isolation, or enf… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `kubernetes-patterns` | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. Use when writing or reviewing Kubernete… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `langchain-architecture` | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building LangChain applications, implementing AI agents, or creating complex LLM workflows. | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `lora-qlora-recipes` | Configure LoRA and QLoRA supervised fine-tuning with current best-practice hyperparameters. Use when writing or reviewing a LoRA/QLoRA training configuration, choosing rank/alpha/target modules, or de… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `market-research-reports` | Builds evidence-traceable market research reports and assumption-driven market sizing or forecast scenarios. Use for market definition, industry and customer evidence, competitive landscapes, TAM/SAM/… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `ml-pipeline-workflow` | Build end-to-end MLOps pipelines from data preparation through model training, validation, and production deployment. Use when creating ML pipelines, implementing MLOps practices, or automating model… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `motion-foundations` | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other motion skills depend… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `observability-and-instrumentation` | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence… | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| `osint-investigation` | Sparse-clue OSINT investigation methodology for extracting overlooked leads, connecting fragmented evidence, and testing explanations across sources. Use for multi-step CTF challenges, image/video geo… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `peer-review` | Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments. Supports authorized review of scientific manuscripts, protocols, preprints, or research proposals; rep… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `playground` | Creates interactive HTML playgrounds — self-contained single-file explorers that let users configure something visually through controls, see a live preview, and copy out a prompt. Use when the user a… | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 (plugin-level `LICENSE`, copied verbatim as `LICENSE`) |
| `postgres-patterns` | PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. Use when designing PostgreSQL schemas, indexes, or RLS policies, or when a… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `postmortem-writing` | Write effective blameless postmortems with root cause analysis, timelines, and action items. Use when conducting incident reviews, writing postmortem documents, or improving incident response processe… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `prisma-patterns` | Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transaction timeouts, migrat… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `prompt-optimizer` | Analyze draft prompts, detect intent and missing context, match ECC commands, skills, and agents, and output a ready-to-paste optimized prompt with diagnosis and rationale — advisory only, never execu… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `python-patterns` | Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. Use when writing or reviewing Python code and idiomatic structure… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `python-testing` | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use when writing pytest tests — fixtures, mocks, parametrization, or coverage. | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `rails-patterns` | Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic ActiveRecord, background jo… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `react-patterns` | React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and accessibility-first… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `react-performance` | React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules across 8 priority categori… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `recsys-pipeline-architect` | Design composable recommendation, ranking, and feed pipelines using the six-stage Source→Hydrator→Filter→Scorer→Selector→SideEffect framework popularized by xAI's open-sourced X For You algorithm. Use… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `redis-patterns` | Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a distributed lock, rate l… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `remotion-to-hyperframes` | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animatio… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `research-grants` | Supports research proposal preparation and review for NSF, NIH, DOE, DARPA, and Taiwan NSTC, including opportunity-specific requirements, aims, review criteria, budgets, broader impacts, forms, and re… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `research-lookup` | Compiles current scholarly evidence for a scientific manuscript or research brief when the user explicitly asks to gather literature, references, background evidence, competing findings, or a manuscri… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `reverse-any-video` | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate,… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `rust-patterns` | Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. Use when writing or reviewing Rust code and ownership, error han… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `scientific-critical-thinking` | Evaluates scientific claims and evidence quality. Applies to experimental design validity, biases and confounders, statistical interpretation, evidence grading frameworks (GRADE, Cochrane Risk of Bias… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `scientific-slides` | Builds slide decks and presentations for research talks. Used for making PowerPoint slides, conference presentations, seminar talks, research presentations, thesis defense slides, or any scientific ta… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `scientific-visualization` | Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly. Use it for figure design, multi-panel layouts, uncertainty and missing-data displays,… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `scientific-writing` | Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship accountability, confidentiality controls, and local consistenc… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `secrets-management` | Implement secure secrets management for CI/CD pipelines using Vault, AWS Secrets Manager, or native platform solutions. Use when handling sensitive credentials, rotating secrets, or securing CI/CD env… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a G… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `slides` | Create strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas, and contextual slide strategies. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT (repo) |
| `slideshow` | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one.… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `springboot-patterns` | Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. Use when building or reviewing a Sprin… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `startup-financial-modeling` | Build comprehensive 3-5 year financial models with revenue projections, cost structures, cash flow analysis, and scenario planning for early-stage startups. Use this skill when creating financial proj… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `statistical-analysis` | Guided statistical analysis for research data - test selection, assumption checking, effect sizes, power analysis, Bayesian alternatives, and APA-formatted reporting. Use whenever a user wants to comp… | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| `style-sampling` | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in t… | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |
| `terraform-patterns` | Terraform and OpenTofu infrastructure-as-code patterns for project layout, remote state, modules, variables, secrets, safe plan/apply workflows, and CI. Use when writing or reviewing .tf files, struct… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact t… | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 (`LICENSE.txt` in skill folder, verbatim) |
| `to-spec` | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `to-tickets` | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locall… | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `typescript-advanced-types` | Master TypeScript's advanced type system including generics, conditional types, mapped types, template literals, and utility types for building type-safe applications. Use when implementing complex ty… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `typescript-patterns` | TypeScript patterns for strict, type-safe, maintainable code in modern TypeScript and JavaScript applications. Covers strict compiler configuration, type design, narrowing, discriminated unions, gener… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `ui-styling` | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS utility-first styling, and canvas-based visual designs. Use when building user inter… | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| `using-git-worktrees` | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| `uv-package-manager` | Master the uv package manager for fast Python dependency management, virtual environments, and modern Python project workflows. Use when setting up Python projects, managing dependencies, or optimizin… | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| `videodb` | Ingest, index, search, edit, and monitor video and audio with the VideoDB Python SDK — upload from files, URLs, or RTSP feeds, build spoken and scene indexes with timestamped search and playable clips… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `vue-patterns` | Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt, Vite, or Pinia proj… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |
| `wayfinder` | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| `web-perimeter-owasp-2025-audit` | Passive, non-destructive web perimeter security auditing mapped to OWASP Top 10:2025 surface leads, CDN Unkeyed Header Web Cache Poisoning (X-Forwarded-Host), supply chain manifest exposure, git objec… | [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT |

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
