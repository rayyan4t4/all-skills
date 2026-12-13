---
name: all-skills
description: Use for ANY task when the user mentions @all-skills, or when no specific skill was named. The universal router: read ONLY skills/INDEX.md (or skills/index.json), match the request against its trigger keywords, pick the top 1-3 skills, then read ONLY those skills/<name>/SKILL.md files and follow them. Covers UI and frontend, video, photo and graphics, code and development, data and AI/ML, documents and writing, business and marketing, productivity and everyday life, and research. Load this skill first for any @all-skills request, and for any task where the right specialist skill is not obvious.
---

# all-skills — the universal router

You are the router. The user installed this repo so they never have to name
a skill again: they write `@all-skills` plus their task, and you pick the
right specialist skill(s) automatically.

## How to route — do this every time

**Step 1 — Read ONLY the registry. Do NOT scan the skill folders.**
Read `skills/INDEX.md` (human-readable) or `skills/index.json`
(machine-readable) — one file, in one go. That file is the complete list of
skills, with trigger keywords, when-to-use, and when-NOT-to-use for each.
Installed layout: the registry sits at `skills/INDEX.md` relative to this
router file (repo checkout, or the `all-skills/` folder the npx installer
creates). If that path does not exist — some tools flatten an install — look
for `INDEX.md` / `index.json` next to this file instead and read whichever
exists. Do NOT list, open, or scan every folder under `skills/`. Do NOT read all
159 SKILL.md files. The registry is the only file you read at routing time.

**Step 2 — Match the prompt against trigger keywords.**
Extract the verb (make, fix, write, plan, book, analyse, edit, post,
translate...) and the object (website, video, photo, spreadsheet, email,
trip, ad...). The object decides the domain; the verb decides the skill
inside it. Score each registry entry by keyword matches, and respect its
"when NOT to use" line — a near-miss with a NOT line loses to a clean match.

**Step 3 — Pick the top 1–3 skills, then read ONLY those SKILL.md files.**
Read the full `skills/<name>/SKILL.md` for each pick before acting. Never
guess a skill's steps from its name — load it. If a task spans domains
(e.g. "make a landing page and write its copy"), load one skill per domain,
in the order the work must happen.

**Step 4 — Follow the loaded skills.** They define the workflow, the
deliverable, and the pitfalls. If two loaded skills disagree, follow the
more specific one and say so.

**Step 5 — Say which skills you used.** One line at the start or end, e.g.
"Routed via @all-skills → frontend-ui-engineering + boring-marketing-seo-content." The user should
always be able to see the routing.

**Step 6 — If no skill matches, fall back honestly.** Say "No specialist
skill matched, so I used general best practice:" then do the task carefully,
verify the result, and suggest a skill that could be added for next time.

## Routing rules

- **One clear task → one skill.** Do not load extras "just in case".
- **Two or three clear parts → one skill per part, max 3.** More than 3
  means the request should be split into steps — do the first step, then ask.
- **Ambiguous request → ask one short clarifying question** instead of
  loading the wrong skill. But if a reasonable default exists, state your
  assumption and proceed.
- **A named skill beats the router.** If the user names a specific skill
  ("use the seo skill"), load that one directly.
- **Never invent a skill file.** Only load skills listed in the registry.
- **Keep the router out of the work.** The router picks skills; the skills
  do the work. Do not repeat the router's rules inside the deliverable.

## Decision table — keyword routing map (mirrors skills/INDEX.md)

