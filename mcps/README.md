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

---

## Step 1: Install the MCP Binaries

```bash
# Node.js MCP servers (Node 20+ required)
npm install -g \
  @upstash/context7-mcp \
  @playwright/mcp \
  @supabase/mcp-server-supabase \
  @inworld/cli \
  vercel

# Python MCP server (NVIDIA SkillSpector)
pip install skillspector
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
```

### Option C — Antigravity
- **Chrome DevTools MCP** is available directly as a built-in plugin (`chrome-devtools-plugin`).
- For hosted OAuth MCP servers (Supabase, Vercel, Notion, Canva, etc.), connect them from the **Plugins** page.
- CLI-backed tools (`inworld`, `skillspector`, `vercel`) can also be called directly from the terminal without needing an MCP wrapper.

---

## Quick Usage Examples

- **Context7:** *"Use Context7 to fetch the latest Next.js App Router docs before implementing this route."*
- **Playwright / Chrome DevTools:** *"Open localhost:3000, click through the signup flow, check console errors, and screenshot the result."*
- **Supabase:** *"Inspect my Supabase tables and write a migration for the `orders` table."*
- **Vercel:** *"Deploy this project to Vercel and verify the production build logs."*
- **Inworld:** *"Synthesize a 30-second energetic narration using Inworld voice `Dennis` and save to `assets/audio/vo.mp3`."*
- **SkillSpector:** *"Scan `./some-new-skill` with SkillSpector before installing it."*
