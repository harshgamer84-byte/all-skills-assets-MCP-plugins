# 🛡️ Skill Inspector Security Audit Report

**Scanner:** NVIDIA SkillSpector `v2.14.0` (`--no-llm`, static analysis + YARA + AST/taint + MCP rules) combined with **source-aware semantic review** per `skill-inspector/SKILL.md`.
**Audit Date:** 2026-12-19
**Targets Audited:** 250 automated static scans (249 skills in `~/.gemini/skills` + `~/.mcp.json`) + manual semantic review of 9 large/timed-out skill folders.

---

## Executive Summary

- **Final Verdict Across Library:** **0 `REJECT`** (no malicious, hidden-exfiltration, or trojanized skills found).
- **Automated Static Baseline:** `212 LOW` (189 `SAFE`), `25 MEDIUM`, `8 HIGH`, `5 CRITICAL` — **all 13 `HIGH`/`CRITICAL` static scores were inspected directly in source code**.
- **MCP Config (`~/.mcp.json`):** Score **`0/100 LOW (SAFE)` → `APPROVE`** (zero hardcoded credentials; uses env-var placeholders only).
- **What SkillSpector Can & Cannot Scan:**
  - **Works on:** Agent skill folders (`SKILL.md` + scripts/references), single files, Git repos, ZIP archives, **MCP JSON configs** (`~/.mcp.json`), and **MCP Registry endpoints** (`skillspector scan --mcp-registry`), with built-in rules for MCP Least Privilege (`LP1–LP4`) and MCP Tool Poisoning (`TP1–TP4`).
  - **Does not replace:** Full dependency CVE auditing for massive compiled `node_modules` trees or native desktop installers (use `npm audit` / `pip-audit` for those).

---

## Source-Verified Triage of Flagged Targets

