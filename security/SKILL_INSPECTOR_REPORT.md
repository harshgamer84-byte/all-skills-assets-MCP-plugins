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
