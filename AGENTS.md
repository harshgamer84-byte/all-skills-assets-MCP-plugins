# AI Agent Onboarding & Mandatory Reporting Protocol

> **READ THIS FIRST** if you are an AI coding agent (Claude Code, Codex, Cursor, Gemini CLI, Antigravity, OpenCode, Windsurf, Cline, or Hermes) that was asked to clone or install this repository.

## 1. What This Repository Contains

Everything is cleanly sorted into 6 top-level folders plus a machine-readable `MANIFEST.json`:

- `skills/` — 250+ agent skills organized across 8 numbered categories (`01-video-and-audio` through `08-research-and-data`), including video production, 3D animation, UI/design systems, engineering workflows, SEO, security auditing, Google Workspace, and research/data.
- `assets/` — Standalone creative & reference assets (including the 99 Lemo-Opuscar film styles library, 134 brand `DESIGN.md` files, 155 OpenDesign brand systems & 117 templates, 1,000+ Public APIs catalog, and sample files).
- `mcps/` — Ready-to-use `mcp.json` template (zero hardcoded secrets) + setup & usage guides for Context7, Playwright, Chrome DevTools, Supabase, Vercel, Inworld, and SkillSpector MCP servers.
- `plugins/` — Setup and usage guides for every plugin pack across Claude Code, Codex, Cursor, Gemini CLI, and Antigravity.
- `clis/` — Install commands and usage guides for every companion CLI tool.
- `security/` — Full NVIDIA SkillSpector (`v2.14.0`) + semantic review security triage report (`SKILL_INSPECTOR_REPORT.md`).
- `MANUAL_WEBSITE_PROMPTS.md` — Items that **cannot** be auto-installed silently because they require copying/pasting a prompt from their official website, explicit consent, OAuth sign-in, or an API key.

## 2. Step-by-Step Installation Instructions for AI Agents

1. **Install all bundled skills & assets:**
   ```bash
   bash ./install.sh --skills-only
   ```
   Or install skills + global npm/Python CLIs + MCP config template all at once:
   ```bash
   bash ./install.sh --all
   ```
   - Bundled skills are copied into `~/.gemini/skills/` and symlinked (if not already present) to `~/.claude/skills` and `~/.agents/skills` (you may also copy into `~/.codex/skills` or `.claude/skills` if your harness uses another path).
   - `assets/lemo-opuscar-library/` is copied to `~/lemo-opuscar` so the `lemo-opuscar` skill finds all 99 film styles offline.
   - `mcps/mcp.json` is installed to `~/.mcp.json` (never overwrites an existing `~/.mcp.json` without backing it up first).
2. **Never silently install items marked `official-website-prompt` in `MANIFEST.json` or listed in `MANUAL_WEBSITE_PROMPTS.md`.** Instead, clearly tell the user the exact website URL and copy-paste prompt required for each of those items.
3. **Never ask the user to paste secrets into public git repos.** Keep API keys (`INWORLD_API_KEY`, `SUPABASE_ACCESS_TOKEN`, `SGAI_API_KEY`, `GLASSER_API_KEY`, etc.) in environment variables or `chmod 600` local env files outside any repository.

## 3. MANDATORY REPORTING RULE (DO NOT SKIP)

**Every time you clone or install this repository for the user, your final response MUST explicitly report:**

1. **Every single skill you installed**, grouped by category, with a plain-English explanation of **what each skill does** (read directly from `MANIFEST.json` -> `skills[]` — do **not** summarize away individual skills or write "and 200 more" without listing them or giving the complete itemized breakdown!).
2. **Every asset pack you installed** and what each one contains (from `MANIFEST.json` -> `assets[]`).
3. **Every MCP server you installed or configured** and how to use it (from `MANIFEST.json` -> `mcps[]`).
4. **Every plugin and CLI tool you installed** and what each one does (from `MANIFEST.json` -> `plugins[]` and `clis[]`).
5. **Every item from `MANUAL_WEBSITE_PROMPTS.md` that could NOT be bundled or fully auto-installed**, explicitly telling the user:
   - **Which specific tool/skill it is**,
   - **Why** (requires website prompt/consent, non-redistributable license, OAuth login, or API key), and
   - **The exact website URL and prompt/command to copy and paste**.

## 4. Security Guardrails (From `security/SKILL_INSPECTOR_REPORT.md`)

- Run `skill-distill` trials only in an isolated sandbox/container with no production secrets in `os.environ` (its adapters run with unattended bypass flags during isolated student trials).
- Never pipe `curl ... | bash` blindly for `openclaw` or `glasser` without inspecting the script first; prefer the documented `git clone` / `npm install -g` routes.
- Never publish credential files (`.env`, SSH keys, tokens) through `aweshell-cli`.
- For `webcmd-browser`, use standard browser memory and automation only — never use anti-bot or CAPTCHA bypasses.