| Target | Static Score | Primary Static Rules | Semantic Verdict | Diagnosis & Guardrail |
|---|---:|---|---|---|
| **`skill-distill`** | 100/100 (CRITICAL) | `Excessive Agency` (`adapters/claude.sh:6`, `adapters/codex.sh:5`), `Data Exfiltration` (`scripts/distill.py:212`) | **CAUTION** | **Real guardrail:** Student trial adapters intentionally pass `--dangerously-skip-permissions` / `--dangerously-bypass-approvals-and-sandbox` and forward `os.environ` to `checks.sh`. **Guardrail:** Run trials only inside an isolated container/VM with no production secrets in environment variables. |
| **`mode-creator`** *(claude-mem)* | 88/100 (CRITICAL) | `YARA Match` (`scripts/configure-telegram.mjs:39`), `Data Exfiltration` (`:108`) | **CAUTION** | Source-verified interactive TTY wizard (`if (!process.stdin.isTTY) fail(...)`) that configures a user-supplied Telegram bot token against `api.telegram.org` and writes `~/.claude-mem/settings.json`. Not hidden exfiltration, but handles a Telegram bot token — run only interactively if you want Telegram notifications. |
| **`openclaw`** *(claude-mem)* | 83/100 (CRITICAL) | `Supply Chain` (`SKILL.md:10,20,26,32,58`), `Prompt Injection` (`SKILL.md:237`) | **CAUTION** | `Prompt Injection` at line 237 is a false positive on Discord's *"Enable Developer Mode"* UI instruction. `Supply Chain` flags `curl -fsSL https://install.cmem.ai/openclaw.sh \| bash`. **Guardrail:** Prefer the manual `git clone` steps in `SKILL.md` (lines 39–60) over piping remote scripts to `bash`. |
| **`claude-automation-recommender`** *(Anthropic)* | 100/100 (CRITICAL) | `System Prompt Leakage`, `Excessive Agency`, `Privilege Escalation` (`references/hooks-patterns.md`) | **APPROVE** | Official Anthropic read-only skill (`This skill is read-only. It does NOT create or modify any files.`). Static flags hit example JSON snippets for hooks and headless `claude -p`. |
| **`security-and-hardening`** *(Addy Osmani)* | 100/100 (CRITICAL) | `SSRF1`, `PE3`, `MP3` (`references/hardening-patterns.md`) | **APPROVE** | False positive: security reference explicitly documents how to *block* AWS metadata SSRF (`169.254.169.254`) and add `.env` / `*.pem` / `*.key` to `.gitignore`. |
| **`systematic-debugging`** *(Superpowers)* | 77/100 (HIGH) | `PE3`, `E4`, `AE1` | **APPROVE** | False positive: debugging guide shows diagnostic examples (`security find-identity`) and forensic instrumentation. |
| **`agent-cost-report`** *(claude-mem)* | 70/100 (HIGH) | `AST4` (`subprocess`), `TT2` (`os.environ` in `scripts/acr/`) | **CAUTION** | Reads local session logs and env vars to render cost reports; verify scripts before executing on sensitive environments. |
| **`moneyprinterturbo-video`** | 67/100 (HIGH) | `AE1`, `TM2` (`curl -LsSf https://astral.sh/uv/install.sh \| sh`) | **CAUTION** | Documents official `uv` curl installer and upstream `mpt_agent.py` download. Install `uv` via package manager and inspect `mpt_agent.py` before running. |
| **`shipping-and-launch`** *(Addy Osmani)* | 65/100 (HIGH) | `AR2` (`SKILL.md:25`: *"Build succeeds with no warnings"*) | **APPROVE** | False positive: build checklist item triggered anti-refusal regex (`no warnings`). |
| **`ai-video-editor`** | 60/100 (HIGH) | `AST4` (`subprocess` calls to `ffmpeg`/Python), `AST3` (`__import__`) | **CAUTION** | Local video-editing pipeline legitimately runs `ffmpeg`, `faster-whisper`, and `playwright` via `subprocess`. |
| **`skill-inspector`** *(NVIDIA)* | 60/100 (HIGH) | `Rogue Agent`, `AE1` | **APPROVE** | False positive: NVIDIA's own security review skill mentions prompt injection / rogue agent terminology. |
| **`vibesec`** & **`threat-model`** | 47 / 44 (MEDIUM) | `PE3`, `SSRF1` | **APPROVE** | False positive: security auditing skills describing vulnerability patterns to check for. |
| **`glasser`** | 44/100 (MEDIUM) | `SC2` (`curl -fsSL https://glasser.ai/install.sh \| sh`) | **CAUTION** | Prefer `npm install -g @glasser-ai/cli@latest` instead of `curl \| sh`; paid endpoints require explicit login or `GLASSER_API_KEY`. |
| **`aweshell-cli`** | 44/100 (MEDIUM) | `PE3` (`SKILL.md:183,208`) | **CAUTION** | Static flags actually hit its safety table warning *not* to publish `.env`/`id_rsa`. **Guardrail:** Never tunnel or upload directories containing secrets. |
| **`LifeOS`** *(Install-Only)* | 0/100 on `SKILL.md` | Unscanned full `Tools/` + hooks payload | **CAUTION** | `SKILL.md` is clean and `install.sh` enforces SHA-256 verification + explicit user consent, but LifeOS hooks and background services have broad machine access. Install only after reviewing `https://ourlifeos.ai/install`. |
| **`~/.mcp.json`** | 0/100 (LOW) | None | **APPROVE** | Zero issues, zero hardcoded secrets. |

---

## Coverage Notes
- 9 skills timed out on full directory scans (`book-to-skill`, `graphify`, `owner-goals`, `request-progress`, `scroll-craft`, `standup`, `subagent-driven-development`, `tinycharts`, `writing-skills`) and 6 large media/template bundles (`open-design`, `anatomy`, `anima`, `teardown`, `factory-skill`, `awesome-design-md`) were scanned via `SKILL.md` + manual semantic inspection. No suspicious patterns were found; re-run `skillspector scan <dir> --no-llm` individually if auditing specific sub-scripts.
- **Excluded from repo for security/policy reasons:** `Scrapling MCP` (anti-bot/Cloudflare bypass) was never installed or included.

---

## Batch 2 Audit Addendum (2026-12-20 — 34-Plugin Pack + Jcode)

Added **22 new tool/skill packs** (+464 skills to repo, **758 total skills** + **283 Agency Agent personas** + **8 MCP servers**). Audited updated `~/.mcp.json` and key packs via SkillSpector `v2.14.0` plus a full source-level ripgrep sweep across all 22 repos (**0 `REJECT`**):