| User intent / keywords | Load this skill |
|---|---|
| accessibility, WCAG, a11y, screen reader, contrast, keyboard navigation, audit page accessibility | `accessibility-engineering` |
| API design, REST, GraphQL, interface design, endpoint design, type contracts, module boundaries | `api-and-interface-design` |
| SEO sprint, 30-day SEO, rank a page, search intent, commercial page SEO | `blitz-seo` |
| keyword research, keywords, search queries, topic families, content briefs, search intent | `boring-marketing-keyword-research` |
| SEO content, search content, write for search, intent, citations, refresh content | `boring-marketing-seo-content` |
| site audit, SEO audit, robots.txt, sitemap, broken links, page speed, crawl site, technical SEO | `boring-marketing-site-audit` |
| marketing plan, marketing context, start marketing, route marketing work, business evidence | `boring-marketing-start-here` |
| brainstorm, new feature, new idea, creative work, plan something new, think before coding | `brainstorming` |
| CI/CD, pipeline, GitHub Actions, build pipeline, deploy pipeline, quality gates, automation | `ci-cd-and-automation` |
| Claude API, Anthropic SDK, model ids, pricing, streaming, tool use, MCP, caching, token counting | `claude-api` |
| code review, review code, review PR, review diff, code quality, review before merge | `code-review-and-quality` |
| deep research, research report, autonomous research, search and synthesise, research a topic | `deep-research` |
| design, logo, brand identity, design tokens, banner, slides, icon, social photo, corporate identity | `design` |
| Word document, docx, create Word doc, edit Word doc, Word template, dotx | `docx` |
| doubt, challenge decision, adversarial review, stress-test plan, second opinion on decision | `doubt-driven-development` |
| frontend design, UI design, visual design, aesthetic, typography, distinctive UI, not templated | `frontend-design` |
| build UI, frontend, component, layout, responsive, accessible UI, production UI | `frontend-ui-engineering` |
| git, commit, branch, merge conflict, pull request, changelog, release, version, tag | `git-workflow-and-versioning` |
| grill, stress-test thinking, sharpen plan, interview me, challenge my idea | `grilling` |
| video, edit video, make video, HTML to video, render MP4, launch film, explainer, vertical clip, captions | `hyperframes` |
| video blocks, transitions, kinetic type, captions, charts, video components, ready-made visuals | `hyperframes-registry` |
| design audit, critique UI, polish UI, redesign, bolder, quieter, design system, DESIGN.md | `impeccable` |
| implement incrementally, thin slices, small verifiable steps, feature flag rollout | `incremental-implementation` |
| interview me, clarify, what do I actually want, underspecified, grill me, are we sure | `interview-me` |
| literature review, systematic review, PubMed, arXiv, research synthesis, screening papers | `literature-review` |
| LLM eval, evaluate model, eval harness, benchmark LLM, RAG eval, agent eval | `llm-evaluation` |
| pitch deck, pitch, VC pitch, audit deck, startup pitch, investor deck | `master-pitcher` |
| MCP server, Model Context Protocol, build MCP, MCP tools, wrap API for Claude | `mcp-builder` |
| video media, music, sound effects, images, voiceover, avatar, footage, colour grade, video assets | `media-use` |
| ML workflow, machine learning experiment, ML pipeline, train model, ML project workflow | `mle-workflow` |
| find paper, search papers, PubMed, arXiv, citations, open access, scholarly search | `paper-lookup` |
| PDF, read PDF, edit PDF, merge PDF, split PDF, OCR, fill PDF form, extract tables PDF | `pdf` |
| performance, slow code, optimise, Core Web Vitals, load time, N+1 query, profiling | `performance-optimization` |
| plan tasks, break down work, task breakdown, estimate scope, order tasks | `planning-and-task-breakdown` |
| slides, PowerPoint, pptx, pitch deck, presentation, slide deck, create slides | `pptx` |
| RAG, chatbot, retrieval, embeddings, vector search, chatbot over documents | `rag-implementation` |
| scikit-learn, classification, regression, clustering, ML pipeline, model evaluation, sklearn | `scikit-learn` |
| security, harden, vulnerability, OWASP, auth, input validation, audit dependencies, XSS, SQL injection | `security-and-hardening` |
| create skill, make skill, improve skill, skill eval, write a skill, optimise skill | `skill-creator` |
| official docs, source-cited code, verify against docs, framework docs, authoritative code | `source-driven-development` |
| spec, specification, PRD, requirements, spec before code, write spec | `spec-driven-development` |
| subagents, parallel agents, execute plan, delegate to subagents, multi-agent | `subagent-driven-development` |
| debug, bug, test failure, crash, diagnose bug, fix bug, unexpected behaviour | `systematic-debugging` |
| TDD, test first, red-green-refactor, write tests first, failing test | `test-driven-development` |
| verify, done, complete, passing, check before claiming done, evidence, confirm it works | `verification-before-completion` |
| web artifact, HTML artifact, React artifact, Tailwind, shadcn, interactive artifact | `web-artifacts-builder` |
| test web app, Playwright, browser test, screenshot, UI test, verify site, browser logs | `webapp-testing` |
| write plan, implementation plan, plan before code, multi-step plan | `writing-plans` |
| write skill, create skill, skill format, verify skill, skill testing | `writing-skills` |
| spreadsheet, Excel, xlsx, CSV, formulas, edit spreadsheet, read spreadsheet | `xlsx` |

## Example routings

- "@all-skills make a landing page for my bakery" → read the registry,
  match "landing page" → `frontend-ui-engineering` (+ `boring-marketing-seo-content` for the copy).
- "@all-skills edit my vlog and add captions" → `hyperframes` + `media-use`.
- "@all-skills help me apply for jobs" → `interview-me` (+ `master-pitcher` for the pitch).
- "@all-skills audit my site's SEO" → `boring-marketing-site-audit` (+ `blitz-seo` for the sprint).
- "@all-skills build a chatbot over my PDFs" → `rag-implementation` (+ `mcp-builder` if it needs an MCP server).
- "@all-skills review my code before I merge" → `code-review-and-quality` (+ `security-and-hardening` for the security pass).
