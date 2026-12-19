# Plugins — Installation & Usage Guide (For All AI Clients)

All skills extracted from these plugins are **already bundled under `skills/`** so any AI coding agent (Claude Code, Codex, Cursor, Gemini CLI, Antigravity, OpenCode) can use them immediately after running `./install.sh`.

If you use **Claude Code's native `/plugin` marketplace** and also want slash commands & native hooks, use the official plugin commands below.

---

## Plugin Catalog

| Plugin Pack | Upstream Repo | Bundled Skills Location | Claude Code Native Install (Optional) | What It Does |
|---|---|---|---|---|
| **Anthropic Official Plugins** (`frontend-design`, `claude-code-setup`, `claude-security`) | `anthropics/claude-plugins-official` | `skills/03-design-and-ui/frontend-design`, `skills/04-engineering-and-workflow/claude-automation-recommender`, `skills/06-security-and-auditing/{claude-security,threat-model,attack-surface-analysis,ci-review}` | `/plugin install frontend-design@claude-plugins-official` · `claude-code-setup@claude-plugins-official` · `claude-security@claude-plugins-official` | Bold frontend design, read-only codebase automation recommendations, and multi-agent security auditing. |
| **Superpowers** | `obra/superpowers` | `skills/04-engineering-and-workflow/` (14 skills) | `/plugin marketplace add obra/superpowers` | Forces brainstorming, written plans, TDD, systematic debugging, and verification before shipping. |
| **Addy Osmani Agent Skills** | `addyosmani/agent-skills` | `skills/04-engineering-and-workflow/` & `03-design-and-ui/` (26 skills) | `npx skills add addyosmani/agent-skills` | Spec-first, atomic-task, incremental-slice engineering workflow (`/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`). |
| **Ponytail 5** | `DietrichGebert/ponytail` | `skills/04-engineering-and-workflow/ponytail*` (7 skills) | `/plugin marketplace add DietrichGebert/ponytail` → `/plugin install ponytail@ponytail` | Cuts code bloat (~53%) and output tokens (~45%) while raising test coverage. |
| **Open Steps** | `kharmanskyi/open-steps` | `skills/04-engineering-and-workflow/os-*` (8 skills) | `claude plugin marketplace add ./open-steps && claude plugin install open-steps@open-steps` | 8 plain-English commands (`/os-done-or-not`, `/os-step-by-step`, `/os-ask-simple`, `/os-whats-next`, `/os-check-work`, `/os-say-simple`, `/os-what-could-go-wrong`, `/os-big-picture`). |
| **HyperFrames** | `heygen-com/hyperframes` | `skills/01-video-and-audio/hyperframes*` (15 skills) | `npx skills add heygen-com/hyperframes` | HTML/CSS/GSAP video editor & deterministic MP4 renderer by HeyGen. |
| **Lemo-Opuscar** | `lemomo-ai/lemo-opuscar` | `skills/01-video-and-audio/lemo-opuscar` + `assets/lemo-opuscar-library` | `claude plugin marketplace add lemomo-ai/lemo-opuscar && claude plugin install lemo-opuscar@lemolab` | 99 code-rendered animated explainer film styles. |
| **ScrollCraft** | `nateherkai/scroll-craft` | `skills/03-design-and-ui/scroll-craft` | Bundled (`skills/03-design-and-ui/scroll-craft`) | Scroll-driven landing page engine with frame-by-frame scroll verification. |
| **OpenSEO** | `every-app/open-seo` | `skills/05-seo-and-marketing/` (13 skills) | Bundled (`skills/05-seo-and-marketing/`) | Keyword research, clustering, competitor gaps, backlinks, technical SEO audits, AI visibility. |
| **Google Workspace CLI** | `googleworkspace/cli` | `skills/07-google-workspace/` (95 skills) | `npm install -g @googleworkspace/cli` | Drive, Gmail, Calendar, Docs, Sheets, Slides, Tasks, Meet, and Chat workflows. |
| **CLI-Anything** | `HKUDS/CLI-Anything` | `skills/04-engineering-and-workflow/{cli-anything,cli-hub-meta-skill}` | `/plugin marketplace add HKUDS/CLI-Anything` | Builds agent-native Python CLI harnesses for desktop apps and repos. |
| **Claude-Mem** | `thedotmack/claude-mem` | `skills/04-engineering-and-workflow/{mem-search,mem-setup,mode-creator,openclaw,learn-codebase,...}` | See `thedotmack/claude-mem` README | Persistent cross-session memory across coding sessions. |
| **Impeccable** | `pbakaus/impeccable` | `skills/03-design-and-ui/impeccable` | Bundled (`skills/03-design-and-ui/impeccable`) | High-craft anti-AI-slop UI design engine and critique rules. |
| **VibeSec** | `BehiSecc/VibeSec-Skill` | `skills/06-security-and-auditing/vibesec` | Bundled (`skills/06-security-and-auditing/vibesec`) | Bug-bounty security review checklist for AI-built web apps. |
| **NVIDIA SkillSpector** | `nvidia/skillspector` | `skills/06-security-and-auditing/skill-inspector` | `pip install skillspector` | Antivirus / security scanner for AI agent skills & MCP configs (`/skill-inspector`). |
| **Find Skills** | `vercel-labs/skills` | `skills/04-engineering-and-workflow/find-skills` | `npx skills find <query>` | Discovers and installs additional community skills from `skills.sh`. |
| **LifeOS** | `danielmiessler/LifeOS` | `skills/04-engineering-and-workflow/LifeOS-INSTALL-ONLY` | **Website Prompt Required** — see `MANUAL_WEBSITE_PROMPTS.md` | Full personal AI operating system (TELOS, Pulse dashboard, Algorithm, hooks, memory). |

---

## Note on Excluded / Skipped Plugins
- **Scrapling MCP (`D4Vinci/Scrapling`)** was intentionally excluded because its advertised workflow focuses on bypassing Cloudflare Turnstile and anti-bot protections.
- **OmniRoute** and **FreeLLMAPI** were intentionally excluded per user preference.
