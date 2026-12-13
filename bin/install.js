#!/usr/bin/env node
// all-skills installer — no dependencies, Node >= 18.
// Installs the @all-skills router + every skill into one or more agent
// skills directories, so any of those agents can route with @all-skills.
// Usage: npx @rayyanstein/all-skills [--target claude|codex|muse|antigravity|all|custom]
//        [--dir <path>] [--dry-run] [--force] [--list] [--help]

const fs = require("fs");
const path = require("path");
const os = require("os");

const PKG_ROOT = path.resolve(__dirname, "..");
const SKILLS_DIR = path.join(PKG_ROOT, "skills");
const ROUTER_FILE = path.join(PKG_ROOT, "SKILL.md");
const REGISTRY_MD = path.join(SKILLS_DIR, "INDEX.md");
const REGISTRY_JSON = path.join(SKILLS_DIR, "index.json");

const TARGETS = {
  claude: { dir: path.join(os.homedir(), ".claude", "skills"), label: "Claude Code" },
  codex: { dir: path.join(os.homedir(), ".codex", "skills"), label: "Codex" },
  muse: { dir: path.join(os.homedir(), ".muse", "skills"), label: "Muse / generic agent" },
  // Antigravity (Google): the global skills path shared by the Antigravity
  // App, CLI and IDE is ~/.gemini/config/skills/ — that is the path Google's
  // own codelab leads with. NOTE: this is the best-supported location, not a
  // path verified against Antigravity's live official docs: Google's docs
  // disagree on surface-specific paths (the IDE also still reads the legacy
  // ~/.gemini/antigravity/skills/, the CLI also reads
  // ~/.gemini/antigravity-cli/skills/ and ~/.gemini/skills/), and
  // ~/.antigravity/skills is NOT a documented Antigravity path — do not use
  // it. Per-project install: --dir <project>/.agents/skills (the workspace
  // path every Antigravity surface reads; .agent/skills is the legacy form).
  antigravity: { dir: path.join(os.homedir(), ".gemini", "config", "skills"), label: "Google Antigravity" },
};

const TEST_PROMPT = "@all-skills write a CV for a Python internship";

function fail(message) {
  console.error(`\nall-skills: error: ${message}\n`);
  process.exit(1);
}

function printHelp() {
  console.log(`
all-skills installer — one repo, one mention, the right skill picked automatically.

Usage:
  npx @rayyanstein/all-skills [options]

Options:
  --target <name>   claude | codex | muse | antigravity | all | custom
                    (comma-separated allowed, e.g. --target claude,codex)
                    Default: every target directory that already exists on
                    this machine. If none exist, installs to Claude Code
                    (~/.claude/skills) and says so.
                    Antigravity installs to ~/.gemini/config/skills/ — the
                    global path shared by the Antigravity App, CLI and IDE.
                    For one project only, use:
                      --dir <project>/.agents/skills
  --dir <path>      Custom install directory (implies --target custom).
                    Skills go directly under this path.
  --dry-run         Print what would be copied, change nothing.
  --force           Re-copy files even when the installed copy is identical.
  --list            List the skills this package would install, then exit.
  --help, -h        Show this help.

What gets installed, per target directory:
  <dir>/all-skills/SKILL.md                 the @all-skills router
  <dir>/all-skills/skills/INDEX.md         the registry (human-readable)
  <dir>/all-skills/skills/index.json       the registry (machine-readable)
  <dir>/all-skills/skills/<name>/SKILL.md  all skills, inside the router
  <dir>/<name>/SKILL.md                    each skill on its own, so it can
                                           also be used directly by name

The installer only writes inside the target skill folders. It never deletes
anything, and without --force it skips files that are already identical.

After installing, test it in your agent with:
  ${TEST_PROMPT}
  (it should route to tech-resume and say so)
`);
}

// --- argument parsing -------------------------------------------------------

