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
50 SKILL.md files. The registry is the only file you read at routing time.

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
"Routed via @all-skills → landing-pages + copywriting." The user should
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
| design UI, layout, wireframe, mockup, colour, typography, user flow | `ui-design` |
| build / code a website, React, HTML/CSS, component, responsive | `frontend-dev` |
| landing page, sales page, hero, conversion, signup page | `landing-pages` |
| edit video, cut, transitions, captions, reels, shorts, timeline | `video-editing` |
| write a video script, narration, storyboard, hook, voiceover script | `video-scripting` |
| dub, subtitle, translate video, SRT, captions, lip-sync | `dubbing-subtitles` |
| YouTube channel, upload, title, thumbnail plan, grow channel | `youtube-creator` |
| podcast, audio show, episode, record, publish audio | `podcast-production` |
| edit photo, retouch, remove background, colour correct, resize | `photo-editing` |
| logo, poster, banner, brand kit, graphic, flyer, social graphic | `graphic-design` |
| YouTube thumbnail, click-through, thumbnail text | `thumbnails` |
| product photo, clean up a product shot, listing photo | `product-shots` |
| generate an image, AI art, illustration, prompt an image model | `image-generation` |
| Python script, automate, parse file, data script | `python-dev` |
| full website / web app, backend, database, full-stack | `web-dev` |
| connect an API, OAuth, webhook, third-party service, SDK | `api-integration` |
| bug, error, crash, not working, fix code, stack trace | `debugging` |
| review code, quality, security, refactor, best practice | `code-review` |
| write tests, unit test, test coverage, QA, verify behaviour | `testing` |
| git, commit, branch, merge conflict, pull request, GitHub | `git-github` |
| deploy, hosting, domain, Vercel, CI/CD, go live, server | `deployment` |
| analyse data, spreadsheet data, chart, statistics, CSV, insight | `data-analysis` |
| machine learning, train a model, classification, prediction | `ml-basics` |
| chatbot, RAG, LLM app, AI agent, embeddings, vector search | `llm-apps` |
| write a better prompt, prompt engineering, system prompt | `prompt-engineering` |
| transcribe audio/video, speech to text, meeting transcript | `transcription` |
| Word/PDF document, report, letter, contract, write a doc | `documents` |
| Excel/Sheets, formula, budget sheet, table, pivot | `spreadsheets` |
| slides, deck, pitch, presentation, PowerPoint | `presentations` |
| CV, resume, cover letter, job application, LinkedIn profile | `resume-cv` |
| ad copy, sales copy, tagline, product description, write to sell | `copywriting` |
| translate text, language, Urdu/English, localise | `translation` |
| Instagram/TikTok/X post, content calendar, grow social, viral | `social-media` |
| rank on Google, keywords, backlinks, SEO, meta tags, sitemap | `seo` |
| email campaign, newsletter, drip, cold email, mailing list | `email-marketing` |
| run ads, Facebook/Google ads, ad budget, targeting, ROAS | `ads` |
| online store, Shopify, sell online, product listing, checkout | `ecommerce` |
| Fiverr, Upwork, freelance gig, find clients, price a service | `freelancing` |
| schedule, meeting, calendar, find a time, invite, timezone | `scheduling` |
| inbox, read/reply email, triage mail, draft an email | `email-management` |
| to-do, tasks, organise work, priorities, kanban | `task-management` |
| plan a trip, itinerary, where to go, holiday plan | `travel-planning` |
| book a flight / hotel, cheapest fare, check-in, flight status | `flight-hotel-booking` |
| buy a product, compare prices, find a deal, gift idea | `shopping` |
| order food, delivery, restaurant, takeaway | `food-ordering` |
| workout, fitness, diet, health, sleep, steps, training plan | `fitness` |
| set a goal, habit, track progress, milestone, accountability | `goals` |
| meeting notes, follow up, action items, recap a meeting | `meeting-follow-up` |
| research a topic, compare options, find sources, deep dive | `web-research` |
| is this true, verify a claim, check a fact, source check | `fact-checking` |

## Example routings

- "@all-skills make a landing page for my bakery" → read the registry,
  match "landing page" → `landing-pages` (+ `copywriting` for the hero text).
- "@all-skills edit my vlog and add Urdu subtitles" → `video-editing` + `dubbing-subtitles`.
- "@all-skills help me apply for jobs" → `resume-cv` (+ `email-management` for applications).
- "@all-skills plan a trip to Istanbul and book flights" → `travel-planning` + `flight-hotel-booking`.
- "@all-skills build a chatbot over my PDFs" → `llm-apps` (+ `api-integration` if it needs deploying).
