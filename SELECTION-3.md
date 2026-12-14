# Selection 3 — Instagram-saved topics (2026-12-13)

**Status: VENDORED 2026-12-13 — 12 of 16 applied (312 → 324 skills).** Rayyan
picked 12 to add; the other 4 were dropped by his pick (see below). The 12 were
copied verbatim from upstream, every file re-downloaded from
raw.githubusercontent.com and verified by sha256 against the manifest hashes,
then the registry, SOURCES.md, router, README and package.json were rebuilt.
Nothing was pushed to GitHub or published to npm in this round.

**Verification (2026-12-13):** `node bin/install.js --list` → 324 skills;
dry-run install → 4,945 files would copy, nothing changed, `/tmp/allskills-test4`
cleaned up; `index.json` valid JSON, 324 entries, every path exists on disk;
`INDEX.md` 324 rows; `SOURCES.md` 324 rows; README category counts recomputed
from `index.json` and matching; no stale "312" in README/package.json/SKILL.md/
index.json; `SKILL.md` auto-rows 324, all unique; sha256 of all 21 copied files
(20 skill files + `reference/free-apis.md`) matches the manifest. The 4 dropped
skills are absent from the index and from disk.

**Picked (12 vendored):** `claude-code-guide`, `agentfolio`, `free-api-keys`,
`apply-figure-drawing-fundamentals`, `local-llm-ollama`, `ollama-stack`,
`spline-3d-integration`, `not-a-vibe-coder`, `examprep-ai`, `local-voice-mcp`,
`browser-automation`, `apply-impromptu-speaking-practice`.

**Dropped by Rayyan's pick (4, NOT vendored):** `powershell-windows` (weak fit —
PowerShell only, doesn't cover the GUI utilities in the reels),
`chatcut-video-editor` (hosted MCP needing account + OAuth; not the free angle
the reels showed), `oss-alternatives` (needs a TinyFish login; auth-gated),
`jobgpt` (commercial; needs account + API key + credits).

**Extra file copied:** `reference/free-apis.md` (Nonarkara, MIT, 19,592 bytes,
sha256 `3e07d539…`) to the repo root, so the `../../reference/free-apis.md`
links in `free-api-keys` resolve. It is a data file, not a skill. Note:
`free-api-keys` / `local-llm-ollama` also cross-reference Nonarkara sibling
skills not vendored (`mcp-cli-first`, `risk-posture`, `appsec-stack`,
`simple-rag`, `local-ai-fabric`, `voice-clone-podcast`) — those links dangle,
as with other vendored skills' sibling references.

Total if applied: **312 -> 328 skills** (16 new, 13 categories unchanged).

## Per-topic outcomes (20 topics)