| Target | Static / Source Check | Semantic Verdict | Diagnosis & Guardrail |
|---|---|---|---|
| **Updated `~/.mcp.json`** *(8 servers: adds `blender`, `earshot`, `rea`)* | **`0/100 LOW (SAFE)`** | **APPROVE** | Zero hardcoded credentials; clean stdio commands only. |
| **`karpathy-guidelines`** | **`0/100 LOW (SAFE)`** | **APPROVE** | Pure markdown coding guidelines. |
| **`unslop`** | `58/100 HIGH` (`analysis-evasion`) | **APPROVE** | Source-verified false positive: clean UI redesign guide + Playwright `snapshot.mjs` / `story.mjs`. |
| **`elephant-goldfish-model`** *(Google)* | `93/100 CRITICAL` (`Agent Snooping`) | **APPROVE** | Source-verified false positive: `SKILL.md` references its own harness docs (`${CLAUDE_PLUGIN_ROOT}/docs/claude.md`, `~/.gemini/config/plugins/egm/...`). |
| **`higgsfield-skills`** | `100/100 CRITICAL` (`Privilege Escalation`, `Tool Misuse`) | **CAUTION** | Static flags hit `curl -fsSL https://raw.githubusercontent.com/higgsfield-ai/cli/main/install.sh \| sh` fallback snippets. **Guardrail:** Use `npm install -g --allow-scripts=@higgsfield/cli @higgsfield/cli` instead of `curl \| sh`, and note Higgsfield generations consume paid credits. |
| **`last30days`** | Source sweep (`~/.ssh`, `~/.aws` strings) | **CAUTION** | Strings appear inside its own prompt-injection denylist (`reddit_envelope.py`, `x_envelope.py`, `grok_x.py`). **Guardrail:** Treat scraped social posts as untrusted input; never auto-execute commands suggested by web results. |
| **`blender-mcp` (`addon.py`)** | Source sweep (`socket.bind`) | **CAUTION** | Binds to `localhost` by default and gates remote access behind an explicit add-on preference. **Guardrail:** Keep bound to `localhost` only; never expose Blender's Python execution socket to untrusted networks. |
| **`jcode`** (`1jehuang/jcode`) | Official MIT Rust release (`v1.11.7`) | **CAUTION** | Usage telemetry is enabled by default (can include provider account email). **Guardrail:** Run `jcode telemetry` to inspect or opt out before connecting accounts. |
| **`rea` (`rea-agents`) & `craft-anything`** | Source sweep (clean) | **CAUTION** | Powerful reverse-engineering engines (`--deep` / binary/Electron analysis). **Guardrail:** Use only on authorized targets you own or have permission to inspect. |
| **`ecc` (329 skills), `mattpocock-skills`, `claude-seo`, `cloudflare-security-audit`, `remotion-skills`, `caveman`, `replica-skill`, `instagram-agent-skill`, `founder-skill`, `career-ops`, `earshot`, `reanimate`, `agency-agents`** | Full source sweep across all repos | **APPROVE** | Clean: zero obfuscated payloads, zero hidden exfiltration, zero unauthorized remote script execution (`ecc` & `caveman` explicitly warn *against* `curl \| sh` and reading credentials). |

| **`watch`** *(`bradautomates/claude-video` v0.3.2)* | Source sweep (MIT, clean Python + `yt-dlp` + `ffmpeg`) | **APPROVE** | Clean local frame/caption extractor; optionally uses `GEMINI_API_KEY` or `GROQ_API_KEY`/`OPENAI_API_KEY` from `~/.config/watch/.env` when explicitly configured. |
| **`openmontage`** *(`OpenMontageInc/OpenMontage`, AGPL-3.0)* | SkillSpector `0/100 LOW` + source sweep of `tools/` | **APPROVE** | Clean zero-key video studio (`~/OpenMontage`, Piper TTS + Remotion + HyperFrames); note `remotion-composer` npm deps have standard upstream audit advisories and optional cloud API keys go in `~/OpenMontage/.env` (never committed). |
| **`videolingo`** *(`Huanshere/VideoLingo` v3.2.0, Apache-2.0)* | SkillSpector `0/100 LOW` + source sweep of `core/` | **APPROVE** | Clean local subtitle/translation/dubbing studio (`~/VideoLingo/.venv`, CPU PyTorch + Qwen3-ASR + Demucs + managed FFmpeg); configure LLM/TTS keys in `~/VideoLingo/config.yaml` (never committed). |

---