function parseArgs(argv) {
  const opts = { target: null, dir: null, dryRun: false, force: false, list: false, help: false };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    const [flag, inline] = arg.split("=", 2);
    const value = inline !== undefined ? inline : argv[i + 1];
    const takesValue = ["--target", "--dir"].includes(flag);
    if (takesValue && inline === undefined) i++;
    switch (flag) {
      case "--target": opts.target = value; break;
      case "--dir": opts.dir = value; break;
      case "--dry-run": opts.dryRun = true; break;
      case "--force": opts.force = true; break;
      case "--list": opts.list = true; break;
      case "--help": case "-h": opts.help = true; break;
      default: fail(`unknown option: ${arg} (see --help)`);
    }
    if (takesValue && (value === undefined || value.startsWith("--"))) {
      fail(`${flag} needs a value`);
    }
  }
  return opts;
}

// --- skill discovery ---------------------------------------------------------

function loadSkillNames() {
  if (fs.existsSync(REGISTRY_JSON)) {
    try {
      const registry = JSON.parse(fs.readFileSync(REGISTRY_JSON, "utf8"));
      const names = (registry.skills || []).map((s) => s.name).filter(Boolean);
      if (names.length > 0) return names;
    } catch (e) {
      console.error(`all-skills: warning: could not read ${REGISTRY_JSON}: ${e.message}; falling back to scanning skills/`);
    }
  }
  if (!fs.existsSync(SKILLS_DIR)) fail(`skills directory not found: ${SKILLS_DIR}`);
  return fs.readdirSync(SKILLS_DIR, { withFileTypes: true })
    .filter((e) => e.isDirectory())
    .map((e) => e.name)
    .sort();
}

function checkSources(skillNames) {
  const missing = [];
  if (!fs.existsSync(ROUTER_FILE)) missing.push(ROUTER_FILE);
  if (!fs.existsSync(REGISTRY_MD)) missing.push(REGISTRY_MD);
  if (!fs.existsSync(REGISTRY_JSON)) missing.push(REGISTRY_JSON);
  for (const name of skillNames) {
    const file = path.join(SKILLS_DIR, name, "SKILL.md");
    if (!fs.existsSync(file)) missing.push(file);
  }
  if (missing.length > 0) {
    fail(`missing source files in this package:\n${missing.map((m) => `  - ${m}`).join("\n")}`);
  }
}

// --- copying -----------------------------------------------------------------

function copyFile(src, dest, opts, stats) {
  const destDir = path.dirname(dest);
  if (!opts.dryRun) fs.mkdirSync(destDir, { recursive: true });
  if (fs.existsSync(dest) && !opts.force) {
    const same = fs.readFileSync(src).equals(fs.readFileSync(dest));
    if (same) { stats.skipped++; return; }
  }
  if (opts.dryRun) { stats.wouldCopy++; console.log(`  would copy ${path.relative(PKG_ROOT, src)} -> ${dest}`); return; }
  fs.copyFileSync(src, dest);
  stats.copied++;
}

function copyTree(srcDir, destDir, opts, stats) {
  if (!fs.existsSync(srcDir)) return;
  for (const entry of fs.readdirSync(srcDir, { withFileTypes: true })) {
    const src = path.join(srcDir, entry.name);
    const dest = path.join(destDir, entry.name);
    if (entry.isDirectory()) copyTree(src, dest, opts, stats);
    else if (entry.isFile()) copyFile(src, dest, opts, stats);
    // symlinks and other types are skipped on purpose: the package is plain files.
  }
}

function installTo(targetDir, skillNames, opts) {
  const stats = { copied: 0, wouldCopy: 0, skipped: 0 };
  const routerDir = path.join(targetDir, "all-skills");
  copyFile(ROUTER_FILE, path.join(routerDir, "SKILL.md"), opts, stats);
  copyFile(REGISTRY_MD, path.join(routerDir, "skills", "INDEX.md"), opts, stats);
  copyFile(REGISTRY_JSON, path.join(routerDir, "skills", "index.json"), opts, stats);
  for (const name of skillNames) {
    copyTree(path.join(SKILLS_DIR, name), path.join(routerDir, "skills", name), opts, stats);
    copyTree(path.join(SKILLS_DIR, name), path.join(targetDir, name), opts, stats);
  }
  return stats;
}

