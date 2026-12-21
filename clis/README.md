# Companion CLI Tools — Installation & Usage Guide

All standalone CLI tools paired with the skills in this repository.

## One-Command Installation

### Node.js CLIs (Node 20+ required)
```bash
npm install -g \
  @inworld/cli \
  hyperframes \
  @googleworkspace/cli \
  @upstash/context7-mcp \
  @supabase/mcp-server-supabase \
  @playwright/mcp \
  vercel \
  just-scrape \
  skillui \
  @agentrhq/webcmd \
  @glasser-ai/cli \
  @aweray/aweshell-cli \
  rea-agents \
  ffmpeg-skill \
  @magicuidesign/mcp@2.1.2

# Higgsfield CLI requires its postinstall binary script
npm install -g --allow-scripts=@higgsfield/cli @higgsfield/cli

# Web & Video JS Animation Toolkit (12 libraries in ~/animation-toolkit)
mkdir -p ~/animation-toolkit && npm --prefix ~/animation-toolkit install \
  @motion-canvas/core @motion-canvas/2d motion animejs lottie-web lume two.js konva @tweenjs/tween.js shifty ola gifenc
```

### Python CLIs (Python 3.12+ recommended)
```bash
pip install \
  cli-anything-hub \
  graphifyy \
  headroom-ai \
  skillspector \
  mcp-for-blender \
  "earshot @ git+https://github.com/Leonxlnx/earshot" \
  "git+https://github.com/virgiliojr94/book-to-skill.git[pdf,epub,docx,html,rtf]" \
  "git+https://github.com/Panniantong/Agent-Reach.git"

# Manim Community (math & explainer animations; requires libcairo2-dev libpango1.0-dev pkg-config on Linux)
python3 -m venv ~/venvs/manim && ~/venvs/manim/bin/pip install manim && ln -sf ~/venvs/manim/bin/manim ~/.local/bin/manim

# Optional: Local open-source voice cloning (CPU PyTorch wheel — avoids ~3 GB CUDA bloat on CPU-only machines)
pip install --index-url https://download.pytorch.org/whl/cpu torch torchaudio
pip install omnivoice
```

### Native Rust Releases (`jcode` & `craft-anything`)
```bash
# Jcode (MIT Rust multi-agent coding harness — download latest release from https://github.com/1jehuang/jcode/releases)
gh release download -R 1jehuang/jcode -p "*linux-x86_64.tar.gz" -D /tmp/jcode_dl && tar -xzf /tmp/jcode_dl/*.tar.gz -C ~/.local/bin && ln -sf ~/.local/bin/jcode-linux-x86_64 ~/.local/bin/jcode

# Craft Anything (320-tool Rust reverse-engineering workbench — https://github.com/storytold/craft-anything/releases)
# Download desktop release or build headless CLI with: cargo build --release -p craft-anything-cli
```

---

## Tool Reference & Quick Usage

| CLI Command | Package | Auth / Key | Quick Usage Example |
|---|---|---|---|
| `inworld` / `inworld-mcp` | `@inworld/cli` | `INWORLD_API_KEY` or `inworld login` | `inworld tts list-voices` · `inworld tts synthesize "Hello" --voice Dennis --output vo.mp3` |
| `hyperframes` | `hyperframes` | None | `hyperframes init my-video` · `hyperframes check --json` · `hyperframes render` |
| `gws` | `@googleworkspace/cli` | `gws auth login` | `gws drive files list` · `gws gmail messages list` |
| `skillui` | `skillui` | None | `skillui --url https://stripe.com` (extracts design system to local folder) |
| `webcmd` | `@agentrhq/webcmd` | None | `webcmd browser` (self-learning per-domain browser navigation memory) |
| `just-scrape` | `just-scrape` | `SGAI_API_KEY` | `just-scrape validate` · `just-scrape scrape <url> --prompt "extract prices"` |
| `glasser` | `@glasser-ai/cli` | `glasser login` / `GLASSER_API_KEY` | `glasser balance --json` · `glasser search "company enrichment"` |
| `aweshell-cli` | `@aweray/aweshell-cli` | Wizard + browser claim | `aweshell-cli context wizard --format json` → `aweshell-cli file-hosting <dir> --format json` |
| `vercel` | `vercel` | `vercel login` | `vercel --prod` |
| `higgsfield` | `@higgsfield/cli` | `higgsfield auth login` | `higgsfield --help` (AI image/video generation across 35+ models) |
| `rea-agents` | `rea-agents` | None | `rea-agents analyze-web-bundle <url>` · `rea-agents mcp` |
| `earshot` | `Leonxlnx/earshot` | None | `earshot make "footstep on gravel" -o step.ogg` · `earshot mcp` |
| `mcp-for-blender` | `mcp-for-blender` | None (needs Blender addon) | `mcp-for-blender` (MCP bridge for Blender 3D scenes) |
| `jcode` | `1jehuang/jcode` | `jcode login` | `jcode` · `jcode run "<prompt>"` · `jcode telemetry` |
| `craft-anything` | `storytold/craft-anything` | Local agent | `craft-anything-cli commands` · `craft-anything-cli mcp` |
| `book-to-skill` | `virgiliojr94/book-to-skill` | None | `book-to-skill --check` (extracts frameworks from PDF/EPUB/DOCX into skills) |
| `agent-reach` | `Panniantong/Agent-Reach` | None (public channels) | `agent-reach channels` · `agent-reach read <url>` |
| `cli-hub` | `cli-anything-hub` | None | `cli-hub list` · `cli-hub search video` · `cli-hub install <app>` |
| `graphify` | `graphifyy` | None | Run inside a repo to build a local AST knowledge graph (`graphify`) |
| `headroom` | `headroom-ai` | None | `headroom wrap claude` · `headroom proxy --port 8787` |
| `skillspector` | `skillspector` | None (`--no-llm`) | `skillspector scan <path> --no-llm --format json` |
| `omnivoice-demo` | `omnivoice` | None | `omnivoice-demo --port 8001` (local zero-shot voice cloning UI) |
| `OpenMontage` | `OpenMontageInc/OpenMontage` | Optional `.env` keys | `cd ~/OpenMontage && make preflight` · `make demo` (12 video pipelines, 141 built-in skills) |
| `VideoLingo` | `Huanshere/VideoLingo` | LLM API key in `config.yaml` | `cd ~/VideoLingo && .venv/bin/python start.py --api` (AI video translation, subtitling & dubbing) |
| `ffmpeg-skill` | `ffmpeg-skill` | None (local FFmpeg) | `ffmpeg-skill doctor --json` · `ffmpeg-skill mcp` (41 local FFmpeg editing tools) |
| `manim` | `ManimCommunity/manim` (`v0.22.1`) | None (Cairo/Pango + FFmpeg) | `manim -pqm scene.py SceneName` (programmatic math & technical explainer videos) |
| `magicui` MCP | `@magicuidesign/mcp` (`v2.1.2`) | None | `npx -y @magicuidesign/mcp@2.1.2` (animated React/Tailwind component catalog MCP) |
| `~/animation-toolkit` | 12 JS animation libraries | None | `@motion-canvas/core`, `@motion-canvas/2d`, `motion`, `animejs`, `lottie-web`, `lume`, `two.js`, `konva`, `@tweenjs/tween.js`, `shifty`, `ola`, `gifenc` |
