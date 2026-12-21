---
name: openmontage
description: Open-source agentic video production system (OpenMontageInc/OpenMontage) with 12 production pipelines, 100+ tools, 141 built-in skills, Piper offline TTS, Remotion composer, and HyperFrames rendering — turns your AI coding agent into a full end-to-end video studio.
---

# OpenMontage — Agentic Video Production Studio

Installed workspace: `~/OpenMontage` (upstream: `https://github.com/OpenMontageInc/OpenMontage`, AGPL-3.0).

## How to Use
1. Change working directory into `~/OpenMontage` and activate its virtual environment (`source ~/OpenMontage/.venv/bin/activate`).
2. Read `~/OpenMontage/AGENT_GUIDE.md` and `~/OpenMontage/CLAUDE.md` before building a video — never improvise the pipeline; discover tools via the registry (`make preflight`).
3. Browse the 141 bundled production skills inside `~/OpenMontage/.claude/skills/` (Manim, Remotion, Three.js, speech-to-text, color, compositing, editing, etc.).
4. Zero-key path works out of the box with offline **Piper TTS**, free stock archives, and **Remotion / HyperFrames**. Optionally add cloud provider API keys (or Inworld AI / ElevenLabs / Flux keys) to `~/OpenMontage/.env` (never commit `.env`).

## Useful Commands
- `make preflight` — List available tools & configured providers
- `make demo-list` / `make demo` — Render zero-key Remotion demos
- `make hyperframes-doctor` — Validate HyperFrames runtime
