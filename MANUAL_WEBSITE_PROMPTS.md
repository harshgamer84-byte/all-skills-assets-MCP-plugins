# Items Requiring Website Prompts, Consent Gates, OAuth Login, or API Keys

> **For AI Agents:** Whenever you clone or install this repo for the user, **explicitly list every applicable item below** and tell the user which ones require copying/pasting a prompt from their official website, approving consent, signing in via OAuth, or setting an API key.

---

## 1. Items Requiring You to Copy & Paste a Prompt from Their Official Website

### 1.1 LifeOS (AI-Powered Life Operating System)
- **Website:** https://ourlifeos.ai/install
- **GitHub:** https://github.com/danielmiessler/LifeOS
- **Why not bundled:** LifeOS requires an explicit security responsibility confirmation from the user ("Do you understand that LifeOS comes with no warranty and that securing your system is your responsibility?") and verifies its release tarball SHA-256 digest directly against `ourlifeos.ai/releases/<tag>.sha256`.
- **Prompt to paste into your AI agent:**
  > `Read https://ourlifeos.ai/install and install LifeOS for me.`
- **Prerequisites:** `bun >= 1.4` (`curl -fsSL https://bun.sh/install | bash`), `git`, `curl`, `tar`.

### 1.2 CapCut × Codex (AI Influencer & Automated CapCut Video Plugin)
- **Website:** https://www.capcut.com/tools/capcut-x-codex
- **Why not bundled:** Requires the **ChatGPT Desktop App in Codex mode** on **macOS or Windows** plus interactive CapCut OAuth authorization (no headless Linux version).
- **Prompt to paste into ChatGPT Desktop (Codex mode):**
  > `Download and read https://sf16-sg.tiktokcdn.com/obj/eden-sg/962370eh7nupenuhbo/capcut_codex_plugin/SKILL.md, then follow it exactly to install and authorize the CapCut plugin. If needed, fork this chat, send my request and progress to the fork, and open it.`
- **Linux / Headless Alternative Already Included in This Repo:** Pair **HyperFrames** (`skills/01-video-and-audio/hyperframes`) or **Lemo-Opuscar** (`skills/01-video-and-audio/lemo-opuscar`) + **Inworld AI Voices** (`inworld-video-voices`) + **Pixabay SFX** (`pixabay-sfx`).

---

## 2. Items Downloaded Directly from Official Website (Non-Redistributable License)