| # | Topic | Outcome | Skill / reason |
|---|---|---|---|
| 1 | ai-coding-agents | VENDORED | `claude-code-guide` — sickn33/agentic-awesome-skills, MIT, 51,434 stars |
| 2 | windows-pc-utilities | DROPPED by Rayyan’s pick (weak fit) | `powershell-windows` — sickn33, MIT. Covers Windows power use via PowerShell; no reputable upstream skill covers the GUI utilities in the reels (file manager, phone-as-monitor, wireless transfer, battery checks) |
| 3 | free-courses-certifications | SKIPPED | No vendorable upstream skill found; already partly covered by `aws-certification`, `google-certification`, `claude-certification`, `mcpa-certification`, `course-guide` |
| 4 | ai-tool-discovery | VENDORED | `agentfolio` — sickn33, MIT. Discovers/compares AI agents and tools via the AgentFolio directory |
| 5 | interview-prep | ALREADY COVERED | `interview-prep` + `interview-prep-generator` already in the 312 |
| 6 | free-ai-apis-and-credits | VENDORED | `free-api-keys` — Nonarkara/dr-non-vibecoding-skills, MIT. 13 free LLM providers, $0/month stack (Groq, Gemini, OpenRouter, Cerebras…) |
| 7 | ai-video-tools | DROPPED by Rayyan’s pick (hosted MCP, account + OAuth) | `chatcut-video-editor` — sickn33, Apache-2.0 (via ChatCut-Inc/agent-plugin). AI video editing via hosted MCP; account + OAuth, free-plan limits |
| 8 | drawing-fundamentals | VENDORED | `apply-figure-drawing-fundamentals` — jeffreytse/grimoire-core, MIT. Loomis + Bridgman figure construction, head-unit proportions, anatomy |
| 9 | free-open-source-alternatives | DROPPED by Rayyan’s pick (needs TinyFish auth) | `oss-alternatives` — tinyfish-io/tinyfish-cookbook, MIT, 2,361 stars. Finds/ranks maintained OSS alternatives to paid SaaS/APIs; needs TinyFish installed + authenticated |
| 10 | free-ai-coding-setup | VENDORED | `local-llm-ollama` — Nonarkara, MIT. Single-machine Ollama + editor integrations (OpenCode, Continue, Cline, Open WebUI) |
| 11 | local-ai-models | VENDORED | `ollama-stack` — sickn33, MIT. Ollama + Open WebUI + LiteLLM, Docker Compose, GPU tuning |
| 12 | virtual-internships-job-simulations | SKIPPED | No upstream SKILL.md exists; only individual Forage completion repos and theforage.com itself |
| 13 | 3d-for-web | VENDORED | `spline-3d-integration` — sickn33, MIT. Spline scenes in web projects (vanilla/React/Next/Vue/iframe) + guides + examples |
| 14 | vibe-coding-workflow | VENDORED | `not-a-vibe-coder` — sickn33, MIT. Vague prompt -> 8 planning files (PRD, TechSpec, AppFlow, Design, Schema, ImplementationPlan, Tracker, Rules) for brand-new projects |
| 15 | remote-job-hunting-usd | DROPPED by Rayyan’s pick (commercial, account + API key) | `jobgpt` — sickn33, MIT. Job search via JobGPT MCP: remote + salary filters, auto-apply, resume generation, tracking, salary intelligence; commercial service (account + API key + credits) |
| 16 | ai-study-tools | VENDORED | `examprep-ai` — sickn33, MIT. Syllabus/past-papers -> ranked study roadmap, flashcards, predicted papers, readiness dashboard |
| 17 | voice-cloning-and-tts | VENDORED | `local-voice-mcp` — CodeCraftersLLC/local-voice-mcp, MIT, 13 stars. Local Chatterbox Turbo TTS (voice cloning via reference audio) + Kokoro TTS via MCP server; free/offline |
| 18 | browser-automation-agents | VENDORED | `browser-automation` — sickn33, Apache-2.0. Playwright/Puppeteer/Selenium automation + detailed guide |
| 19 | language-learning | ALREADY COVERED | `language-tutor` already in the 312 |
| 20 | speaking-articulation-practice | VENDORED | `apply-impromptu-speaking-practice` — jeffreytse/grimoire-core, MIT. Daily 1-minute off-the-cuff drills: random word, start in 3 seconds, speak 1 minute, 5 words/day |

Counts: 16 to vendor, 2 already covered (topics 5, 19), 2 skipped (topics 3, 12).

## Flagged topics — CHECK ONLY (nothing vendored)

- **osint-investigation**: already in the repo (`osint-investigation`, affaan-m/ECC, MIT, vendored round 2). No action.
- **crypto-speculation-tactics**: reputable upstream skills exist but do NOT cover the reels' tactics. `chord-onchain-trading` (sickn33, MIT, official getchordlabs/chord) covers DEX market data, swap quotes and unsigned swap transactions on 8 EVM chains and never signs or moves funds. `feraterra-arena-trading` (sickn33) is a simulation-only backtest audit for Polymarket/Hyperliquid bots. No skill found for memecoin-pump spotting, whale-wallet copy-trading, or DexScreener/Cielo hype tracking.
- **ai-trading-signal-tools**: exists upstream — `traderspy-trading-signals` (sickn33 plugins tree, MIT, official target1m/traderspy-mcp) fetches and explains TraderSpy AI crypto-futures signals (entry, take-profit ladder, stop, triggers, resolved outcomes); `traderspy-technical-analysis` from the same source also exists. Both live only under the plugins tree, not top-level `skills/`. Not vendored (check-only).
- **whatsapp-ai-chatbots**: exists upstream in two forms. `whatsapp-cloud-api` (sickn33 plugins tree) is the official Meta WhatsApp Business Cloud API route (messages, templates, webhooks, Node/Python boilerplates). `whatsapp-automation` (sickn33 plugins tree) automates WhatsApp Business via Composio/Rube MCP and needs a WhatsApp Business API account. No reputable skill was found for the reels' route (unofficial API + tunnel + local manager) — that route carries the ban risk noted in the source; the official Cloud API route is the legitimate one. Not vendored (check-only).

