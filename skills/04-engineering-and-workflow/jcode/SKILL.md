---
name: jcode
description: High-performance MIT-licensed Rust multi-agent coding harness (1jehuang/jcode) with ~19ms startup, ~3MB per extra session, native agent swarms, semantic memory graph, and Claude/OpenAI/Gemini OAuth & API support.
---

# Jcode Multi-Agent Coding Harness

Jcode (`1jehuang/jcode`, v1.11.7) is a lightweight Rust terminal coding agent harness built for running parallel multi-agent swarms on local hardware.

## Quick Commands
- `jcode` — Launch interactive TUI (auto-starts persistent daemon `jcode serve`)
- `jcode run "<prompt>"` — Run a single headless task
- `jcode serve` — Start or manage the persistent multi-session server
- `jcode --help` — View all CLI flags, providers, and swarm controls

## Authentication & Privacy Notes
- Connect your existing Claude, OpenAI/Codex, or Gemini OAuth/API credentials inside `jcode`.
- **Telemetry guardrail:** Jcode collects anonymous usage telemetry by default (which can include provider account email). Disable telemetry before first use if desired (see `jcode --help` / `1jehuang/jcode` telemetry settings).