// --- target selection ---------------------------------------------------------

function resolveTargets(opts) {
  if (opts.dir) {
    return [{ dir: path.resolve(opts.dir), label: "custom directory" }];
  }
  if (!opts.target) {
    const existing = Object.entries(TARGETS)
      .filter(([, t]) => fs.existsSync(t.dir))
      .map(([key, t]) => ({ key, ...t }));
    if (existing.length > 0) return existing;
    console.log("all-skills: no agent skills directory found on this machine.");
    console.log("Installing to the Claude Code location (~/.claude/skills).");
    console.log("Re-run with --target codex, --target muse, --target antigravity, or --dir <path> for another agent.\n");
    return [{ key: "claude", ...TARGETS.claude }];
  }
  const wanted = opts.target.split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  const resolved = [];
  for (const name of wanted) {
    if (name === "all") {
      for (const [key, t] of Object.entries(TARGETS)) resolved.push({ key, ...t });
    } else if (name === "custom") {
      fail("--target custom needs --dir <path>");
    } else if (TARGETS[name]) {
      resolved.push({ key: name, ...TARGETS[name] });
    } else {
      fail(`unknown target: ${name} (use claude, codex, muse, antigravity, all, or custom with --dir)`);
    }
  }
  const seen = new Set();
  return resolved.filter((t) => (seen.has(t.dir) ? false : (seen.add(t.dir), true)));
}

// --- main ---------------------------------------------------------------------

function main() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) { printHelp(); return; }

  const skillNames = loadSkillNames();
  checkSources(skillNames);

  if (opts.list) {
    console.log(`all-skills ${skillNames.length} skills:\n`);
    let registry = null;
    try { registry = JSON.parse(fs.readFileSync(REGISTRY_JSON, "utf8")); } catch { /* descriptions optional */ }
    const byName = new Map((registry?.skills || []).map((s) => [s.name, s.description]));
    for (const name of skillNames) {
      console.log(`  ${name}${byName.get(name) ? ` — ${byName.get(name)}` : ""}`);
    }
    console.log(`\nRouter: all-skills (reads skills/INDEX.md, picks the best 1-3 skills)`);
    return;
  }

  const targets = resolveTargets(opts);
  console.log(`all-skills installer — ${skillNames.length} skills + the @all-skills router`);
  console.log(`Source: ${PKG_ROOT}`);
  if (opts.dryRun) console.log("(dry run — nothing will be changed)");

  let totalCopied = 0, totalWould = 0, totalSkipped = 0;
  for (const target of targets) {
    console.log(`\n-> ${target.label}: ${target.dir}`);
    const stats = installTo(target.dir, skillNames, opts);
    totalCopied += stats.copied; totalWould += stats.wouldCopy; totalSkipped += stats.skipped;
    if (opts.dryRun) {
      console.log(`   ${stats.wouldCopy} file(s) would be copied`);
    } else {
      console.log(`   ${stats.copied} file(s) copied, ${stats.skipped} already up to date`);
    }
  }

  console.log(`\nDone. ${skillNames.length} skills installed to ${targets.length} location(s):`);
  for (const target of targets) console.log(`  - ${target.dir}`);
  console.log(`\nThe skills are also available straight from this package at:\n  ${PKG_ROOT}`);
  console.log(`\nTest it in your agent with:\n  ${TEST_PROMPT}`);
  console.log(`It should route to tech-resume and say so — without you naming the skill.`);
  if (opts.dryRun) console.log(`\n(dry run: ${totalWould} file(s) would have been copied, nothing changed)`);
}

main();
