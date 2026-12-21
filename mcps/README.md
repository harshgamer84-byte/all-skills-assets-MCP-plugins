# MCP Servers — Installation & Usage Guide (For All AI Clients)

A clean, secret-free template is provided in [`mcps/mcp.json`](./mcp.json).

---

## Included MCP Servers

| MCP Server | Package / Endpoint | Auth Needed | What It Does |
|---|---|---|---|
| **Context7** | `@upstash/context7-mcp` (`context7-mcp`) | None (optional API key) | Fetches up-to-date official documentation for libraries and frameworks before the AI writes code. |
| **Playwright MCP** | `@playwright/mcp` (`playwright-mcp`) | None | Gives your AI full browser automation (click flows, fill forms, inspect DOM, take screenshots, catch UI bugs). |
| **Chrome DevTools MCP** | `chrome-devtools-mcp` (`npx -y chrome-devtools-mcp@latest`) | None | Direct Chrome DevTools control (DOM/CSS, console messages, network requests, Lighthouse, performance traces, heap snapshots). *(Built-in in Antigravity.)* |
| **Supabase MCP** | `@supabase/mcp-server-supabase` (`mcp-server-supabase`) | `SUPABASE_ACCESS_TOKEN` | Reads live Supabase schemas, runs SQL queries, and manages migrations safely (defaults to `--read-only`). |
| **Vercel MCP** | `https://mcp.vercel.com` (HTTP) + `vercel` CLI | Vercel OAuth | Deploys projects, inspects preview/production builds, and reads deployment logs directly from chat. |
| **Inworld MCP** | `@inworld/cli` (`inworld-mcp`) | `INWORLD_API_KEY` or `inworld login` | Speech synthesis (499 voices across 33 languages), voice cloning, voice design, STT transcription, and Inworld docs search. |
| **SkillSpector MCP** | `skillspector` (`skillspector mcp`) | None (static mode) | NVIDIA SkillSpector security scanner exposed as MCP tools to audit skills before installing them. |
| **Blender MCP** | `mcp-for-blender` (`mcp-for-blender`) | None (needs Blender desktop addon) | Lets your AI control Blender directly to create, modify, and render 3D scenes from prompts (`assets/blender-mcp/addon.py`). |
| **Earshot MCP** | `earshot` (`earshot mcp`) | None (CPU-only) | Generates 922 procedural & modeled sound effects in code and critiques/measures audio files for videos, apps, and games. |
| **REA MCP** | `rea-agents` (`rea-agents mcp`) | None | Reverse-engineering MCP server & CLI for analyzing web bundles, Electron/JS apps, binaries, and native UIs. |
| **FFmpeg Skill MCP** | `ffmpeg-skill` (`ffmpeg-skill mcp`) | None (local FFmpeg) | 41 local FFmpeg video editing tools (cuts, captions, audiograms, aspect ratios, LUFS loudness verification) — no cloud or API keys. |
| **Magic UI MCP** | `@magicuidesign/mcp` (`npx -y @magicuidesign/mcp@2.1.2`) | None | Fetches Magic UI animated React/Tailwind components, blocks, and install commands directly into your editor. |
| **Higgsfield MCP** | `https://mcp.higgsfield.ai/mcp` (HTTP) + `@higgsfield/cli` | Higgsfield OAuth (paid credits) | Generates AI images and video clips across 35+ models (Soul, Cinema Studio, Flux, Kling, Veo). Use `@higgsfield/cli` for Claude Code/Codex. |

---

## Step 1: Install the MCP Binaries

```bash
# Node.js MCP servers (Node 20+ required)
npm install -g \
  @upstash/context7-mcp \
  @playwright/mcp \
  @supabase/mcp-server-supabase \
  @inworld/cli \
  vercel \
  rea-agents \
  ffmpeg-skill \
  @magicuidesign/mcp@2.1.2
npm install -g --allow-scripts=@higgsfield/cli @higgsfield/cli

# Python MCP servers
pip install skillspector mcp-for-blender "earshot @ git+https://github.com/Leonxlnx/earshot"
```

## Step 2: Configure Your AI Client

### Option A — Generic `~/.mcp.json` (Cursor / Windsurf / Cline / Claude Desktop / Codex)
Copy `mcps/mcp.json` to `~/.mcp.json` (or merge its `mcpServers` block into your client's MCP config file), then export any optional tokens in your shell profile (`~/.bashrc` / `~/.zshrc`):
```bash
export INWORLD_API_KEY="your-base64-inworld-key"
export SUPABASE_ACCESS_TOKEN="your-supabase-pat"
```

### Option B — Claude Code (`claude mcp add`)
```bash
claude mcp add context7 -- context7-mcp
claude mcp add playwright -- playwright-mcp
claude mcp add chrome-devtools -- npx -y chrome-devtools-mcp@latest
claude mcp add supabase -- mcp-server-supabase --read-only
claude mcp add --transport http vercel https://mcp.vercel.com
claude mcp add inworld -- inworld-mcp
claude mcp add skillspector -- skillspector mcp
claude mcp add blender -- mcp-for-blender
claude mcp add earshot -- earshot mcp
claude mcp add rea -- rea-agents mcp
claude mcp add ffmpeg-skill -- ffmpeg-skill mcp
claude mcp add magicui -- npx -y @magicuidesign/mcp@2.1.2
# Higgsfield: for Claude Desktop/Web add https://mcp.higgsfield.ai/mcp in Connectors;
# for Claude Code, Higgsfield recommends `higgsfield auth login` + bundled `higgsfield-*` skills.
```

### Option C — Antigravity
- **Chrome DevTools MCP** is available directly as a built-in plugin (`chrome-devtools-plugin`).
- For hosted OAuth MCP servers (Supabase, Vercel, Notion, Canva, Higgsfield, etc.), connect them from the **Plugins** page or client Connectors UI.
- CLI-backed tools (`inworld`, `skillspector`, `vercel`, `earshot`, `rea-agents`, `higgsfield`) can also be called directly from the terminal without needing an MCP wrapper.

---

## Quick Usage Examples

- **Context7:** *"Use Context7 to fetch the latest Next.js App Router docs before implementing this route."*
- **Playwright / Chrome DevTools:** *"Open localhost:3000, click through the signup flow, check console errors, and screenshot the result."*
- **Supabase:** *"Inspect my Supabase tables and write a migration for the `orders` table."*
- **Vercel:** *"Deploy this project to Vercel and verify the production build logs."*
- **Inworld:** *"Synthesize a 30-second energetic narration using Inworld voice `Dennis` and save to `assets/audio/vo.mp3`."*
- **Earshot:** *"Generate 3 gravel footstep sound effects with `earshot make` and measure their LUFS loudness."*
- **Blender MCP:** *"Build a low-poly studio lighting scene in Blender and render a 1080p preview."*
- **REA:** *"Analyze this Electron/web bundle and generate a reconstruction ledger with `rea-agents`."*
- **SkillSpector:** *"Scan `./some-new-skill` with SkillSpector before installing it."*

