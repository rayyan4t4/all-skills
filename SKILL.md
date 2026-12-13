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
312 SKILL.md files. The registry is the only file you read at routing time.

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
| accountant handoff pack, Assembles, month-end,, quarter-end,, or, year-end, into, one, clean | `accountant-handoff-pack` |
| accounting software selection, Scores, shortlisted, accounting, packages, against, 57, evidence-backed, fields, | `accounting-software-selection` |
| arabic writing, This, skill, helps, you, produce, Arabic, that, a | `arabic-writing` |
| avoid ai writing, Audit, and, rewrite, prose, so, it, stops, reading | `avoid-ai-writing` |
| aws certification, Choose, an, AWS, certification,, study, the, offline, AWS | `aws-certification` |
| better writing, Writes, and, reviews, interface, copy,, from, labels, and | `better-writing` |
| billing automation, Build, automated, billing, systems, for, recurring, payments,, invoicing, | `billing-automation` |
| book study, Reading, coach:, guides, users, through, books, systematically, with | `book-study` |
| booking guidance, Step-by-step, guidance, for, booking, award, flights., Covers, the | `booking-guidance` |
| bookkeeping basics, Set, up, and, maintain, basic, bookkeeping, for, a | `bookkeeping-basics` |
| boring marketing newsletter, Plan, and, draft, newsletter, editions, with, a, clear | `boring-marketing-newsletter` |
| boutique resume agency, Boutique, resume, agency, for, building,, critiquing,, rewriting,, and | `boutique-resume-agency` |
| break even calc, Calculate, break-even, revenue, by, separating, fixed, and, variable | `break-even-calc` |
| budget cash flow, Budget, against, actual, by, department,, category, and, period, | `budget-cash-flow` |
| budget planner, Turn, a, business, plan, into, an, annual, or | `budget-planner` |
| business continuity, Develop, business, continuity, plans, and, impact, analysis., Implement | `business-continuity` |
| business plan, Turn, a, project, idea, into, a, full, business | `business-plan` |
| calendar management, Manage, calendar, events,, check, conflicts,, handle, scheduling, from | `calendar-management` |
| career ops, Open-source, AI, job, search, agent, --, evaluate, offers, | `career-ops` |
| cash flow forecast, Project, future, cash, flow, using, historical, trends, and | `cash-flow-forecast` |
| changelog generator, Generate, release, notes, from, git, commits,, updates,, or | `changelog-generator` |
| claude certification, AI-native, tutor, and, onboarding, workflow, for, the, four | `claude-certification` |
| client profitability, Analyze, revenue, and, costs, per, client, to, find | `client-profitability` |
| client revisions, Use, for, client, revisions, requests, such, as, “stop | `client-revisions` |
| cold email, When, the, user, wants, to, write, or, run | `cold-email` |
| compare flights, Unified, flight, comparison, across, cash, (Duffel,, Ignav),, award | `compare-flights` |
| compare hotels, Unified, hotel, comparison, across, Chase, Edit,, Amex, FHR/THC, | `compare-hotels` |
| content strategy, When, the, user, wants, to, plan, content,, or | `content-strategy` |
| contract and proposal writer, Draft, business, proposals,, SOWs,, NDAs,, MSAs,, and, freelance | `contract-and-proposal-writer` |
| contract document renewal, Contract, register:, counterparty,, owner,, start, and, end, dates, | `contract-document-renewal` |
| contractor tracking, Monitor, 1099, contractor, payments, and, flag, $600, threshold. | `contractor-tracking` |
| copy editing, When, the, user, wants, to, edit,, tighten,, proofread, | `copy-editing` |
| copywriting, When, the, user, wants, to, write, or, rewrite | `copywriting` |
| course guide, Topic, router, for, the, AI, Engineering, from, Scratch | `course-guide` |
| cover letter, > | `cover-letter` |
| customer billing ops, Operate, customer, billing, workflows, such, as, subscriptions,, refunds, | `customer-billing-ops` |
| daily, Create, daily, notes, and, manage, morning,, midday,, and | `daily` |
| daydream, Multi-agent, system, that, mines, the, Obsidian, vault, for | `daydream` |
| debt payoff, Build, avalanche, or, snowball, debt, payoff, plans, with | `debt-payoff` |
| discovery call copilot, Preps, every, discovery, call, from, the, lead's, website | `discovery-call-copilot` |
| doctorg, Evidence-based, health, research, using, tiered, trusted, sources, with | `doctorg` |
| doordash allergy shield, Persistent, dietary, safety, layer, for, DoorDash, CLI, (dd-cli) | `doordash-allergy-shield` |
| doordash order playbooks, Named,, context-bound, saved, DoorDash, orders, ("post-gym",, "late-night, deploy") | `doordash-order-playbooks` |
| email drafter, > | `email-drafter` |
| email management, Handle, email, tasks, (checking, inbox,, drafting, replies,, managing | `email-management` |
| email marketing bible, Email, marketing, operating, manual, for, AI, agents,, with | `email-marketing-bible` |
| emergency fund, Calculate, emergency, fund, target, and, track, savings, progress | `emergency-fund` |
| employment contract templates, Create, employment, contracts,, offer, letters,, and, HR, policy | `employment-contract-templates` |
| exam prep guide builder, A, study, guide, (one, or, several, `.md`, files) | `exam-prep-guide-builder` |
| executive communication, Help, users, master, the, high-stakes, communication, required, to | `executive-communication` |
| expense management, Expense, claim, register:, claim, id,, employee, and, department, | `expense-management` |
| expense optimizer, Find, recurring, expenses, and, subscriptions, to, cut, or | `expense-optimizer` |
| expense report, Turn, a, pile, of, receipts, into, an, expense | `expense-report` |
| family assistant, Personal, assistant, for, the, [YOUR, LAST, NAME], family. | `family-assistant` |
| finance analyst copilot, A, plain-English, finance, analyst, for, monthly, numbers, review, | `finance-analyst-copilot` |
| finance billing ops, Evidence-first, revenue,, pricing,, refunds,, team-billing,, and, billing-model, truth | `finance-billing-ops` |
| financial statement analysis, Analyse, the, three, financial, statements, for, profitability,, solvency, | `financial-statement-analysis` |
| flight search strategy, Canonical, multi-source, flight, search, strategy., Source, priority, (Duffel, | `flight-search-strategy` |
| founder sales, Help, founders, close, their, first, customers, and, build | `founder-sales` |
| giving feedback, Help, users, deliver, high-impact, feedback, that, drives, behavior | `giving-feedback` |
| goal tracking, Track, progress, toward, 3-year,, yearly,, monthly,, and, weekly | `goal-tracking` |
| google certification, Teach, the, independent, Google, Cloud, Generative, AI, Leader, | `google-certification` |
| grant finder, A, grant, research, analyst, that, profiles, official, program | `grant-finder` |
| gws calendar, Google, Calendar:, Manage, calendars, and, events. | `gws-calendar` |
| gws calendar agenda, Google, Calendar:, Show, upcoming, events, across, all, calendars. | `gws-calendar-agenda` |
| gws calendar insert, Google, Calendar:, Create, a, new, event. | `gws-calendar-insert` |
| gws gmail, Gmail:, Send,, read,, and, manage, email. | `gws-gmail` |
| gws gmail triage, Gmail:, Show, unread, inbox, summary, (sender,, subject,, date). | `gws-gmail-triage` |
| gws shared, gws, CLI:, Shared, patterns, for, authentication,, global, flags, | `gws-shared` |
| gws tasks, Google, Tasks:, Manage, task, lists, and, tasks. | `gws-tasks` |
| gws workflow email to task, Google, Workflow:, Convert, a, Gmail, message, into, a | `gws-workflow-email-to-task` |
| health data, Query, Apple, Health, SQLite, database, for, vitals,, activity, | `health-data` |
| import transactions, Import, transactions, from, CSV,, OFX,, or, QIF, bank | `import-transactions` |
| internationalization i18n, Implement, internationalization, (i18n), best, practices, for, web, and | `internationalization-i18n` |
| interview prep, Mock, interview, coach, for, AI, engineering, roles,, built | `interview-prep` |
| interview prep generator, Generate, STAR, stories,, practice, questions,, and, talking, points | `interview-prep-generator` |
| inventory manager, An, inventory, analyst, for, pasted, sales, and, stock | `inventory-manager` |
| invoice aging, Track, unpaid, invoices, by, age, bucket, and, flag | `invoice-aging` |
| invoices billing, Invoice, and, billing, register:, invoice, number,, client,, project, | `invoices-billing` |
| job estimate builder, Turns, a, tradesperson's, dictated, notes, from, a, site | `job-estimate-builder` |
| kpi dashboard design, Design, effective, KPI, dashboards, with, metrics, selection,, visualization | `kpi-dashboard-design` |
| language tutor, Run, a, persistent,, adaptive, language-learning, workspace, —, diagnose | `language-tutor` |
| learn, Cognitive, science-based, AI, tutor, that, won't, let, you | `learn` |
| lesson generator, Build, compact,, standalone, multi-lesson, course, artifacts, with, lesson | `lesson-generator` |
| linkedin post writer, Draft, a, new, LinkedIn, post, from, a, topic, | `linkedin-post-writer` |
| linkedin profile optimizer, Audit, and, rewrite, a, LinkedIn, profile, end-to-end, for | `linkedin-profile-optimizer` |
| loan application prep, Assembles, a, small, business, loan, package, in, the | `loan-application-prep` |
| localization l10n, Implement, localization, (l10n), best, practices, to, adapt, applications | `localization-l10n` |
| markdown mermaid writing, Writes, scientific, Markdown, documentation, and, Mermaid, diagrams, for | `markdown-mermaid-writing` |
| mcpa certification, AI-native, tutor, and, onboarding, workflow, for, the, MCPA | `mcpa-certification` |
| meal planning, Use, when, building, or, editing, a, Cooklang, meal | `meal-planning` |
| meeting actions ledger, Track, the, action, items, agreed, across, project, meetings | `meeting-actions-ledger` |
| meeting notes, Structure, and, format, meeting, notes, following, PM, best | `meeting-notes` |
| memory management, Two-tier, memory, system, that, makes, Claude, a, true | `memory-management` |
| month end close, Run, a, monthly, bookkeeping, close, checklist, with, reconciliation. | `month-end-close` |
| monthly, Monthly, review, and, planning., Roll, up, weekly, reviews, | `monthly` |
| negotiation, Tactical, negotiation, framework, based, on, Chris, Voss's, "Never | `negotiation` |
| net worth, Calculate, net, worth, from, assets, and, liabilities, with | `net-worth` |
| obsidian vault ops, Read, and, write, Obsidian, vault, files,, manage, wiki-links, | `obsidian-vault-ops` |
| offer comparison analyzer, Compare, multiple, job, offers, side-by-side, with, total, compensation | `offer-comparison-analyzer` |
| pakistan payments stack, Design, and, implement, production-grade, Pakistani, payment, integrations, (JazzCash, | `pakistan-payments-stack` |
| pantry, Use, when, the, user, asks, about, pantry, or | `pantry` |
| payroll prep copilot, Coordinates, a, small, business's, payroll, month, without, doing | `payroll-prep-copilot` |
| pci compliance, Implement, PCI, DSS, compliance, requirements, for, secure, handling | `pci-compliance` |
| plan trip, Guided, trip, planning, workflow., Asks, destination,, dates,, travelers, | `plan-trip` |
| portfolio case study writer, Transform, resume, bullets, into, detailed, portfolio, case, studies | `portfolio-case-study-writer` |
| pr and press, Help, users, design, and, execute, a, press, strategy | `pr-and-press` |
| presentation builder, Builds, spoken, PowerPoint, presentations, through, gated, script,, visual, | `presentation-builder` |
| presentation deck, Build, an, evidence-linked, slide, register, after, context-first, intake. | `presentation-deck` |
| pricing optimizer, Analyze, pricing, against, costs, and, margins, to, optimize | `pricing-optimizer` |
| pricing strategy, Design, pricing,, packaging,, and, monetization, strategies, based, on | `pricing-strategy` |
| profit loss, Generate, a, profit, and, loss, statement, for, any | `profit-loss` |
| proposal writer, Create, compelling, business, proposals, that, win, deals, and | `proposal-writer` |
| public speaking, Help, users, master, the, art, of, public, speaking | `public-speaking` |
| readme best practices, Structure,, tone,, and, content, conventions, for, writing, effective | `readme-best-practices` |
| recipe plan weekly schedule, Review, your, Google, Calendar, week,, identify, gaps,, and | `recipe-plan-weekly-schedule` |
| research paper writing, Improve, academic, paper, writing, quality, for, ML/CV/NLP-style, papers | `research-paper-writing` |
| resume tailor, > | `resume-tailor` |
| revenue concentration, Assess, client, concentration, risk, using, revenue, share, and | `revenue-concentration` |
| review, Smart, review, router., Detects, context, (morning,, Sunday,, end | `review` |
| running meetings, Help, users, master, the, art, of, facilitating, productive, | `running-meetings` |
| runway calculator, Calculate, months, of, cash, runway, at, current, burn | `runway-calculator` |
| saas pricing strategist, Design,, optimize,, and, test, pricing, strategies, for, SaaS | `saas-pricing-strategist` |
| salary negotiation prep, Research, market, rates,, build, negotiation, strategy,, and, create | `salary-negotiation-prep` |
| sales enablement, Create, sales, collateral, such, as, decks,, one-pagers,, objection | `sales-enablement` |
| sales forecast, Forecast, sales, from, historical, data, using, trend, and | `sales-forecast` |
| sales pipeline copilot, A, persistent, sales, assistant, that, personalizes, outreach,, preps | `sales-pipeline-copilot` |
| sales profit health audit, Audit, two, adjacent, 7-day, e-commerce, order, windows, for | `sales-profit-health-audit` |
| search, Search, vault, content, by, keyword, using, Grep., Zero | `search` |
| shopping list, Use, when, the, user, asks, for, a, shopping | `shopping-list` |
| sigma, Personalized, 1-on-1, AI, tutor, using, Bloom's, 2-Sigma, mastery | `sigma` |
| smart categorize, Auto-categorize, uncategorized, transactions, using, vendor, pattern, matching. | `smart-categorize` |
| social, When, the, user, wants, organic, social, content, for | `social` |
| sop studio, Turns, a, spoken, ramble, about, how, a, task | `sop-studio` |
| startup metrics framework, Calculate, startup, metrics, including, CAC,, LTV,, payback,, churn | `startup-metrics-framework` |
| streak, Universal, challenge, tracker, with, flexible, cadence,, intelligent, insights, | `streak` |
| subscription audit, Find, recurring, subscriptions,, calculate, total, cost,, and, flag | `subscription-audit` |
| task management, Simple, task, management, using, a, shared, TASKS.md, file. | `task-management` |
| teach, Teach, the, user, a, new, skill, or, concept, | `teach` |
| tech resume, Write, tailored, tech, resumes, and, cover, letters, aimed | `tech-resume` |
| technical job search, Use, this, skill, when, a, software, engineer, asks | `technical-job-search` |
| technical writing, Expert, technical, writing, guidelines, for, creating, clear,, in-depth | `technical-writing` |
| trip calculator, Cash, vs, points, trip, cost, comparison., Factors, in | `trip-calculator` |
| trip planner, Full, trip, planning, orchestration., Combines, flight, search,, hotel | `trip-planner` |
| universal exam cram coach, 临考复习教练, /, Exam, cram, coach., 学生给一个课程资料文件夹（课件, PDF/PPTX/DOCX/笔记/作业/答案/真题/公式表），它以题目为核心讲课：一道题一道题讲，讲义知识点讲在第一次用到它的那道题里，每道解答从公式表上的初始公式写起，先给“第一眼”直觉，再出改一个条件的变形题，按评分标准逐行对照学生自己的答案，记错因、进度和笔记，按考试日期排计划、做小抄，并标明每句话是否来自资料。触发词：期末、期中、考试、备考、复习、突击、刷题、真题、作业讲解、变形题、错题本、划重点、小抄、复习计划、考研、考证、课件讲解。Use, when | `universal-exam-cram-coach` |
| vendor contract reviewer, Reads, a, pasted, vendor,, software,, lease, or, supplier | `vendor-contract-reviewer` |
| vendor contractor management, Vendor, register:, name,, type,, services,, contact,, linked, contract | `vendor-contractor-management` |
| weekly, Facilitate, weekly, review, process, with, reflection,, goal, alignment, | `weekly` |
| writing prds, Help, users, transform, abstract, ideas, into, actionable, project | `writing-prds` |
| written communication, Help, users, master, professional, writing, to, bridge, gaps | `written-communication` |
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