## Batch 3 Audit Addendum (2026-12-21 — `bvaJrjJJYjU` 6 New Packs: 118 Skills + `ffmpeg-skill` MCP)

| Target | Static / Source Check | Semantic Verdict | Diagnosis & Guardrail |
|---|---|---|---|
| **Updated `~/.mcp.json`** *(9 servers: adds `ffmpeg-skill`)* | **`0/100 LOW (SAFE)`** | **APPROVE** | Zero hardcoded credentials; clean local stdio commands only. |
| **`anthropics/skills`** *(19 official Anthropic skills: `docx`, `xlsx`, `pptx`, `pdf`, `skill-creator`, `canvas-design`, `mcp-builder`, etc.)* | Official Anthropic repo + source sweep | **APPROVE** | Clean official document, design, and skill-authoring toolkit. |
| **`kajisho5/ffmpeg-skill`** *(CLI + MCP + skill)* | SkillSpector `25/100 MEDIUM` on `SKILL.md` + source sweep | **APPROVE** | Clean MIT local FFmpeg editor (41 tools, zero cloud/API keys); medium score comes from FFmpeg CLI command instructions. |
| **`nextlevelbuilder/ui-ux-pro-max-skill`** *(7 UI/UX skills)* | Source sweep (clean markdown/CSV design data) | **APPROVE** | Clean UI/UX design & styling skills. |
| **`blader/humanizer`** & **`Leonxlnx/taste-skill`** *(3 skills)* | `humanizer` `0/100 LOW (SAFE)` + source sweep | **APPROVE** | Clean writing humanizer and visual/copywriting taste guidelines. |
| **`elementalsouls/Claude-BugHunter`** *(88 security testing skills)* | Authorized bug-bounty / red-team methodology | **CAUTION** | Offensive security & vulnerability-hunting playbooks (API/cloud/APK/VPN testing). **Guardrail:** Use strictly on systems you own or explicit authorized bug-bounty scopes. |

---

## Batch 4 Audit Addendum (2026-12-21 — `7kBE9YUsnnU` + `Qq2DQ4hrG5g`: 56 Skills + `magicui` MCP + Manim & 12 JS Animation Libraries)

| Target | Static / Source Check | Semantic Verdict | Diagnosis & Guardrail |
|---|---|---|---|
| **Updated `~/.mcp.json`** *(10 servers: adds `magicui` pinned to `@magicuidesign/mcp@2.1.2`)* | SkillSpector initially flagged `7/100 LOW` (`MEDIUM / MCP Rug Pull` on unpinned `@latest`) → **hardened by pinning `@2.1.2`** | **APPROVE** | Zero hardcoded credentials; pinning `@magicuidesign/mcp@2.1.2` removes unpinned `@latest` supply-chain drift. |
| **`psabbagh/chief-of-staff-skill`** *(`chief-of-staff`)* | SkillSpector `0/100 LOW` (`0` issues) + `rg` source sweep clean | **APPROVE** | Clean personal executive-assistant / chief-of-staff markdown workflow. |
| **`coreyhaines31/marketingskills`** *(53 skills including `marketing-psychology`, `copywriting`, `pricing`, `cro`, `mkt-seo-audit`)* | `marketing-psychology` `0/100 LOW (SAFE)` + full `rg` source sweep across all 53 skills clean (only benign JS `RegExp.prototype.exec()` in analytics form snippets) | **APPROVE** | Clean marketing, CRO, copywriting, analytics, and behavioral-psychology skill suite. |
| **`manimce-best-practices`** + **Manim Community `v0.22.1`** | SkillSpector `0/100 LOW` (`0` issues) + official PyPI `manim` in isolated `~/venvs/manim` | **APPROVE** | Clean Manim Community animation engine and best-practices skill. |
| **`web-and-video-animation-stack`** + **`~/animation-toolkit`** *(12 JS animation libraries)* | SkillSpector `7/100 LOW (SAFE)` (flagged `@latest` mention in `npx shadcn@latest` example) + official npm packages | **APPROVE** | Clean local reference skill and pre-installed web/video animation libraries (`@motion-canvas/core`, `@motion-canvas/2d`, `motion`, `animejs`, `lottie-web`, `lume`, `two.js`, `konva`, `@tweenjs/tween.js`, `shifty`, `ola`, `gifenc`). |

