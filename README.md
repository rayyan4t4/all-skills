# all-skills

**One repo. One mention. The right skill, picked automatically.**

People who use AI agents normally give the agent one skill per job — a UI
skill for UI work, a video skill for video work, and so on. This repo flips
that: install it once, then just write `@all-skills` in your prompt and the
agent picks the right skill(s) itself. You never have to name a skill again.

```text
@all-skills make a landing page for my bakery
@all-skills edit my vlog and add Urdu subtitles
@all-skills help me apply for jobs
@all-skills plan a trip to Istanbul and book flights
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
   "Routed via @all-skills → landing-pages + copywriting."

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
@all-skills write a CV for a Python internship
```

You should see it route to `resume-cv` (and say so) — without you naming it.

## Skills included (50 in v1)

| Skill | Use |
|---|---|
| `ui-design` | Interfaces, layouts, wireframes, colours, user flows |
| `frontend-dev` | Website front ends: HTML, CSS, JS, React |
| `landing-pages` | Landing / sales pages that convert |
| `video-editing` | Cut, pace, caption, export video |
| `video-scripting` | Video scripts, narration, storyboards |
| `dubbing-subtitles` | Dubbing and subtitles (SRT/VTT) |
| `youtube-creator` | Plan, publish, grow a YouTube channel |
| `podcast-production` | Podcast episodes, idea to publish |
| `photo-editing` | Retouch, colour-correct, prepare photos |
| `graphic-design` | Logos, posters, banners, brand graphics |
| `thumbnails` | Thumbnails that earn the click |
| `product-shots` | Clean product photos for listings |
| `image-generation` | Generate images with an AI image model |
| `python-dev` | Python scripts, tools, automation |
| `web-dev` | Full websites / web apps with backend + database |
| `api-integration` | Third-party APIs, OAuth, webhooks |
| `debugging` | Find and fix bugs, errors, crashes |
| `code-review` | Review code for quality and security |
| `testing` | Tests and QA |
| `git-github` | Git, branches, PRs, GitHub |
| `deployment` | Hosting, domains, DNS, go live |
| `data-analysis` | Clean data, charts, answer with numbers |
| `ml-basics` | Train and evaluate ML models |
| `llm-apps` | RAG chatbots and LLM apps |
| `prompt-engineering` | Better prompts for LLMs |
| `transcription` | Audio/video to text |
| `documents` | Word / PDF / Markdown documents |
| `spreadsheets` | Excel / Sheets, formulas, trackers |
| `presentations` | Slides and decks |
| `resume-cv` | CVs, cover letters, LinkedIn |
| `copywriting` | Words that sell |
| `translation` | Translate between languages |
| `social-media` | Posts, reels, content calendars, growth |
| `seo` | Rank on Google / Bing |
| `email-marketing` | Campaigns, newsletters, cold outreach |
| `ads` | Paid ads: Meta, Google, TikTok |
| `ecommerce` | Online stores and listings |
| `freelancing` | Fiverr / Upwork gigs, proposals, pricing |
| `scheduling` | Meetings and calendars across timezones |
| `email-management` | Inbox triage, drafts, replies |
| `task-management` | To-dos, priorities, projects |
| `travel-planning` | Trips and itineraries |
| `flight-hotel-booking` | Book flights and hotels |
| `shopping` | Buy products, compare prices, gifts |
| `food-ordering` | Order food for delivery / pickup |
| `fitness` | Workouts, fitness, sleep, health |
| `goals` | Goals, habits, progress tracking |
| `meeting-follow-up` | Meeting recaps and action items |
| `web-research` | Research a topic with sources |
| `fact-checking` | Verify a claim against its source |

Full trigger keywords and when/when-not-to-use for each skill live in
[`skills/INDEX.md`](skills/INDEX.md) / [`skills/index.json`](skills/index.json).

## Adding a new skill

1. Create `skills/<skill-name>/SKILL.md` — frontmatter (`name` +
   one-line `description`), then a practical playbook: When to use,
   Workflow, Deliverable, Pitfalls. No stubs: every skill must work standalone.
2. Add the entry to **both** registry files — `skills/INDEX.md` and
   `skills/index.json` — with name, description, trigger keywords,
   when to use, when NOT to use, and the exact path. Keep the entry short:
   the registry is read on every request, so it must stay compact.
3. Add the skill to the routing table in the root `SKILL.md` and the table
   above in this README.
4. If the skill genuinely needs a helper, put it in
   `skills/<skill-name>/scripts/` and document it in its SKILL.md.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full guide.

## License

MIT — see [`LICENSE`](LICENSE). Use it, fork it, add your own skills.