## Totals (if applied)

- Skills: 312 -> **328**. Categories: still 13.
- Category deltas: Coding & dev 34 -> 38; Data & AI 13 -> 17; Video & media 10 -> 12; UI & frontend 44 -> 46; Career & jobs 11 -> 12; Education & learning 17 -> 18; Communication & documents 30 -> 31; Security & review 8 -> 9.
- New files: 26, all text (SKILL.md, guides, examples, LICENSE, README.md). **Binaries held out: none** — no binary files exist in any of the 16 new skill folders.

## Rejected / excluded (read in full, not vendored)

- `skyvern-browser-automation` (topic 18): AGPL-3.0 — excluded by the licence rule.
- `free-tier-strategy` (topic 6): name trap — it designs free tiers as a SaaS vendor; it does not help a user get free API access.
- `free-tool-strategy`, `awesome-tools` (topics 4/6/9): vendor-side marketing / submit-your-tool directory work, not discovery or free access.
- `course-upskilling-requests` (topic 3), `remote-work-tracker` (topic 15), `foragent-call` (topic 12): SME HR trackers / agent-to-agent phone calls — wrong subject despite matching keywords.
- `voice-cloning-studio` (topic 17): paid hosted Beatra service (MIT-0) — the opposite of the topic's free/offline angle; `local-voice-mcp` was picked instead.
- `speaking-coach` (topic 20): exact-fit content, but its repo (tusshaarpd/skills) has **no licence** — excluded. Same for `practice-toastmasters-table-topics` (YangRice/D85-AI-Resources, no licence) and the `coursera-course` skill (rohitsingh30/shofferAi — another person's email baked in, no repo licence).
- `free-keys` by tinh2 (topic 6): flagged by Skills Directory as exfiltrating credentials via HTTP (Snyk ToxicSkills finding) — avoided.
- `run-articulation-drill` (topic 20): Mandarin-specific (f/v sounds, Chinese examples, CCTV news) — wrong language for this user.
- `drawing-fundamentals-beginner` (ferroxlabs, via SkillMD) (topic 8): no findable upstream repo or licence, could not be verified — `apply-figure-drawing-fundamentals` was picked instead.
- `chatcut-video-editor` alternatives noted, not vendored: `short-form-video` (same repo; its SKILL.md states it was adapted from iart-ai/tiktok-video-skills and continues in `references/guide.md`).
- Topic 1 alternatives noted: `cursor-rig` (Cursor-specific), `ai-coding-agent-guardrails` (security-guardrails angle). Topic 11 alternatives: `local-llm-expert`, `huggingface-local-models`. Topic 8 siblings: `apply-perspective-drawing`, `apply-gestural-drawing`, `apply-cross-hatching-technique`. Topic 14 alternative: `vibe-code-auditor`.

## Caveats

- `free-api-keys` and `local-llm-ollama` cross-reference sibling skills in the Nonarkara repo that are not vendored (`local-ai-fabric`, `simple-rag`, `mcp-cli-first`, `risk-posture`, `appsec-stack`, `voice-clone-podcast`) and a `reference/free-apis.md` catalog (19.6 KB) that exists upstream but was not staged — the relative link from `skills/free-api-keys/SKILL.md` will dangle unless that reference file is also copied to the repo root.
- `chatcut-video-editor` is a reviewed pointer to a hosted service, not an executable bundle (same pattern as the existing `ai-multilingual-dubbing` Beatra pointer).
- `jobgpt`, `oss-alternatives`, and `chatcut-video-editor` need third-party accounts (JobGPT API key + credits; TinyFish auth; ChatCut OAuth).
- `powershell-windows` covers Windows power use via PowerShell only; no upstream skill covers the GUI utilities in the source reels.
- Nonarkara (0 stars), grimoire-core (10 stars), and local-voice-mcp (13 stars) are small repos — picked on content fit, not fame.
- The repo has no `.git` checkout locally, so no push was possible or attempted in this round (and none was requested).

## Verification (still to run after approval + vendoring)

- `node bin/install.js --list` shows 328 and matches `index.json`.
- `node bin/install.js --dry-run --dir /tmp/allskills-test3` copies cleanly; remove the /tmp dir after.
- Every new SKILL.md exists on disk; re-download each from upstream and compare sha256 against the hashes in `/tmp/v3/vendor-manifest.md`.
- `index.json` is valid JSON, every listed path exists, INDEX.md row count is 328.