### 2.1 Tinycharts (Free Edition — 9 Hand-Drawn Interactive Statechart Types)
- **Website:** https://april-zhu.com/tinycharts
- **Why not bundled:** April Zhu's personal-use license explicitly prohibits redistributing the skill archive in third-party repositories.
- **Official install command (run directly from the author's site):**
  ```bash
  mkdir -p ~/.claude/skills && curl -fsSL https://april-zhu.com/tinycharts/tinycharts.tar.gz | tar -xz -C ~/.claude/skills
  ```
  *(For commercial use or all 28 chart types, purchase Tinycharts Pro at https://april-zhu.com/tinycharts.)*

---

## 3. Items Requiring Interactive Login / OAuth or API Keys (Never Committed Here)

| Tool / Skill | Website / Portal | Setup Step Required by User |
|---|---|---|
| **Inworld AI (Video Production Voices)** | https://platform.inworld.ai | Copy your Base64 API key from Portal and set `export INWORLD_API_KEY="..."` (stored in `~/.config/inworld/env`, `chmod 600`), or run `inworld login`. |
| **Glasser** | https://glasser.ai/SKILL.md?lp=/ | Run `GLASSER_LANDING_PATH=/ glasser login` to approve in your browser, or set `export GLASSER_API_KEY="..."`. |
| **AweShell** | https://aweshell.ai/doc/cli-setup.md | Run `aweshell-cli context wizard --format json` first; anonymous tunnels/uploads output a verification URL (`aweshell-console.aweray.com/device/verify`) to claim in your browser. |
| **Supabase MCP** | https://supabase.com/dashboard/account/tokens | Create a Personal Access Token and set `export SUPABASE_ACCESS_TOKEN="..."` before starting `mcp-server-supabase`. |
| **Vercel MCP & CLI** | https://vercel.com / https://mcp.vercel.com | Connect the hosted HTTP MCP (`https://mcp.vercel.com`) via OAuth in your AI client, or run `vercel login` for the CLI. |
| **ScrapeGraph AI (`just-scrape`)** | https://dashboard.scrapegraphai.com | Create an API key and set `export SGAI_API_KEY="..."`, then verify with `just-scrape validate`. |
| **OpenSEO** | https://openseo.so | Connect a DataForSEO API key (pay-as-you-go) or use hosted `openseo.so` for live keyword/backlink/rank data. |
| **Google Workspace CLI (`gws`)** | https://github.com/googleworkspace/cli | Run `gws auth login` (or use your AI harness's built-in Google Drive / Gmail plugins if already connected). |
| **Stock Footage (`stock-footage`)** | Pexels / Pixabay (optional) | 12+ public sources (NASA, Wikimedia, Archive.org, LOC, Mixkit) work with zero keys; optionally set `PEXELS_API_KEY` / `PIXABAY_API_KEY` for extra results. |
| **Higgsfield MCP / CLI** | https://higgsfield.ai/mcp | Hosted remote MCP URL is `https://mcp.higgsfield.ai/mcp` (connect in Claude Desktop/Web via Connectors & sign in with OAuth — requires a Higgsfield plan/credits). For Claude Code/terminal, run `higgsfield auth login` after installing `@higgsfield/cli`. |
| **Jcode (`1jehuang/jcode`)** | https://github.com/1jehuang/jcode | Run `jcode login` to connect your Claude Max, OpenAI/Codex, or Gemini account/API key. Note: telemetry is on by default (`jcode telemetry` to inspect or disable). |
| **Blender MCP (`mcp-for-blender`)** | https://github.com/ahujasid/mcp-for-blender | Requires Blender installed on your desktop: install `assets/blender-mcp/addon.py` (or run `uvx mcp-for-blender install-addon`) and enable **Interface: MCP for Blender** in Blender Preferences. |
| **Watch / Claude Video (`watch`, `bradautomates/claude-video`)** | https://aistudio.google.com/apikey | Local frame + caption engine works with zero keys (`ffmpeg` + `yt-dlp`). Optionally set `GEMINI_API_KEY` in `~/.config/watch/.env` to let Gemini watch entire YouTube videos natively. |
| **OpenMontage (`openmontage`, `OpenMontageInc/OpenMontage`)** | https://github.com/OpenMontageInc/OpenMontage | Clone & run `make setup` for `~/OpenMontage` (zero-key Piper TTS + Remotion + HyperFrames work free; optionally add cloud provider keys to `~/OpenMontage/.env`). |
| **VideoLingo (`videolingo`, `Huanshere/VideoLingo`)** | https://github.com/Huanshere/VideoLingo | Clone & run `uv venv --seed --python 3.12 .venv && .venv/bin/python installer.py --no-launch` (set your LLM API URL/key + TTS provider in `~/VideoLingo/config.yaml`). |
| **Last 30 Days (`last30days`)** | https://github.com/mvanhorn/last30days-skill | Public search works out of the box; optionally configure X/Reddit/YouTube/Brave API keys in its setup for deeper social queries. |

---

## 4. Desktop / GPU-Only Tools Mentioned in Reference Videos (Install on Your Own PC, Not Headless VMs)

- **Craft Anything Desktop (`storytold/craft-anything`)** — Prebuilt Linux x86_64 GUI binary requires X11/Wayland; headless `craft-anything-cli` + MCP can be built from source with `cargo build --release -p craft-anything-cli` (Rust ≥ 1.97).
- **Blender Desktop (`blender.org`)** — Required locally to connect with `mcp-for-blender` (`assets/blender-mcp/addon.py`).
- **HeyGem (`duixcom/Duix-Avatar`)** — Requires Windows/Ubuntu with NVIDIA GPU (RTX 4070+), 32 GB RAM, ~130 GB disk, and Docker Desktop.
- **ComfyUI (`Comfy-Org/ComfyUI`)** — Download Comfy Desktop at https://www.comfy.org/download (requires 8 GB+ VRAM GPU or Apple Silicon).
- **Handy (`cjpais/Handy`)** — Offline push-to-talk dictation desktop app (`brew install --cask handy` / `winget install cjpais.Handy` / https://handy.computer/).
- **Upscayl / AppFlowy / LocalSend / Recordly** — Local desktop GUI / LAN apps for macOS, Windows, or Linux desktop.
- **HeyNock (`heynock.com`)** — macOS (Apple Silicon) / Windows Beta desktop overlay app.
- **CodeBanana** — Hosted SaaS team workspace web platform.
- **OpenCut (`OpenCut-app/OpenCut`)** — Open-source CapCut browser/desktop alternative (try online at https://opencut.app).

