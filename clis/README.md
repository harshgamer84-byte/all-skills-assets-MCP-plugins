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
  @aweray/aweshell-cli
```

### Python CLIs (Python 3.12+ recommended)
```bash
pip install \
  cli-anything-hub \
  graphifyy \
  headroom-ai \
  skillspector \
  "git+https://github.com/virgiliojr94/book-to-skill.git[pdf,epub,docx,html,rtf]" \
  "git+https://github.com/Panniantong/Agent-Reach.git"

# Optional: Local open-source voice cloning (CPU PyTorch wheel — avoids ~3 GB CUDA bloat on CPU-only machines)
pip install --index-url https://download.pytorch.org/whl/cpu torch torchaudio
pip install omnivoice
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
| `book-to-skill` | `virgiliojr94/book-to-skill` | None | `book-to-skill --check` (extracts frameworks from PDF/EPUB/DOCX into skills) |
| `agent-reach` | `Panniantong/Agent-Reach` | None (public channels) | `agent-reach channels` · `agent-reach read <url>` |
| `cli-hub` | `cli-anything-hub` | None | `cli-hub list` · `cli-hub search video` · `cli-hub install <app>` |
| `graphify` | `graphifyy` | None | Run inside a repo to build a local AST knowledge graph (`graphify`) |
| `headroom` | `headroom-ai` | None | `headroom wrap claude` · `headroom proxy --port 8787` |
| `skillspector` | `skillspector` | None (`--no-llm`) | `skillspector scan <path> --no-llm --format json` |
| `omnivoice-demo` | `omnivoice` | None | `omnivoice-demo --port 8001` (local zero-shot voice cloning UI) |
