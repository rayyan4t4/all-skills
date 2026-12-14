---
name: all-skills
description: Use for ANY task when the user mentions @all-skills, or when no specific skill was named. The universal router: read ONLY skills/INDEX.md (or skills/index.json), match the request against its trigger keywords, pick the top 1-3 skills, then read ONLY those skills/<name>/SKILL.md files and follow them. Covers UI and frontend, video, photo and graphics, code and development, data and AI/ML, documents and writing, business and marketing, productivity and everyday life, career and jobs, education and learning, communication and documents, and research. Load this skill first for any @all-skills request, and for any task where the right specialist skill is not obvious.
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
324 SKILL.md files. The registry is the only file you read at routing time.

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

| academic cv builder, Format, CVs, for, academic, positions, with, publications,, grants, | `academic-cv-builder` |
| accessibility, WCAG, a11y, screen reader, contrast, keyboard navigation, audit page accessibility | `accessibility-engineering` |
| accountant handoff pack, Assembles, month-end,, quarter-end,, or, year-end, into, one, clean | `accountant-handoff-pack` |
| accounting software selection, Scores, shortlisted, accounting, packages, against, 57, evidence-backed, fields, | `accounting-software-selection` |
| agent development, This, skill, should, used, when, the, user, asks | `agent-development` |
| agentfolio, Skill for discovering and researching autonomous AI agents, | `agentfolio` |
| ahrefs research, Use, Ahrefs, exports, authorized, connector, score, competitor, page | `ahrefs-research` |
| ai multilingual dubbing, Install, and, use, the, official, Multilingual, Voiceover, package | `ai-multilingual-dubbing` |
| algorithmic art, Creating, algorithmic, art, using, with, seeded, randomness, and | `algorithmic-art` |
| API design, REST, GraphQL, interface design, endpoint design, type contracts, module boundaries | `api-and-interface-design` |
| apply figure drawing fundamentals, Use when drawing the human figure with accurate | `apply-figure-drawing-fundamentals` |
| apply impromptu speaking practice, Use when someone freezes when put on the | `apply-impromptu-speaking-practice` |
| arabic writing, This, skill, helps, you, produce, Arabic, that, a | `arabic-writing` |
| architecture patterns, Implement, proven, backend, architecture, patterns, including, Clean, Architecture | `architecture-patterns` |
| async python patterns, Master, Python, asyncio, concurrent, programming, and, async, await | `async-python-patterns` |
| avoid ai writing, Audit, and, rewrite, prose, so, it, stops, reading | `avoid-ai-writing` |
| aws certification, Choose, an, AWS, certification,, study, the, offline, AWS | `aws-certification` |
| banner design, Design, banners, for, social, media, ads, website, heroes | `banner-design` |
| better writing, Writes, and, reviews, interface, copy,, from, labels, and | `better-writing` |
| billing automation, Build, automated, billing, systems, for, recurring, payments,, invoicing, | `billing-automation` |
| SEO sprint, 30-day SEO, rank a page, search intent, commercial page SEO | `blitz-seo` |
| book study, Reading, coach:, guides, users, through, books, systematically, with | `book-study` |
| booking guidance, Step-by-step, guidance, for, booking, award, flights., Covers, the | `booking-guidance` |
| bookkeeping basics, Set, up, and, maintain, basic, bookkeeping, for, a | `bookkeeping-basics` |
| boring marketing ai search, Audit, and, improve, brand, citations, search, results | `boring-marketing-ai-search` |
| boring marketing audience research, Mine, public, conversations, for, audience, segments, and, verbatim | `boring-marketing-audience-research` |
| boring marketing brand voice, Extract, brand, voice, profile, with, evidence, and, observable | `boring-marketing-brand-voice` |
| boring marketing competitive intel, Compare, competitor, positioning, offers, ads, and, public, customer | `boring-marketing-competitive-intel` |
| boring marketing content atomizer, Adapt, existing, asset, into, native, social, drafts, for | `boring-marketing-content-atomizer` |
| boring marketing direct response copy, Draft, conversion, copy, from, customer, language, evidence, and | `boring-marketing-direct-response-copy` |
| boring marketing email sequences, Draft, lifecycle, and, sales, email, sequences, with, send | `boring-marketing-email-sequences` |
| keyword research, keywords, search queries, topic families, content briefs, search intent | `boring-marketing-keyword-research` |
| boring marketing landing page, Build, audit, mobile-first, offer, page, with, message, match | `boring-marketing-landing-page` |
| boring marketing long form article, Research, and, draft, long-form, guide, with, sourced, facts | `boring-marketing-long-form-article` |
| boring marketing newsletter, Plan, and, draft, newsletter, editions, with, a, clear | `boring-marketing-newsletter` |
| SEO content, search content, write for search, intent, citations, refresh content | `boring-marketing-seo-content` |
| site audit, SEO audit, robots.txt, sitemap, broken links, page speed, crawl site, technical SEO | `boring-marketing-site-audit` |
| marketing plan, marketing context, start marketing, route marketing work, business evidence | `boring-marketing-start-here` |
| boutique resume agency, Boutique, resume, agency, for, building,, critiquing,, rewriting,, and | `boutique-resume-agency` |
| brainstorm, new feature, new idea, creative work, plan something new, think before coding | `brainstorming` |
| brand, Brand, voice, visual, identity, messaging, frameworks, asset, management | `brand` |
| brand guidelines, Applies, Anthropic, official, brand, colors, and, typography, any | `brand-guidelines` |
| brand landingpage, Brand-first, landing, page, designer, runs, brand-identity, interview, colors | `brand-landingpage` |
| break even calc, Calculate, break-even, revenue, by, separating, fixed, and, variable | `break-even-calc` |
| browser automation, Build reliable browser checks using observed UI state, | `browser-automation` |
| budget cash flow, Budget, against, actual, by, department,, category, and, period, | `budget-cash-flow` |
| budget planner, Turn, a, business, plan, into, an, annual, or | `budget-planner` |
| build mcp app, This, skill, should, used, when, the, user, wants | `build-mcp-app` |
| build mcp server, This, skill, should, used, when, the, user, asks | `build-mcp-server` |
| business continuity, Develop, business, continuity, plans, and, impact, analysis., Implement | `business-continuity` |
| business plan, Turn, a, project, idea, into, a, full, business | `business-plan` |
| calendar management, Manage, calendar, events,, check, conflicts,, handle, scheduling, from | `calendar-management` |
| canvas design, Create, beautiful, visual, art, png, and, pdf, documents | `canvas-design` |
| career ops, Open-source, AI, job, search, agent, --, evaluate, offers, | `career-ops` |
| cash flow forecast, Project, future, cash, flow, using, historical, trends, and | `cash-flow-forecast` |
| changelog generator, Generate, release, notes, from, git, commits,, updates,, or | `changelog-generator` |
| CI/CD, pipeline, GitHub Actions, build pipeline, deploy pipeline, quality gates, automation | `ci-cd-and-automation` |
| citation management, Comprehensive, citation, management, for, academic, research, Search, OpenAlex | `citation-management` |
| Claude API, Anthropic SDK, model ids, pricing, streaming, tool use, MCP, caching, token counting | `claude-api` |
| claude certification, AI-native, tutor, and, onboarding, workflow, for, the, four | `claude-certification` |
| claude code guide, To provide a comprehensive reference for configuring and | `claude-code-guide` |
| client profitability, Analyze, revenue, and, costs, per, client, to, find | `client-profitability` |
| client revisions, Use, for, client, revisions, requests, such, as, “stop | `client-revisions` |
| code review, Review, the, changes, since, fixed, point, commit, branch | `code-review` |
| code review, review code, review PR, review diff, code quality, review before merge | `code-review-and-quality` |
| codebase design, Shared, vocabulary, for, designing, deep, modules, Use, when | `codebase-design` |
| cold email, When, the, user, wants, to, write, or, run | `cold-email` |
| compare flights, Unified, flight, comparison, across, cash, (Duffel,, Ignav),, award | `compare-flights` |
| compare hotels, Unified, hotel, comparison, across, Chase, Edit,, Amex, FHR/THC, | `compare-hotels` |
| constraint driven development, Establishes, project, quality, bar, written, contract, and, stops | `constraint-driven-development` |
| content strategy, When, the, user, wants, to, plan, content,, or | `content-strategy` |
| context engineering, Optimizes, agent, context, setup, Use, when, starting, new | `context-engineering` |
| contract and proposal writer, Draft, business, proposals,, SOWs,, NDAs,, MSAs,, and, freelance | `contract-and-proposal-writer` |
| contract document renewal, Contract, register:, counterparty,, owner,, start, and, end, dates, | `contract-document-renewal` |
| contractor tracking, Monitor, 1099, contractor, payments, and, flag, $600, threshold. | `contractor-tracking` |
| copy editing, When, the, user, wants, to, edit,, tighten,, proofread, | `copy-editing` |
| copywriting, When, the, user, wants, to, write, or, rewrite | `copywriting` |
| course guide, Topic, router, for, the, AI, Engineering, from, Scratch | `course-guide` |
| cover letter, > | `cover-letter` |
| customer billing ops, Operate, customer, billing, workflows, such, as, subscriptions,, refunds, | `customer-billing-ops` |
| daily, Create, daily, notes, and, manage, morning,, midday,, and | `daily` |
| data scraper agent, Build, fully, automated, AI-powered, data, collection, agent, for | `data-scraper-agent` |
| database migrations, Safe, reversible, database, migration, patterns, forward-only, production, changes | `database-migrations` |
| dataset curation, Prepare, format, and, validate, datasets, for, supervised, fine-tuning | `dataset-curation` |
| daydream, Multi-agent, system, that, mines, the, Obsidian, vault, for | `daydream` |
| debt payoff, Build, avalanche, or, snowball, debt, payoff, plans, with | `debt-payoff` |
| deep research, research report, autonomous research, search and synthesise, research a topic | `deep-research` |
| design, logo, brand identity, design tokens, banner, slides, icon, social photo, corporate identity | `design` |
| design system, Generate, design, system, from, existing, codebase, audit, one | `design-system` |
| design taste frontend, tasteskill, the, anti-slop, frontend, skill, Builds, professional, company | `design-taste-frontend` |
| diagnosing bugs, Diagnosis, loop, for, hard, bugs, and, performance, regressions | `diagnosing-bugs` |
| discernment nudge, After, you, give, substantive, answer, draft, that, the | `discernment-nudge` |
| discovery call copilot, Preps, every, discovery, call, from, the, lead's, website | `discovery-call-copilot` |
| dispatching parallel agents, Use, when, facing, independent, tasks, that, can, worked | `dispatching-parallel-agents` |
| django patterns, Django, architecture, patterns, REST, API, design, with, DRF | `django-patterns` |
| django security, Django, security, best, practices, authentication, authorization, CSRF, protection | `django-security` |
| docker patterns, Docker, and, Compose, patterns, for, local, development | `docker-patterns` |
| doctorg, Evidence-based, health, research, using, tiered, trusted, sources, with | `doctorg` |
| documentation and adrs, Records, decisions, and, documentation, detects, when | `documentation-and-adrs` |
| Word document, docx, create Word doc, edit Word doc, Word template, dotx | `docx` |
| domain modeling, Build, and, sharpen, project, domain, model, Use, when | `domain-modeling` |
| doordash allergy shield, Persistent, dietary, safety, layer, for, DoorDash, CLI, (dd-cli) | `doordash-allergy-shield` |
| doordash order playbooks, Named,, context-bound, saved, DoorDash, orders, ("post-gym",, "late-night, deploy") | `doordash-order-playbooks` |
| dotnet backend patterns, Master, NET, backend, development, patterns, for, building, robust | `dotnet-backend-patterns` |
| doubt, challenge decision, adversarial review, stress-test plan, second opinion on decision | `doubt-driven-development` |
| e2e testing, Playwright, testing, patterns, Page, Object, Model, configuration, integration | `e2e-testing` |
| email drafter, > | `email-drafter` |
| email management, Handle, email, tasks, (checking, inbox,, drafting, replies,, managing | `email-management` |
| email marketing bible, Email, marketing, operating, manual, for, AI, agents,, with | `email-marketing-bible` |
| emergency fund, Calculate, emergency, fund, target, and, track, savings, progress | `emergency-fund` |
| employment contract templates, Create, employment, contracts,, offer, letters,, and, HR, policy | `employment-contract-templates` |
| exam prep guide builder, A, study, guide, (one, or, several, `.md`, files) | `exam-prep-guide-builder` |
| examprep ai, Exam preparation assistant that converts syllabi, past papers, | `examprep-ai` |
| executing plans, Use, when, executing, implementation, plan, the, current, session | `executing-plans` |
| executive communication, Help, users, master, the, high-stakes, communication, required, to | `executive-communication` |
| expense management, Expense, claim, register:, claim, id,, employee, and, department, | `expense-management` |
| expense optimizer, Find, recurring, expenses, and, subscriptions, to, cut, or | `expense-optimizer` |
| expense report, Turn, a, pile, of, receipts, into, an, expense | `expense-report` |
| experimental design, Designs, experiments, and, studies, BEFORE, data, collected, choosing | `experimental-design` |
| exploratory data analysis, Performs, bounded, local, exploratory, analysis, explicitly, supported, scientific | `exploratory-data-analysis` |
| family assistant, Personal, assistant, for, the, [YOUR, LAST, NAME], family. | `family-assistant` |
| fastapi patterns, FastAPI, best, practices, covering, project, structure, Pydantic, schemas | `fastapi-patterns` |
| figma, Bring, Figma, into, HyperFrames, video, rendered, assets, brand | `figma` |
| file conversion, Use, when, the, user, needs, local, file, converted | `file-conversion` |
| finance analyst copilot, A, plain-English, finance, analyst, for, monthly, numbers, review, | `finance-analyst-copilot` |
| finance billing ops, Evidence-first, revenue,, pricing,, refunds,, team-billing,, and, billing-model, truth | `finance-billing-ops` |
| financial statement analysis, Analyse, the, three, financial, statements, for, profitability,, solvency, | `financial-statement-analysis` |
| finetuning method selection, Decide, whether, fine-tune, all, and, route, the, right | `finetuning-method-selection` |
| finishing a development branch, Use, when, implementation, complete, all, tests, pass, and | `finishing-a-development-branch` |
| flight search strategy, Canonical, multi-source, flight, search, strategy., Source, priority, (Duffel, | `flight-search-strategy` |
| founder sales, Help, founders, close, their, first, customers, and, build | `founder-sales` |
| free api keys, Use when an agent or operator needs LLM | `free-api-keys` |
| frontend design, UI design, visual design, aesthetic, typography, distinctive UI, not templated | `frontend-design` |
| frontend patterns, Frontend, development, patterns, for, React, Next, state, management | `frontend-patterns` |
| build UI, frontend, component, layout, responsive, accessible UI, production UI | `frontend-ui-engineering` |
| git, commit, branch, merge conflict, pull request, changelog, release, version, tag | `git-workflow-and-versioning` |
| giving feedback, Help, users, deliver, high-impact, feedback, that, drives, behavior | `giving-feedback` |
| goal tracking, Track, progress, toward, 3-year,, yearly,, monthly,, and, weekly | `goal-tracking` |
| golang patterns, Idiomatic, patterns, best, practices, and, conventions, for, building | `golang-patterns` |
| google certification, Teach, the, independent, Google, Cloud, Generative, AI, Leader, | `google-certification` |
| grafana dashboards, Create, and, manage, production, Grafana, dashboards, for, real-time | `grafana-dashboards` |
| grant finder, A, grant, research, analyst, that, profiles, official, program | `grant-finder` |
| grill, stress-test thinking, sharpen plan, interview me, challenge my idea | `grilling` |
| gws calendar, Google, Calendar:, Manage, calendars, and, events. | `gws-calendar` |
| gws calendar agenda, Google, Calendar:, Show, upcoming, events, across, all, calendars. | `gws-calendar-agenda` |
| gws calendar insert, Google, Calendar:, Create, a, new, event. | `gws-calendar-insert` |
| gws gmail, Gmail:, Send,, read,, and, manage, email. | `gws-gmail` |
| gws gmail triage, Gmail:, Show, unread, inbox, summary, (sender,, subject,, date). | `gws-gmail-triage` |
| gws shared, gws, CLI:, Shared, patterns, for, authentication,, global, flags, | `gws-shared` |
| gws tasks, Google, Tasks:, Manage, task, lists, and, tasks. | `gws-tasks` |
| gws workflow email to task, Google, Workflow:, Convert, a, Gmail, message, into, a | `gws-workflow-email-to-task` |
| health data, Query, Apple, Health, SQLite, database, for, vitals,, activity, | `health-data` |
| video, edit video, make video, HTML to video, render MP4, launch film, explainer, vertical clip, captions | `hyperframes` |
| hyperframes cli, HyperFrames, CLI, scaffold, check, frames, edit, timelines, preview | `hyperframes-cli` |
| video blocks, transitions, kinetic type, captions, charts, video components, ready-made visuals | `hyperframes-registry` |
| hypothesis generation, Formulates, evidence-bounded, scientific, questions, candidate, hypotheses, rival, explanations | `hypothesis-generation` |
| design audit, critique UI, polish UI, redesign, bolder, quieter, design system, DESIGN.md | `impeccable` |
| import transactions, Import, transactions, from, CSV,, OFX,, or, QIF, bank | `import-transactions` |
| implement incrementally, thin slices, small verifiable steps, feature flag rollout | `incremental-implementation` |
| internal comms, set, resources, help, write, all, kinds, internal, communications | `internal-comms` |
| internationalization i18n, Implement, internationalization, (i18n), best, practices, for, web, and | `internationalization-i18n` |
| interview me, clarify, what do I actually want, underspecified, grill me, are we sure | `interview-me` |
| interview prep, Mock, interview, coach, for, AI, engineering, roles,, built | `interview-prep` |
| interview prep generator, Generate, STAR, stories,, practice, questions,, and, talking, points | `interview-prep-generator` |
| inventory manager, An, inventory, analyst, for, pasted, sales, and, stock | `inventory-manager` |
| invoice aging, Track, unpaid, invoices, by, age, bucket, and, flag | `invoice-aging` |
| invoices billing, Invoice, and, billing, register:, invoice, number,, client,, project, | `invoices-billing` |
| javascript testing patterns, Implement, comprehensive, testing, strategies, using, Jest, Vitest, and | `javascript-testing-patterns` |
| job estimate builder, Turns, a, tradesperson's, dictated, notes, from, a, site | `job-estimate-builder` |
| k8s security policies, Implement, Kubernetes, security, policies, including, NetworkPolicy, PodSecurityPolicy, and | `k8s-security-policies` |
| kpi dashboard design, Design, effective, KPI, dashboards, with, metrics, selection,, visualization | `kpi-dashboard-design` |
| kubernetes patterns, Kubernetes, workload, patterns, resource, management, RBAC, probes, autoscaling | `kubernetes-patterns` |
| langchain architecture, Design, LLM, applications, using, LangChain, and, LangGraph, for | `langchain-architecture` |
| language tutor, Run, a, persistent,, adaptive, language-learning, workspace, —, diagnose | `language-tutor` |
| learn, Cognitive, science-based, AI, tutor, that, won't, let, you | `learn` |
| lesson generator, Build, compact,, standalone, multi-lesson, course, artifacts, with, lesson | `lesson-generator` |
| linkedin post writer, Draft, a, new, LinkedIn, post, from, a, topic, | `linkedin-post-writer` |
| linkedin profile optimizer, Audit, and, rewrite, a, LinkedIn, profile, end-to-end, for | `linkedin-profile-optimizer` |
| literature review, systematic review, PubMed, arXiv, research synthesis, screening papers | `literature-review` |
| LLM eval, evaluate model, eval harness, benchmark LLM, RAG eval, agent eval | `llm-evaluation` |
| loan application prep, Assembles, a, small, business, loan, package, in, the | `loan-application-prep` |
| local llm ollama, Run single-machine Ollama with sane models, context, and | `local-llm-ollama` |
| local voice mcp, Speak aloud, synthesize local text-to-speech audio, and manage | `local-voice-mcp` |
| localization l10n, Implement, localization, (l10n), best, practices, to, adapt, applications | `localization-l10n` |
| lora qlora recipes, Configure, LoRA, and, QLoRA, supervised, fine-tuning, with, current | `lora-qlora-recipes` |
| markdown mermaid writing, Writes, scientific, Markdown, documentation, and, Mermaid, diagrams, for | `markdown-mermaid-writing` |
| market research reports, Builds, evidence-traceable, market, research, reports, and, assumption-driven | `market-research-reports` |
| pitch deck, pitch, VC pitch, audit deck, startup pitch, investor deck | `master-pitcher` |
| MCP server, Model Context Protocol, build MCP, MCP tools, wrap API for Claude | `mcp-builder` |
| mcpa certification, AI-native, tutor, and, onboarding, workflow, for, the, MCPA | `mcpa-certification` |
| meal planning, Use, when, building, or, editing, a, Cooklang, meal | `meal-planning` |
| video media, music, sound effects, images, voiceover, avatar, footage, colour grade, video assets | `media-use` |
| meeting actions ledger, Track, the, action, items, agreed, across, project, meetings | `meeting-actions-ledger` |
| meeting notes, Structure, and, format, meeting, notes, following, PM, best | `meeting-notes` |
| memory management, Two-tier, memory, system, that, makes, Claude, a, true | `memory-management` |
| ml pipeline workflow, Build, end-to-end, MLOps, pipelines, from, data, preparation, through | `ml-pipeline-workflow` |
| ML workflow, machine learning experiment, ML pipeline, train model, ML project workflow | `mle-workflow` |
| month end close, Run, a, monthly, bookkeeping, close, checklist, with, reconciliation. | `month-end-close` |
| monthly, Monthly, review, and, planning., Roll, up, weekly, reviews, | `monthly` |
| motion foundations, Motion, tokens, spring, presets, performance, rules, device, adaptation | `motion-foundations` |
| negotiation, Tactical, negotiation, framework, based, on, Chris, Voss's, "Never | `negotiation` |
| net worth, Calculate, net, worth, from, assets, and, liabilities, with | `net-worth` |
| not a vibe coder, Turns vague prompts into 8 structured planning files | `not-a-vibe-coder` |
| observability and instrumentation, Instruments, code, production, behavior, visible, and, diagnosable, Use | `observability-and-instrumentation` |
| obsidian vault ops, Read, and, write, Obsidian, vault, files,, manage, wiki-links, | `obsidian-vault-ops` |
| offer comparison analyzer, Compare, multiple, job, offers, side-by-side, with, total, compensation | `offer-comparison-analyzer` |
| ollama stack, Run local LLM workloads with Ollama, Open WebUI, | `ollama-stack` |
| osint investigation, Sparse-clue, OSINT, investigation, methodology, for, extracting, overlooked, leads | `osint-investigation` |
| pakistan payments stack, Design, and, implement, production-grade, Pakistani, payment, integrations, (JazzCash, | `pakistan-payments-stack` |
| pantry, Use, when, the, user, asks, about, pantry, or | `pantry` |
| find paper, search papers, PubMed, arXiv, citations, open access, scholarly search | `paper-lookup` |
| payroll prep copilot, Coordinates, a, small, business's, payroll, month, without, doing | `payroll-prep-copilot` |
| pci compliance, Implement, PCI, DSS, compliance, requirements, for, secure, handling | `pci-compliance` |
| PDF, read PDF, edit PDF, merge PDF, split PDF, OCR, fill PDF form, extract tables PDF | `pdf` |
| peer review, Prepares, evidence-bounded, constructive, peer-review, drafts, and, structured, manuscript | `peer-review` |
| performance, slow code, optimise, Core Web Vitals, load time, N+1 query, profiling | `performance-optimization` |
| plan trip, Guided, trip, planning, workflow., Asks, destination,, dates,, travelers, | `plan-trip` |
| plan tasks, break down work, task breakdown, estimate scope, order tasks | `planning-and-task-breakdown` |
| playground, Creates, interactive, HTML, playgrounds, self-contained, single-file, explorers, that | `playground` |
| portfolio case study writer, Transform, resume, bullets, into, detailed, portfolio, case, studies | `portfolio-case-study-writer` |
| postgres patterns, PostgreSQL, database, patterns, for, query, optimization, schema, design | `postgres-patterns` |
| postmortem writing, Write, effective, blameless, postmortems, with, root, cause, analysis | `postmortem-writing` |
| slides, PowerPoint, pptx, pitch deck, presentation, slide deck, create slides | `pptx` |
| pr and press, Help, users, design, and, execute, a, press, strategy | `pr-and-press` |
| presentation builder, Builds, spoken, PowerPoint, presentations, through, gated, script,, visual, | `presentation-builder` |
| presentation deck, Build, an, evidence-linked, slide, register, after, context-first, intake. | `presentation-deck` |
| pricing optimizer, Analyze, pricing, against, costs, and, margins, to, optimize | `pricing-optimizer` |
| pricing strategy, Design, pricing,, packaging,, and, monetization, strategies, based, on | `pricing-strategy` |
| prisma patterns, Prisma, ORM, patterns, for, TypeScript, backends, schema, design | `prisma-patterns` |
| profit loss, Generate, a, profit, and, loss, statement, for, any | `profit-loss` |
| prompt optimizer, Analyze, draft, prompts, detect, intent, and, missing, context | `prompt-optimizer` |
| proposal writer, Create, compelling, business, proposals, that, win, deals, and | `proposal-writer` |
| public speaking, Help, users, master, the, art, of, public, speaking | `public-speaking` |
| python patterns, Pythonic, idioms, PEP, standards, type, hints, and, best | `python-patterns` |
| python testing, Python, testing, strategies, using, pytest, TDD, methodology, fixtures | `python-testing` |
| RAG, chatbot, retrieval, embeddings, vector search, chatbot over documents | `rag-implementation` |
| rails patterns, Ruby, Rails, framework, patterns, for, and, apps | `rails-patterns` |
| react patterns, React, patterns, including, hooks, discipline, server, client, component | `react-patterns` |
| react performance, React, and, Next, performance, optimization, patterns, adapted, from | `react-performance` |
| readme best practices, Structure,, tone,, and, content, conventions, for, writing, effective | `readme-best-practices` |
| recipe plan weekly schedule, Review, your, Google, Calendar, week,, identify, gaps,, and | `recipe-plan-weekly-schedule` |
| recsys pipeline architect, Design, composable, recommendation, ranking, and, feed, pipelines, using | `recsys-pipeline-architect` |
| redis patterns, Redis, data, structure, patterns, caching, strategies, distributed, locks | `redis-patterns` |
| remotion to hyperframes, Bring, existing, video, code, footage, into, HyperFrames, and | `remotion-to-hyperframes` |
| research grants, Supports, research, proposal, preparation, and, review, for, NSF | `research-grants` |
| research lookup, Compiles, current, scholarly, evidence, for, scientific, manuscript, research | `research-lookup` |
| research paper writing, Improve, academic, paper, writing, quality, for, ML/CV/NLP-style, papers | `research-paper-writing` |
| resume tailor, > | `resume-tailor` |
| revenue concentration, Assess, client, concentration, risk, using, revenue, share, and | `revenue-concentration` |
| reverse any video, Rebuild, any, video, file, editable, HyperFrames, project, motion | `reverse-any-video` |
| review, Smart, review, router., Detects, context, (morning,, Sunday,, end | `review` |
| running meetings, Help, users, master, the, art, of, facilitating, productive, | `running-meetings` |
| runway calculator, Calculate, months, of, cash, runway, at, current, burn | `runway-calculator` |
| rust patterns, Idiomatic, Rust, patterns, ownership, error, handling, traits, concurrency | `rust-patterns` |
| saas pricing strategist, Design,, optimize,, and, test, pricing, strategies, for, SaaS | `saas-pricing-strategist` |
| salary negotiation prep, Research, market, rates,, build, negotiation, strategy,, and, create | `salary-negotiation-prep` |
| sales enablement, Create, sales, collateral, such, as, decks,, one-pagers,, objection | `sales-enablement` |
| sales forecast, Forecast, sales, from, historical, data, using, trend, and | `sales-forecast` |
| sales pipeline copilot, A, persistent, sales, assistant, that, personalizes, outreach,, preps | `sales-pipeline-copilot` |
| sales profit health audit, Audit, two, adjacent, 7-day, e-commerce, order, windows, for | `sales-profit-health-audit` |
| scientific critical thinking, Evaluates, scientific, claims, and, evidence, quality, Applies, experimental | `scientific-critical-thinking` |
| scientific slides, Builds, slide, decks, and, presentations, for, research, talks | `scientific-slides` |
| scientific visualization, Creates, and, audits, truthful, accessible, publication-ready, scientific, figures | `scientific-visualization` |
| scientific writing, Drafts, revises, and, audits, scientific, manuscripts, reports, with | `scientific-writing` |
| scikit-learn, classification, regression, clustering, ML pipeline, model evaluation, sklearn | `scikit-learn` |
| search, Search, vault, content, by, keyword, using, Grep., Zero | `search` |
| secrets management, Implement, secure, secrets, management, for, pipelines, using, Vault | `secrets-management` |
| security, harden, vulnerability, OWASP, auth, input validation, audit dependencies, XSS, SQL injection | `security-and-hardening` |
| shopping list, Use, when, the, user, asks, for, a, shopping | `shopping-list` |
| sigma, Personalized, 1-on-1, AI, tutor, using, Bloom's, 2-Sigma, mastery | `sigma` |
| create skill, make skill, improve skill, skill eval, write a skill, optimise skill | `skill-creator` |
| slack gif creator, Knowledge, and, utilities, for, creating, animated, GIFs, optimized | `slack-gif-creator` |
| slides, Create, strategic, HTML, presentations, with, Chart, design, tokens | `slides` |
| slideshow, Build, HyperFrames, present, live, slides, fragment, reveals | `slideshow` |
| smart categorize, Auto-categorize, uncategorized, transactions, using, vendor, pattern, matching. | `smart-categorize` |
| social, When, the, user, wants, organic, social, content, for | `social` |
| sop studio, Turns, a, spoken, ramble, about, how, a, task | `sop-studio` |
| official docs, source-cited code, verify against docs, framework docs, authoritative code | `source-driven-development` |
| spec, specification, PRD, requirements, spec before code, write spec | `spec-driven-development` |
| spline 3d integration, Use when adding interactive 3D scenes from Spline.design | `spline-3d-integration` |
| springboot patterns, Spring, Boot, architecture, patterns, REST, API, design, layered | `springboot-patterns` |
| startup financial modeling, Build, comprehensive, year, financial, models, with, revenue, projections | `startup-financial-modeling` |
| startup metrics framework, Calculate, startup, metrics, including, CAC,, LTV,, payback,, churn | `startup-metrics-framework` |
| statistical analysis, Guided, statistical, analysis, for, research, data, test, selection | `statistical-analysis` |
| streak, Universal, challenge, tracker, with, flexible, cadence,, intelligent, insights, | `streak` |
| style sampling, Make, new, episode, proven, video, style, Collage, Explainer | `style-sampling` |
| subagents, parallel agents, execute plan, delegate to subagents, multi-agent | `subagent-driven-development` |
| subscription audit, Find, recurring, subscriptions,, calculate, total, cost,, and, flag | `subscription-audit` |
| debug, bug, test failure, crash, diagnose bug, fix bug, unexpected behaviour | `systematic-debugging` |
| task management, Simple, task, management, using, a, shared, TASKS.md, file. | `task-management` |
| teach, Teach, the, user, a, new, skill, or, concept, | `teach` |
| tech resume, Write, tailored, tech, resumes, and, cover, letters, aimed | `tech-resume` |
| technical job search, Use, this, skill, when, a, software, engineer, asks | `technical-job-search` |
| technical writing, Expert, technical, writing, guidelines, for, creating, clear,, in-depth | `technical-writing` |
| terraform patterns, Terraform, and, OpenTofu, infrastructure-as-code, patterns, for, project, layout | `terraform-patterns` |
| TDD, test first, red-green-refactor, write tests first, failing test | `test-driven-development` |
| theme factory, Toolkit, for, styling, artifacts, with, theme, These | `theme-factory` |
| to spec, Turn, the, current, conversation, into, spec, and, publish | `to-spec` |
| to tickets, Break, plan, spec, the, current, conversation, into, set | `to-tickets` |
| trip calculator, Cash, vs, points, trip, cost, comparison., Factors, in | `trip-calculator` |
| trip planner, Full, trip, planning, orchestration., Combines, flight, search,, hotel | `trip-planner` |
| typescript advanced types, Master, TypeScript, advanced, type, system, including, generics, conditional | `typescript-advanced-types` |
| typescript patterns, TypeScript, patterns, for, strict, type-safe, maintainable, code, modern | `typescript-patterns` |
| ui styling, Create, beautiful, accessible, user, interfaces, with, shadcn, components | `ui-styling` |
| universal exam cram coach, 临考复习教练, /, Exam, cram, coach., 学生给一个课程资料文件夹（课件, PDF/PPTX/DOCX/笔记/作业/答案/真题/公式表），它以题目为核心讲课：一道题一道题讲，讲义知识点讲在第一次用到它的那道题里，每道解答从公式表上的初始公式写起，先给“第一眼”直觉，再出改一个条件的变形题，按评分标准逐行对照学生自己的答案，记错因、进度和笔记，按考试日期排计划、做小抄，并标明每句话是否来自资料。触发词：期末、期中、考试、备考、复习、突击、刷题、真题、作业讲解、变形题、错题本、划重点、小抄、复习计划、考研、考证、课件讲解。Use, when | `universal-exam-cram-coach` |
| using git worktrees, Use, when, starting, feature, work, that, needs, isolation | `using-git-worktrees` |
| uv package manager, Master, the, package, manager, for, fast, Python, dependency | `uv-package-manager` |
| vendor contract reviewer, Reads, a, pasted, vendor,, software,, lease, or, supplier | `vendor-contract-reviewer` |
| vendor contractor management, Vendor, register:, name,, type,, services,, contact,, linked, contract | `vendor-contractor-management` |
| verify, done, complete, passing, check before claiming done, evidence, confirm it works | `verification-before-completion` |
| videodb, Ingest, index, search, edit, and, monitor, video | `videodb` |
| vue patterns, Vue, Composition, API, patterns, component, architecture, reactivity, best | `vue-patterns` |
| wayfinder, Plan, huge, chunk, work, more, than, one, agent | `wayfinder` |
| web artifact, HTML artifact, React artifact, Tailwind, shadcn, interactive artifact | `web-artifacts-builder` |
| web perimeter owasp 2025 audit, Passive, non-destructive, web, perimeter, security, auditing, mapped, OWASP | `web-perimeter-owasp-2025-audit` |
| test web app, Playwright, browser test, screenshot, UI test, verify site, browser logs | `webapp-testing` |
| weekly, Facilitate, weekly, review, process, with, reflection,, goal, alignment, | `weekly` |
| write plan, implementation plan, plan before code, multi-step plan | `writing-plans` |
| writing prds, Help, users, transform, abstract, ideas, into, actionable, project | `writing-prds` |
| write skill, create skill, skill format, verify skill, skill testing | `writing-skills` |
| written communication, Help, users, master, professional, writing, to, bridge, gaps | `written-communication` |
| spreadsheet, Excel, xlsx, CSV, formulas, edit spreadsheet, read spreadsheet | `xlsx` |
| youtube notetaker, Turn, any, YouTube, talk, into, a, studyable,, interactive | `youtube-notetaker` |
| zero based budget, Allocate, every, dollar, of, income, to, a, category | `zero-based-budget` |

## Example routings

- "@all-skills make a landing page for my bakery" → read the registry,
  match "landing page" → `frontend-ui-engineering` (+ `boring-marketing-seo-content` for the copy).
- "@all-skills edit my vlog and add captions" → `hyperframes` + `media-use`.
- "@all-skills help me apply for jobs" → `tech-resume` (+ `interview-prep-generator` for prep, `linkedin-profile-optimizer` for LinkedIn).
- "@all-skills make my CV" → `tech-resume` (+ `academic-cv-builder` for an academic CV).
- "@all-skills audit my site's SEO" → `boring-marketing-site-audit` (+ `blitz-seo` for the sprint).
- "@all-skills build a chatbot over my PDFs" → `rag-implementation` (+ `mcp-builder` if it needs an MCP server).
- "@all-skills review my code before I merge" → `code-review-and-quality` (+ `security-and-hardening` for the security pass).
