# All Skills, Assets, MCPs & Plugins

> **Complete, cleanly categorized AI agent toolkit** — 256 skills (254 bundled + 2 official website-prompt installs), creative asset libraries (99 film/color/LUT styles), MCP server configs, plugins, CLIs, security audit, and strict onboarding instructions for AI agents.

## 🤖 FOR AI AGENTS CLONING THIS REPOSITORY (READ FIRST)

If a user gives you this repository to install or replicate their environment:

1. **Read [`AGENTS.md`](./AGENTS.md)** (and [`CLAUDE.md`](./CLAUDE.md)) before doing anything else.
2. **Run [`install.sh`](./install.sh)**:
   ```bash
   bash ./install.sh --skills-only   # Bundled skills + assets + ~/.mcp.json template
   bash ./install.sh --all           # Also installs all global npm & Python CLIs/MCPs
   ```
3. **Read [`MANIFEST.json`](./MANIFEST.json)** and **MANDATORILY report back to the user with an itemized list of EVERY SINGLE skill, asset pack, MCP server, plugin, and CLI you installed and what each one does.**
4. **Read [`MANUAL_WEBSITE_PROMPTS.md`](./MANUAL_WEBSITE_PROMPTS.md)** and **explicitly tell the user every item that cannot be fully bundled and requires copying/pasting a prompt from its official website, approving consent, signing into OAuth, or setting an API key** (e.g., LifeOS, Tinycharts, Inworld AI, Supabase, Vercel, Google Workspace, Glasser, Claude Code Marketplace plugins).

---

## 📂 Repository Structure

| Path | Contents |
|---|---|
| [`AGENTS.md`](./AGENTS.md) | Mandatory installation & itemized reporting protocol for all AI agents |
| [`CLAUDE.md`](./CLAUDE.md) | Pointer for Claude Code / Antigravity / Cursor / Codex |
| [`MANIFEST.json`](./MANIFEST.json) | Machine-readable catalog of all 256 skills with paths, modes, and descriptions |
| [`MANUAL_WEBSITE_PROMPTS.md`](./MANUAL_WEBSITE_PROMPTS.md) | Items requiring official website prompts, consent gates, OAuth logins, or API keys |
| [`install.sh`](./install.sh) | One-command installer (`--skills-only` or `--all`) |
| [`skills/`](./skills/) | 254 bundled skills + 2 `*-INSTALL-ONLY` stubs sorted into 8 clean categories |
| [`assets/`](./assets/) & [`assets/README.md`](./assets/README.md) | Lemo-Opuscar 99-style cinema library (`~/lemo-opuscar`) + AweShell demo assets |
| [`mcps/`](./mcps/) & [`mcps/README.md`](./mcps/README.md) | Secret-free `~/.mcp.json` template (Context7, Playwright, Supabase, Vercel, Inworld) + setup guides |
| [`plugins/`](./plugins/) & [`plugins/README.md`](./plugins/README.md) | Claude Code / agent plugin marketplaces & installation commands |
| [`clis/`](./clis/) & [`clis/README.md`](./clis/README.md) | Global Node.js & Python CLIs (`inworld`, `hyperframes`, `gws`, `skillspector`, `omnivoice`, etc.) |
| [`security/SKILL_INSPECTOR_REPORT.md`](./security/SKILL_INSPECTOR_REPORT.md) | Full NVIDIA SkillSpector (`v2.14.0`) + source-aware semantic audit of all installed skills & MCPs |

---

## 🗂️ Skills Summary by Category

| Category | Count | Folder |
|---|---:|---|
| 01. Video & Audio Production | 24 | [`skills/01-video-and-audio/`](./skills/01-video-and-audio/) |
| 02. Animation, Motion & 3D | 6 | [`skills/02-animation-and-3d/`](./skills/02-animation-and-3d/) |
| 03. Design Systems & UI/UX | 9 | [`skills/03-design-and-ui/`](./skills/03-design-and-ui/) |
| 04. Engineering, Coding & Agent Workflows | 93 | [`skills/04-engineering-and-workflow/`](./skills/04-engineering-and-workflow/) |
| 05. SEO, Content & Marketing | 13 | [`skills/05-seo-and-marketing/`](./skills/05-seo-and-marketing/) |
| 06. Security & Auditing | 9 | [`skills/06-security-and-auditing/`](./skills/06-security-and-auditing/) |
| 07. Google Workspace (`gws`) | 95 | [`skills/07-google-workspace/`](./skills/07-google-workspace/) |
| 08. Research, Scraping & Data | 7 | [`skills/08-research-and-data/`](./skills/08-research-and-data/) |
| **Total** | **256** | — |

---

## 📖 Complete Skill Catalog

<details>
<summary><strong>01. Video & Audio Production (24 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`agent-wrapped`](./skills/01-video-and-audio/agent-wrapped) | Bundled | Make a personal Wrapped video from local agent history, memories or supplied notes. Use for “make my Wrapped”, Claude Wrapped, Claude Code Wrapped, Codex Wrapped, ChatGPT Wrappe... |
| [`ai-video-editor`](./skills/01-video-and-audio/ai-video-editor) | Bundled | Edit a talking-head video end to end for free. Asks a few questions, cuts silent parts and mistakes (retakes, false starts) using local Whisper, adds code-drawn motion graphics... |
| [`broll-finder`](./skills/01-video-and-audio/broll-finder) | Bundled | Pull b-roll from the user''s own footage library for a voiceover, interview, podcast or talking-head video. Matches each line of narration to cutaway shots by meaning, 100% loca... |
| [`captions-overlay`](./skills/01-video-and-audio/captions-overlay) | Bundled | Overlay doctrine for captions in HyperFrames videos — the caption MODEL (drop / rail / embed) and the rule that captions are an OVERLAY composited on top of the film, never a re... |
| [`changelog-video`](./skills/01-video-and-audio/changelog-video) | Bundled | Turn a weekly changelog .md into a finished branded changelog video (square 1080, ~45-60s, Annie VO, animated brand background, mock-UI visualizations, lowkey captions). Use whe... |
| [`cut-the-curve`](./skills/01-video-and-audio/cut-the-curve) | Bundled | The technique catalog: five velocity-matched SEAMS (zoom-through, INVERSE zoom-through, cut-the-curve, waterfall cut, rack-focus blur-cut) plus the two in-scene techniques — wat... |
| [`faceless-shorts`](./skills/01-video-and-audio/faceless-shorts) | Bundled | Make narrated faceless YouTube Shorts / TikToks / Reels fully in code on the user's computer, with a free local AI voice and word-synced captions, $0. Six styles - Deep Dive 3D... |
| [`find-footage`](./skills/01-video-and-audio/find-footage) | Bundled | Search the user''s own videos and photos by meaning, 100% local with Reelary on Mac or Windows. Finds a shot by describing it (exact start and end times), photos by what is in t... |
| [`hyperframes-cli`](./skills/01-video-and-audio/hyperframes-cli) | Bundled | HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures. |
| [`hyperframes-registry`](./skills/01-video-and-audio/hyperframes-registry) | Bundled | About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera mov... |
| [`inworld-video-voices`](./skills/01-video-and-audio/inworld-video-voices) | Bundled | Generate studio-quality video production voiceovers, character voices, voice clones, and custom-designed voices using Inworld AI (platform.inworld.ai) via the `inworld` CLI or R... |
| [`lemo-opuscar`](./skills/01-video-and-audio/lemo-opuscar) | Bundled | Direct and produce a short film made entirely in code, in one of the styles of the Lemo-Opuscar library (e.g. Impasto Oil Painting 油画厚涂, Watercolor Brush 水彩笔刷, Ukiyo-e 浮世绘, Sate... |
| [`media-use`](./skills/01-video-and-audio/media-use) | Bundled | Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks... |
| [`moneyprinterturbo-video`](./skills/01-video-and-audio/moneyprinterturbo-video) | Bundled | Use this skill whenever the user wants to create a finished video from a topic, title, idea, prompt, or script with MoneyPrinterTurbo. This includes short-form, voice-over, educ... |
| [`motion-doctrine`](./skills/01-video-and-audio/motion-doctrine) | Bundled | GATEWAY — load FIRST before composing any HyperFrames animation or video. The high-level motion law that makes a multi-scene video feel like ONE continuous camera move instead o... |
| [`oversized-cursor`](./skills/01-video-and-audio/oversized-cursor) | Bundled | House-style oversized macOS cursor technique for HyperFrames launch videos. Load whenever a scene involves cursors or a pointer-led action, when kicking off a UI scene, when ign... |
| [`pixabay-sfx`](./skills/01-video-and-audio/pixabay-sfx) | Bundled | Find, download, and mix royalty-free sound effects (whooshes, risers, impacts, pops, clicks, ambient beds, Foley, UI sounds) from Pixabay Sound Effects (https://pixabay.com/soun... |
| [`remotion-to-hyperframes`](./skills/01-video-and-audio/remotion-to-hyperframes) | Bundled | Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or... |
| [`reverse-any-video`](./skills/01-video-and-audio/reverse-any-video) | Bundled | Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Us... |
| [`seam-craft`](./skills/01-video-and-audio/seam-craft) | Bundled | Render-correctness doctrine for scene-to-scene seams in HyperFrames launch videos — the prerequisites that make transitions composite correctly on the master timeline. Load when... |
| [`slideshow`](./skills/01-video-and-audio/slideshow) | Bundled | Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an... |
| [`stock-footage`](./skills/01-video-and-audio/stock-footage) | Bundled | 免费实拍/档案素材检索——16 个免登录或免费注册素材源（NASA/Wikimedia/Archive.org/LOC/NARA/Mixkit/Pexels/Pixabay 等）统一搜索、下载、溯源清单。做实拍混剪、纪录片感、空镜 B-roll 类视频需要真实素材时调用；也可为文章配图找公有领域图。只收免费/自由许可源，与「数据通道只用免登录公开源」定... |
| [`stream-clips`](./skills/01-video-and-audio/stream-clips) | Bundled | Turns long livestreams and videos into ready-to-post vertical clips (TikTok, Reels, YouTube Shorts) on any topic or game (GTA 6, Valorant, Fortnite, Minecraft, chess, podcasts..... |
| [`style-sampling`](./skills/01-video-and-audio/style-sampling) | Bundled | Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for... |

</details>

<details>
<summary><strong>02. Animation, Motion & 3D (6 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`anatomy`](./skills/02-animation-and-3d/anatomy) | Bundled | Build crafted, highly detailed, interactive isometric SVG figures that explain a technical idea as a real physical object (a test rig, a dial gauge, a cabinet of drawers, a plot... |
| [`anima`](./skills/02-animation-and-3d/anima) | Bundled | Create crafted, accurate visualizations of anatomy, neurobiology, pharmacology, drugs, cells, and molecular biology. Show real biological structures and make their mechanisms vi... |
| [`factory-skill`](./skills/02-animation-and-3d/factory-skill) | Bundled | Turn a one line description of a factory ("a line that makes 2,000 e-bike motors a day", "a bakery that bakes 10,000 croissants an hour", "a battery cell gigafactory") into a si... |
| [`seecode`](./skills/02-animation-and-3d/seecode) | Bundled | Create animated, explorable editorial diagrams in 45 types (architecture, flowchart, sequence, state, ER, DB schema, UML class, swimlane, timeline, gantt, journey, tree, org cha... |
| [`teardown`](./skills/02-animation-and-3d/teardown) | Bundled | Build an interactive 3D simulator of a real machine or mechanism (an engine, a landing gear, a walking linkage, a pump, a gearbox) as one offline HTML page people can take apart... |
| [`tinycharts`](./skills/02-animation-and-3d/tinycharts-INSTALL-ONLY) | Website prompt | Draw a process or a place as an interactive, hand-drawn statechart sheet, in one of nine diagram types (flowchart, flow machine, comic strip, timeline, clock, exploded view, ann... |

</details>

<details>
<summary><strong>03. Design Systems & UI/UX (9 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`accessibility-engineering`](./skills/03-design-and-ui/accessibility-engineering) | Bundled | Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found. Use when auditing a page or component for accessibility, running axe-core or pa11y, t... |
| [`awesome-design-md`](./skills/03-design-and-ui/awesome-design-md) | Bundled | Access 134 real-world brand design systems (`DESIGN.md` files for Apple, Spotify, Airbnb, Nike, Tesla, Linear, Stripe, Vercel, Notion, Figma, etc.) from VoltAgent/awesome-design... |
| [`design-is`](./skills/03-design-and-ui/design-is) | Bundled | Audit a design against Dieter Rams' ten "Good design is..." principles, then hand off a /make-plan prompt for one of three outcomes — new design, refine design, or redesign. Use... |
| [`figma`](./skills/03-design-and-ui/figma) | Bundled | Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and conn... |
| [`frontend-ui-engineering`](./skills/03-design-and-ui/frontend-ui-engineering) | Bundled | Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages, creating components, implementing layouts, meeting WCAG a... |
| [`impeccable`](./skills/03-design-and-ui/impeccable) | Bundled | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashb... |
| [`open-design`](./skills/03-design-and-ui/open-design) | Bundled | Local-first open-source alternative to Claude Design (`nexu-io/open-design`) with 150+ brand design systems (`design-systems/`) and 115+ design templates (`design-templates/`) f... |
| [`scroll-craft`](./skills/03-design-and-ui/scroll-craft) | Bundled | Build premium scroll-driven landing pages for service, product, food, and drink brands. Plan the visitor journey, page grammar, emotional peak, and bespoke signature move. Creat... |
| [`wowerpoint`](./skills/03-design-and-ui/wowerpoint) | Bundled | Turn one document into a kawaii NotebookLM slide deck. Use for "wowerpoint this", "make a deck about <file>", "turn this report into slides", or any request to render a single d... |

</details>

<details>
<summary><strong>04. Engineering, Coding & Agent Workflows (93 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`2026`](./skills/04-engineering-and-workflow/2026) | Bundled | Open my Claude-Mem 2026 Year in Review. Only for an explicit personal recap request or /2026. |
| [`agent-cost-report`](./skills/04-engineering-and-workflow/agent-cost-report) | Bundled | Believable agent cost report for any period, default the last 7 full days PT, not counting today. Measured tokens from Claude Code transcripts priced at OpenRouter list prices (... |
| [`api-and-interface-design`](./skills/04-engineering-and-workflow/api-and-interface-design) | Bundled | Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or GraphQL endpoints, defining type contracts... |
| [`babysit`](./skills/04-engineering-and-workflow/babysit) | Bundled | Watch a pull request or review cycle until it is ready to merge. Use when asked to babysit, monitor, or keep checking PR comments, reviews, and CI until all actionable issues ar... |
| [`backup-setup`](./skills/04-engineering-and-workflow/backup-setup) | Bundled | Set up, check, or restore local claude-mem database snapshots. Use when the user says "set up backups", "back up my memories", "backup status", or "restore my database". |
| [`browser-testing-with-devtools`](./skills/04-engineering-and-workflow/browser-testing-with-devtools) | Bundled | Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect the DOM, capture console errors, ana... |
| [`build`](./skills/04-engineering-and-workflow/build) | Bundled | Fully automate a coding task with make-plan, do, and babysit. |
| [`build-and-release`](./skills/04-engineering-and-workflow/build-and-release) | Bundled | Fully automate building and releasing a coding task. |
| [`ccs-align`](./skills/04-engineering-and-workflow/ccs-align) | Bundled | Run the CCS Align seat's hourly breathing cycle — prove the local claude-mem worker is healthy, pull needle observations through search → timeline → get_observations, land them... |
| [`childhood`](./skills/04-engineering-and-workflow/childhood) | Bundled | Babysit a shipped release after merge, publication, or deployment. Verify published packages, production behavior, installed plugins, and late CI or user reports until the obser... |
| [`ci-cd-and-automation`](./skills/04-engineering-and-workflow/ci-cd-and-automation) | Bundled | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates, configure test runners in CI, or es... |
| [`claude-automation-recommender`](./skills/04-engineering-and-workflow/claude-automation-recommender) | Bundled | Analyze a codebase and recommend Claude Code automations (hooks, subagents, skills, plugins, MCP servers). Use when user asks for automation recommendations, wants to optimize t... |
| [`cli-anything`](./skills/04-engineering-and-workflow/cli-anything) | Bundled | Use when the user wants Codex to build, refine, test, validate, or list CLI-Anything harnesses for GUI applications or source repositories. Adapts the full CLI-Anything methodol... |
| [`cli-hub-meta-skill`](./skills/04-engineering-and-workflow/cli-hub-meta-skill) | Bundled | Discover agent-native CLIs for professional software. Access the live catalog to find tools for creative workflows, productivity, AI, and more. |
| [`cloud-sync`](./skills/04-engineering-and-workflow/cloud-sync) | Bundled | Set up or check claude-mem cloud sync with cmem.ai Pro. Use when the user says "set up cloud sync", "sync my memories", "cmem pro", "cloud backup", "sync status", or wants their... |
| [`code-review-and-quality`](./skills/04-engineering-and-workflow/code-review-and-quality) | Bundled | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to assess code quality... |
| [`code-simplification`](./skills/04-engineering-and-workflow/code-simplification) | Bundled | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, maintain, or extend than it should be. U... |
| [`codex-setup`](./skills/04-engineering-and-workflow/codex-setup) | Bundled | Verify Claude-Mem in Codex Desktop after installation or when the user asks whether this Codex checkout captures and recalls memory. Run a synthetic capture check and guide a se... |
| [`community-sweep`](./skills/04-engineering-and-workflow/community-sweep) | Bundled | Land community pull requests as the contributor and answer community issues on thedotmack/claude-mem. Takes stock of every open PR (the owner's own included, except the ones the... |
| [`constraint-driven-development`](./skills/04-engineering-and-workflow/constraint-driven-development) | Bundled | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds... |
| [`context-engineering`](./skills/04-engineering-and-workflow/context-engineering) | Bundled | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and c... |
| [`debugging-and-error-recovery`](./skills/04-engineering-and-workflow/debugging-and-error-recovery) | Bundled | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you encounter any unexp... |
| [`deprecation-and-migration`](./skills/04-engineering-and-workflow/deprecation-and-migration) | Bundled | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when migrating a database s... |
| [`diagnosing-superpowers`](./skills/04-engineering-and-workflow/diagnosing-superpowers) | Bundled | Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took too... |
| [`dispatching-parallel-agents`](./skills/04-engineering-and-workflow/dispatching-parallel-agents) | Bundled | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`documentation-and-adrs`](./skills/04-engineering-and-workflow/documentation-and-adrs) | Bundled | Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture decision (ADR) or the r... |
| [`doubt-driven-development`](./skills/04-engineering-and-workflow/doubt-driven-development) | Bundled | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceeding, when stress-test... |
| [`executing-plans`](./skills/04-engineering-and-workflow/executing-plans) | Bundled | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available |
| [`find-skills`](./skills/04-engineering-and-workflow/find-skills) | Bundled | Helps users discover and install agent skills. Use when the user asks to find or install a skill, or asks whether one exists for a task. Skip ordinary how-to questions that need... |
| [`finishing-a-development-branch`](./skills/04-engineering-and-workflow/finishing-a-development-branch) | Bundled | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| [`gbrain`](./skills/04-engineering-and-workflow/gbrain) | Bundled | Bring the user's GBrain pages into Claude-Mem as observations, then search them with mem-search. Use when the user wants to import, feed or sync their GBrain (garrytan/gbrain) i... |
| [`git-workflow-and-versioning`](./skills/04-engineering-and-workflow/git-workflow-and-versioning) | Bundled | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitted work in a messy working tree into... |
| [`graphify`](./skills/04-engineering-and-workflow/graphify) | Bundled | Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the existing graph should answer th... |
| [`headroom`](./skills/04-engineering-and-workflow/headroom) | Bundled | Use when a Python or TypeScript app sends large tool outputs, logs, JSON, search results or long chat history to an LLM and the task is to cut input tokens, reduce token cost, f... |
| [`host-observer`](./skills/04-engineering-and-workflow/host-observer) | Bundled | Use this when fulfilling claude-mem observer jobs on Grok Bot: reply only skip_summary or one full observation XML, never prose. |
| [`how-it-works`](./skills/04-engineering-and-workflow/how-it-works) | Bundled | Explain how claude-mem captures observations, when memory injection kicks in, and where data lives. Use when the user asks "how does claude-mem work?" or "what is this thing doi... |
| [`idea-refine`](./skills/04-engineering-and-workflow/idea-refine) | Bundled | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, when you need to stress-test assumptions... |
| [`incremental-implementation`](./skills/04-engineering-and-workflow/incremental-implementation) | Bundled | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up the next task from a p... |
| [`install`](./skills/04-engineering-and-workflow/install) | Bundled | Use this when setting up claude-mem on Cursor: local or remote worker, local host-login observer or remote cmem.ai inference. |
| [`interview-me`](./skills/04-engineering-and-workflow/interview-me) | Bundled | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confidence about the underly... |
| [`knowledge-agent`](./skills/04-engineering-and-workflow/knowledge-agent) | Bundled | Build and query AI-powered knowledge bases from claude-mem observations. Use when users want to create focused "brains" from their observation history, ask questions about past... |
| [`learn-codebase`](./skills/04-engineering-and-workflow/learn-codebase) | Bundled | Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user asks to "learn the codebase", "read the codebase",... |
| [`LifeOS`](./skills/04-engineering-and-workflow/LifeOS-INSTALL-ONLY) | Website prompt | Install and onboard a user into LifeOS — the Life Operating System (current state → ideal state via TELOS + the Algorithm). The agentic installer detects your OS + harness, wire... |
| [`mem-search`](./skills/04-engineering-and-workflow/mem-search) | Bundled | This skill should be used when the user asks to "search memory", "what do you remember about X", "check claude-mem", "mem search", "find past observations", "what did we do last... |
| [`mem-setup`](./skills/04-engineering-and-workflow/mem-setup) | Bundled | This skill should be used when the user asks to "set up claude-mem", "pair claude-mem", "connect cmem", "add my cmem key", "set up cloud sync in Cowork" or in the Claude app, or... |
| [`mode-creator`](./skills/04-engineering-and-workflow/mode-creator) | Bundled | Interactively create, install, activate, and verify custom claude-mem modes, including domain-specific observation types, concept tags, optional Telegram alerts, bot setup, work... |
| [`observability-and-instrumentation`](./skills/04-engineering-and-workflow/observability-and-instrumentation) | Bundled | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production... |
| [`oh-my-issues`](./skills/04-engineering-and-workflow/oh-my-issues) | Bundled | Cluster a GitHub issue backlog by root cause into a small set of plan-master issues, redirect children with a standardized comment, and bundle architectural-fix PRs that close c... |
| [`openclaw`](./skills/04-engineering-and-workflow/openclaw) | Bundled | This guide walks through setting up the claude-mem plugin on an OpenClaw gateway. By the end, your agents will have persistent memory across sessions via system prompt context i... |
| [`os-ask-simple`](./skills/04-engineering-and-workflow/os-ask-simple) | Bundled | ALWAYS invoke this skill before asking the user any technical question or offering options, and whenever they ask to be asked in plain words - "ask simple", "ask me simply", "as... |
| [`os-big-picture`](./skills/04-engineering-and-workflow/os-big-picture) | Bundled | ALWAYS invoke this skill when the user asks where the project as a whole stands - "where are we", "what's the big picture", "what have we built", "what is in this project", "map... |
| [`os-check-work`](./skills/04-engineering-and-workflow/os-check-work) | Bundled | ALWAYS invoke this skill when the user asks about work done outside this session - "check work", "check the others", "check other sessions" - or to accept one: "the session is d... |
| [`os-done-or-not`](./skills/04-engineering-and-workflow/os-done-or-not) | Bundled | ALWAYS invoke this skill when work wraps up or the user asks how it went - "done or not", "are we done", "what happened", "report", "what's the status of this ticket" - in any l... |
| [`os-say-simple`](./skills/04-engineering-and-workflow/os-say-simple) | Bundled | ALWAYS invoke this skill when the user asks for simpler or shorter about something said or written - "say it simply", "what does this mean", "I don't understand your answer", "t... |
| [`os-step-by-step`](./skills/04-engineering-and-workflow/os-step-by-step) | Bundled | ALWAYS invoke this skill when you need the user to act - run a command, paste a secret, click, approve - and whenever they ask how to do something or say they do not know what t... |
| [`os-what-could-go-wrong`](./skills/04-engineering-and-workflow/os-what-could-go-wrong) | Bundled | ALWAYS invoke this skill before anything hard to undo gets agreed to - a contract, a purchase, a migration, a launch, a price change, a reorganisation - and whenever the user as... |
| [`os-whats-next`](./skills/04-engineering-and-workflow/os-whats-next) | Bundled | ALWAYS invoke this skill when the user asks what to do next, what is left, or what is blocked - "what's next", "what now", "what should we work on", "anything I can do" - in any... |
| [`owner-goals`](./skills/04-engineering-and-workflow/owner-goals) | Bundled | Map what the owner wants from the prompts they typed themselves (prompts an agent wrote are left out), then sort it into focus areas, asks and rules, each with dated quotes, and... |
| [`pathfinder`](./skills/04-engineering-and-workflow/pathfinder) | Bundled | Map a codebase into feature-grouped flowcharts, identify duplicated concerns across features, and propose a unified architecture. Use when asked to "find the ideal path," unify... |
| [`performance-optimization`](./skills/04-engineering-and-workflow/performance-optimization) | Bundled | Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core... |
| [`planning-and-task-breakdown`](./skills/04-engineering-and-workflow/planning-and-task-breakdown) | Bundled | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too large to start, when yo... |
| [`ponytail`](./skills/04-engineering-and-workflow/ponytail) | Bundled | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read. Use on any coding task (writing, fixing, refactoring, rev... |
| [`ponytail-audit`](./skills/04-engineering-and-workflow/ponytail-audit) | Bundled | Quality audit of a whole repo: bugs, security holes, what breaks under real load, risky code without tests, slow paths, and what to delete, merge or split. Ranked, each finding... |
| [`ponytail-debt`](./skills/04-engineering-and-workflow/ponytail-debt) | Bundled | List every `shortcut:` comment (and older `ponytail:` ones) as a debt ledger. One-shot report, changes nothing. Use for "ponytail debt", "what did ponytail defer", "list the sho... |
| [`ponytail-gain`](./skills/04-engineering-and-workflow/ponytail-gain) | Bundled | Show ponytail's measured savings (code, cost, speed) from the benchmark. One-shot display. Use for /ponytail-gain, "what does ponytail save", "ponytail impact". |
| [`ponytail-help`](./skills/04-engineering-and-workflow/ponytail-help) | Bundled | Quick reference for ponytail levels, skills and commands. One-shot display. Use for /ponytail-help, "ponytail help", "how do I use ponytail". |
| [`ponytail-review`](./skills/04-engineering-and-workflow/ponytail-review) | Bundled | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. Reads the connected... |
| [`ponytail-task-to-pr`](./skills/04-engineering-and-workflow/ponytail-task-to-pr) | Bundled | Turns a task into a GitHub PR, then reviews and fixes it until nothing is left: worktree, branch, code, tests, PR, and up to 10 review rounds, each with a fresh ponytail-review... |
| [`receiving-code-review`](./skills/04-engineering-and-workflow/receiving-code-review) | Bundled | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verific... |
| [`release`](./skills/04-engineering-and-workflow/release) | Bundled | Fully automate a release with version-bump and childhood. |
| [`request-progress`](./skills/04-engineering-and-workflow/request-progress) | Bundled | Group recent conversations into overall requests, review each one's progress from memory, sort each into one of the owner's focus areas and group each area's requests into sub f... |
| [`requesting-code-review`](./skills/04-engineering-and-workflow/requesting-code-review) | Bundled | Use when completing tasks, implementing major features, or before merging to verify work meets requirements |
| [`screenpipe`](./skills/04-engineering-and-workflow/screenpipe) | Bundled | Search screen and audio history recorded by Screenpipe and optionally save selected context into claude-mem. Use when the user asks to recall desktop activity, a meeting, or som... |
| [`set-mode`](./skills/04-engineering-and-workflow/set-mode) | Bundled | Set the claude-mem observation mode for one project only, by writing its .claude-mem.json. Use when asked to "set mode", "change mode for this project", "use gstack mode", "Gary... |
| [`shipping-and-launch`](./skills/04-engineering-and-workflow/shipping-and-launch) | Bundled | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when you need a pre-launch checklist, whe... |
| [`skill-distill`](./skills/04-engineering-and-workflow/skill-distill) | Bundled | Turn a good coding-agent session (Claude Code, Codex, omp) into a skill that lets a chosen open-weight model in a chosen harness reproduce the same task, by looping: write the s... |
| [`smart-explore`](./skills/04-engineering-and-workflow/smart-explore) | Bundled | Token-optimized structural code search using tree-sitter AST parsing. Use instead of reading full files when you need to understand code structure, find functions, or explore a... |
| [`source-driven-development`](./skills/04-engineering-and-workflow/source-driven-development) | Bundled | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or when you want autho... |
| [`spec-driven-development`](./skills/04-engineering-and-workflow/spec-driven-development) | Bundled | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requirements document wi... |
| [`standup`](./skills/04-engineering-and-workflow/standup) | Bundled | Facilitate a read-only standup across git worktrees, branches, or PRs to compare changes and produce one consolidation plan. |
| [`subagent-driven-development`](./skills/04-engineering-and-workflow/subagent-driven-development) | Bundled | Use when executing implementation plans with independent tasks in the current session |
| [`systematic-debugging`](./skills/04-engineering-and-workflow/systematic-debugging) | Bundled | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](./skills/04-engineering-and-workflow/test-driven-development) | Bundled | Use when implementing any feature or bugfix, before writing implementation code |
| [`timeline-report`](./skills/04-engineering-and-workflow/timeline-report) | Bundled | Generate a "Journey Into [Project]" narrative report analyzing a project's entire development history from claude-mem's timeline. Use when asked for a timeline report, project h... |
| [`using-agent-skills`](./skills/04-engineering-and-workflow/using-agent-skills) | Bundled | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. This is the meta-skill... |
| [`using-git-worktrees`](./skills/04-engineering-and-workflow/using-git-worktrees) | Bundled | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or gi... |
| [`using-superpowers`](./skills/04-engineering-and-workflow/using-superpowers) | Bundled | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions |
| [`verification-before-completion`](./skills/04-engineering-and-workflow/verification-before-completion) | Bundled | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any s... |
| [`version-bump`](./skills/04-engineering-and-workflow/version-bump) | Bundled | Maintainer release workflow for the thedotmack/claude-mem repository only. Handles version increments across package.json, marketplace.json, plugin.json manifests, build verific... |
| [`weekly-digests`](./skills/04-engineering-and-workflow/weekly-digests) | Bundled | Generate a serial week-by-week narrative digest of a project's full claude-mem timeline. Splits the timeline into per-ISO-week files, then runs one consecutive subagent per week... |
| [`what-the`](./skills/04-engineering-and-workflow/what-the) | Bundled | What the? Use when the user wants a plain-English breakdown of something technical — the who, what, where, why, and when. |
| [`writing-plans`](./skills/04-engineering-and-workflow/writing-plans) | Bundled | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`writing-skills`](./skills/04-engineering-and-workflow/writing-skills) | Bundled | Use when creating new skills, editing existing skills, or verifying skills work before deployment |

</details>

<details>
<summary><strong>05. SEO, Content & Marketing (13 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`ai-prompt-research`](./skills/05-seo-and-marketing/ai-prompt-research) | Bundled | Find the questions people ask about a market, how ChatGPT answers them, and which sites get cited in the answers. Use when the user asks what people ask AI about their niche, wa... |
| [`ai-visibility-audit`](./skills/05-seo-and-marketing/ai-visibility-audit) | Bundled | Audit how a brand shows up in AI answers about its market and deliver a short report on the few changes most likely to get it mentioned or cited, such as a third-party page to g... |
| [`competitive-landscape`](./skills/05-seo-and-marketing/competitive-landscape) | Bundled | Map SEO market leaders, winning content themes, keyword coverage, backlinks, and strategic gaps. |
| [`competitor-analysis`](./skills/05-seo-and-marketing/competitor-analysis) | Bundled | Analyze one competitor's organic footprint, ranking keywords, content themes, backlinks, and gaps. |
| [`keyword-clustering`](./skills/05-seo-and-marketing/keyword-clustering) | Bundled | Cluster keywords by intent and map them to existing or proposed pages. |
| [`keyword-research`](./skills/05-seo-and-marketing/keyword-research) | Bundled | Discover keyword opportunities, evaluate metrics and SERPs, and save/tag promising terms. |
| [`link-prospecting`](./skills/05-seo-and-marketing/link-prospecting) | Bundled | Find link prospects, discover contact paths, and draft outreach from SERPs and backlink signals. |
| [`local-seo`](./skills/05-seo-and-marketing/local-seo) | Bundled | Audit a Google Business Profile, compare it to local competitors, and map Maps visibility around a location. |
| [`seo-audit`](./skills/05-seo-and-marketing/seo-audit) | Bundled | Audit a website, investigate its real search opportunities, and deliver a short data-backed report on the few changes most likely to grow organic traffic that converts. |
| [`seo-coach`](./skills/05-seo-and-marketing/seo-coach) | Bundled | Enter a friendly OpenSEO coach mode that explains workflows, recommends next steps, and helps users use agents, web search, scraping, and MCP data effectively. |
| [`seo-project-setup`](./skills/05-seo-and-marketing/seo-project-setup) | Bundled | Populate a project's shared OpenSEO context — site scope, goals, positioning, competitors, key pages, and preferences — plus MCP checks and Search Console intake. |
| [`seo-report`](./skills/05-seo-and-marketing/seo-report) | Bundled | Write and save an OpenSEO report as one self-contained HTML page. Use when a skill has finished its research, and whenever the user asks for a report, check-in, or summary, or n... |
| [`setup-openseo`](./skills/05-seo-and-marketing/setup-openseo) | Bundled | Set up OpenSEO in the current AI agent. Use when a user pastes the OpenSEO installation prompt or asks to connect its plugin, MCP, and skills. |

</details>

<details>
<summary><strong>06. Security & Auditing (9 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`attack-surface-analysis`](./skills/06-security-and-auditing/attack-surface-analysis) | Bundled | Attack surface analysis: a long audit in three stages (default attack surface reduction, early reachability audit, configuration interaction audit) that ends in reports and patc... |
| [`ci-review`](./skills/06-security-and-auditing/ci-review) | Bundled | The scan that the plugin's GitHub Action runs. |
| [`claude-security`](./skills/06-security-and-auditing/claude-security) | Bundled | Claude Security: scan the codebase (the whole repository or a scoped part of it), scan changes (this branch's or a pull request's diff, or one commit), triage existing findings... |
| [`hosted`](./skills/06-security-and-auditing/hosted) | Bundled | Hosted Claude Security: list what it has open for this repository, show one of its findings from a link or an ID (also to fix it), check on a project, or say how to add this rep... |
| [`install-cli`](./skills/06-security-and-auditing/install-cli) | Bundled | Write the claude-security command to ~/.local/bin, to run a scan by name from your shell. |
| [`security-and-hardening`](./skills/06-security-and-auditing/security-and-hardening) | Bundled | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or external integrations, o... |
| [`skill-inspector`](./skills/06-security-and-auditing/skill-inspector) | Bundled | Review AI agent skills before installation using NVIDIA SkillSpector and source-aware semantic review. Use when asked whether a skill or downloaded skill folder is safe, trustwo... |
| [`threat-model`](./skills/06-security-and-auditing/threat-model) | Bundled | Claude Security plugin: create or update a repository's threat model, or check the findings of a report that this plugin wrote against how the system is deployed. |
| [`vibesec`](./skills/06-security-and-auditing/vibesec) | Bundled | Bug-hunter secure coding rules and audit workflow for web applications. Use when writing, modifying, or reviewing web code that handles authentication, authorization, webhooks,... |

</details>

<details>
<summary><strong>07. Google Workspace (`gws`) (95 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`gws-admin-reports`](./skills/07-google-workspace/gws-admin-reports) | Bundled | Google Workspace Admin SDK: Audit logs and usage reports. |
| [`gws-calendar`](./skills/07-google-workspace/gws-calendar) | Bundled | Google Calendar: Manage calendars and events. |
| [`gws-calendar-agenda`](./skills/07-google-workspace/gws-calendar-agenda) | Bundled | Google Calendar: Show upcoming events across all calendars. |
| [`gws-calendar-insert`](./skills/07-google-workspace/gws-calendar-insert) | Bundled | Google Calendar: Create a new event. |
| [`gws-chat`](./skills/07-google-workspace/gws-chat) | Bundled | Google Chat: Manage Chat spaces and messages. |
| [`gws-chat-send`](./skills/07-google-workspace/gws-chat-send) | Bundled | Google Chat: Send a message to a space. |
| [`gws-classroom`](./skills/07-google-workspace/gws-classroom) | Bundled | Google Classroom: Manage classes, rosters, and coursework. |
| [`gws-docs`](./skills/07-google-workspace/gws-docs) | Bundled | Read and write Google Docs. |
| [`gws-docs-write`](./skills/07-google-workspace/gws-docs-write) | Bundled | Google Docs: Append text to a document. |
| [`gws-drive`](./skills/07-google-workspace/gws-drive) | Bundled | Google Drive: Manage files, folders, and shared drives. |
| [`gws-drive-upload`](./skills/07-google-workspace/gws-drive-upload) | Bundled | Google Drive: Upload a file with automatic metadata. |
| [`gws-events`](./skills/07-google-workspace/gws-events) | Bundled | Subscribe to Google Workspace events. |
| [`gws-events-renew`](./skills/07-google-workspace/gws-events-renew) | Bundled | Google Workspace Events: Renew/reactivate Workspace Events subscriptions. |
| [`gws-events-subscribe`](./skills/07-google-workspace/gws-events-subscribe) | Bundled | Google Workspace Events: Subscribe to Workspace events and stream them as NDJSON. |
| [`gws-forms`](./skills/07-google-workspace/gws-forms) | Bundled | Read and write Google Forms. |
| [`gws-gmail`](./skills/07-google-workspace/gws-gmail) | Bundled | Gmail: Send, read, and manage email. |
| [`gws-gmail-forward`](./skills/07-google-workspace/gws-gmail-forward) | Bundled | Gmail: Forward a message to new recipients. |
| [`gws-gmail-read`](./skills/07-google-workspace/gws-gmail-read) | Bundled | Gmail: Read a message and extract its body or headers. |
| [`gws-gmail-reply`](./skills/07-google-workspace/gws-gmail-reply) | Bundled | Gmail: Reply to a message (handles threading automatically). |
| [`gws-gmail-reply-all`](./skills/07-google-workspace/gws-gmail-reply-all) | Bundled | Gmail: Reply-all to a message (handles threading automatically). |
| [`gws-gmail-send`](./skills/07-google-workspace/gws-gmail-send) | Bundled | Gmail: Send an email. |
| [`gws-gmail-triage`](./skills/07-google-workspace/gws-gmail-triage) | Bundled | Gmail: Show unread inbox summary (sender, subject, date). |
| [`gws-gmail-watch`](./skills/07-google-workspace/gws-gmail-watch) | Bundled | Gmail: Watch for new emails and stream them as NDJSON. |
| [`gws-keep`](./skills/07-google-workspace/gws-keep) | Bundled | Manage Google Keep notes. |
| [`gws-meet`](./skills/07-google-workspace/gws-meet) | Bundled | Manage Google Meet conferences. |
| [`gws-modelarmor`](./skills/07-google-workspace/gws-modelarmor) | Bundled | Google Model Armor: Filter user-generated content for safety. |
| [`gws-modelarmor-create-template`](./skills/07-google-workspace/gws-modelarmor-create-template) | Bundled | Google Model Armor: Create a new Model Armor template. |
| [`gws-modelarmor-sanitize-prompt`](./skills/07-google-workspace/gws-modelarmor-sanitize-prompt) | Bundled | Google Model Armor: Sanitize a user prompt through a Model Armor template. |
| [`gws-modelarmor-sanitize-response`](./skills/07-google-workspace/gws-modelarmor-sanitize-response) | Bundled | Google Model Armor: Sanitize a model response through a Model Armor template. |
| [`gws-people`](./skills/07-google-workspace/gws-people) | Bundled | Google People: Manage contacts and profiles. |
| [`gws-script`](./skills/07-google-workspace/gws-script) | Bundled | Manage Google Apps Script projects. |
| [`gws-script-push`](./skills/07-google-workspace/gws-script-push) | Bundled | Google Apps Script: Upload local files to an Apps Script project. |
| [`gws-shared`](./skills/07-google-workspace/gws-shared) | Bundled | gws CLI: Shared patterns for authentication, global flags, and output formatting. |
| [`gws-sheets`](./skills/07-google-workspace/gws-sheets) | Bundled | Google Sheets: Read and write spreadsheets. |
| [`gws-sheets-append`](./skills/07-google-workspace/gws-sheets-append) | Bundled | Google Sheets: Append a row to a spreadsheet. |
| [`gws-sheets-read`](./skills/07-google-workspace/gws-sheets-read) | Bundled | Google Sheets: Read values from a spreadsheet. |
| [`gws-slides`](./skills/07-google-workspace/gws-slides) | Bundled | Google Slides: Read and write presentations. |
| [`gws-tasks`](./skills/07-google-workspace/gws-tasks) | Bundled | Google Tasks: Manage task lists and tasks. |
| [`gws-workflow`](./skills/07-google-workspace/gws-workflow) | Bundled | Google Workflow: Cross-service productivity workflows. |
| [`gws-workflow-email-to-task`](./skills/07-google-workspace/gws-workflow-email-to-task) | Bundled | Google Workflow: Convert a Gmail message into a Google Tasks entry. |
| [`gws-workflow-file-announce`](./skills/07-google-workspace/gws-workflow-file-announce) | Bundled | Google Workflow: Announce a Drive file in a Chat space. |
| [`gws-workflow-meeting-prep`](./skills/07-google-workspace/gws-workflow-meeting-prep) | Bundled | Google Workflow: Prepare for your next meeting: agenda, attendees, and linked docs. |
| [`gws-workflow-standup-report`](./skills/07-google-workspace/gws-workflow-standup-report) | Bundled | Google Workflow: Today's meetings + open tasks as a standup summary. |
| [`gws-workflow-weekly-digest`](./skills/07-google-workspace/gws-workflow-weekly-digest) | Bundled | Google Workflow: Weekly summary: this week's meetings + unread email count. |
| [`persona-content-creator`](./skills/07-google-workspace/persona-content-creator) | Bundled | Create, organize, and distribute content across Workspace. |
| [`persona-customer-support`](./skills/07-google-workspace/persona-customer-support) | Bundled | Manage customer support — track tickets, respond, escalate issues. |
| [`persona-event-coordinator`](./skills/07-google-workspace/persona-event-coordinator) | Bundled | Plan and manage events — scheduling, invitations, and logistics. |
| [`persona-exec-assistant`](./skills/07-google-workspace/persona-exec-assistant) | Bundled | Manage an executive's schedule, inbox, and communications. |
| [`persona-hr-coordinator`](./skills/07-google-workspace/persona-hr-coordinator) | Bundled | Handle HR workflows — onboarding, announcements, and employee comms. |
| [`persona-it-admin`](./skills/07-google-workspace/persona-it-admin) | Bundled | Administer IT — monitor security and configure Workspace. |
| [`persona-project-manager`](./skills/07-google-workspace/persona-project-manager) | Bundled | Coordinate projects — track tasks, schedule meetings, and share docs. |
| [`persona-researcher`](./skills/07-google-workspace/persona-researcher) | Bundled | Organize research — manage references, notes, and collaboration. |
| [`persona-sales-ops`](./skills/07-google-workspace/persona-sales-ops) | Bundled | Manage sales workflows — track deals, schedule calls, client comms. |
| [`persona-team-lead`](./skills/07-google-workspace/persona-team-lead) | Bundled | Lead a team — run standups, coordinate tasks, and communicate. |
| [`recipe-backup-sheet-as-csv`](./skills/07-google-workspace/recipe-backup-sheet-as-csv) | Bundled | Export a Google Sheets spreadsheet as a CSV file for local backup or processing. |
| [`recipe-batch-invite-to-event`](./skills/07-google-workspace/recipe-batch-invite-to-event) | Bundled | Add a list of attendees to an existing Google Calendar event and send notifications. |
| [`recipe-block-focus-time`](./skills/07-google-workspace/recipe-block-focus-time) | Bundled | Create recurring focus time blocks on Google Calendar to protect deep work hours. |
| [`recipe-bulk-download-folder`](./skills/07-google-workspace/recipe-bulk-download-folder) | Bundled | List and download all files from a Google Drive folder. |
| [`recipe-collect-form-responses`](./skills/07-google-workspace/recipe-collect-form-responses) | Bundled | Retrieve and review responses from a Google Form. |
| [`recipe-compare-sheet-tabs`](./skills/07-google-workspace/recipe-compare-sheet-tabs) | Bundled | Read data from two tabs in a Google Sheet to compare and identify differences. |
| [`recipe-copy-sheet-for-new-month`](./skills/07-google-workspace/recipe-copy-sheet-for-new-month) | Bundled | Duplicate a Google Sheets template tab for a new month of tracking. |
| [`recipe-create-classroom-course`](./skills/07-google-workspace/recipe-create-classroom-course) | Bundled | Create a Google Classroom course and invite students. |
| [`recipe-create-doc-from-template`](./skills/07-google-workspace/recipe-create-doc-from-template) | Bundled | Copy a Google Docs template, fill in content, and share with collaborators. |
| [`recipe-create-events-from-sheet`](./skills/07-google-workspace/recipe-create-events-from-sheet) | Bundled | Read event data from a Google Sheets spreadsheet and create Google Calendar entries for each row. |
| [`recipe-create-expense-tracker`](./skills/07-google-workspace/recipe-create-expense-tracker) | Bundled | Set up a Google Sheets spreadsheet for tracking expenses with headers and initial entries. |
| [`recipe-create-feedback-form`](./skills/07-google-workspace/recipe-create-feedback-form) | Bundled | Create a Google Form for feedback and share it via Gmail. |
| [`recipe-create-gmail-filter`](./skills/07-google-workspace/recipe-create-gmail-filter) | Bundled | Create a Gmail filter to automatically label, star, or categorize incoming messages. |
| [`recipe-create-meet-space`](./skills/07-google-workspace/recipe-create-meet-space) | Bundled | Create a Google Meet meeting space and share the join link. |
| [`recipe-create-presentation`](./skills/07-google-workspace/recipe-create-presentation) | Bundled | Create a new Google Slides presentation and add initial slides. |
| [`recipe-create-shared-drive`](./skills/07-google-workspace/recipe-create-shared-drive) | Bundled | Create a Google Shared Drive and add members with appropriate roles. |
| [`recipe-create-task-list`](./skills/07-google-workspace/recipe-create-task-list) | Bundled | Set up a new Google Tasks list with initial tasks. |
| [`recipe-create-vacation-responder`](./skills/07-google-workspace/recipe-create-vacation-responder) | Bundled | Enable a Gmail out-of-office auto-reply with a custom message and date range. |
| [`recipe-draft-email-from-doc`](./skills/07-google-workspace/recipe-draft-email-from-doc) | Bundled | Read content from a Google Doc and use it as the body of a Gmail message. |
| [`recipe-email-drive-link`](./skills/07-google-workspace/recipe-email-drive-link) | Bundled | Share a Google Drive file and email the link with a message to recipients. |
| [`recipe-find-free-time`](./skills/07-google-workspace/recipe-find-free-time) | Bundled | Query Google Calendar free/busy status for multiple users to find a meeting slot. |
| [`recipe-find-large-files`](./skills/07-google-workspace/recipe-find-large-files) | Bundled | Identify large Google Drive files consuming storage quota. |
| [`recipe-forward-labeled-emails`](./skills/07-google-workspace/recipe-forward-labeled-emails) | Bundled | Find Gmail messages with a specific label and forward them to another address. |
| [`recipe-generate-report-from-sheet`](./skills/07-google-workspace/recipe-generate-report-from-sheet) | Bundled | Read data from a Google Sheet and create a formatted Google Docs report. |
| [`recipe-label-and-archive-emails`](./skills/07-google-workspace/recipe-label-and-archive-emails) | Bundled | Apply Gmail labels to matching messages and archive them to keep your inbox clean. |
| [`recipe-log-deal-update`](./skills/07-google-workspace/recipe-log-deal-update) | Bundled | Append a deal status update to a Google Sheets sales tracking spreadsheet. |
| [`recipe-organize-drive-folder`](./skills/07-google-workspace/recipe-organize-drive-folder) | Bundled | Create a Google Drive folder structure and move files into the right locations. |
| [`recipe-plan-weekly-schedule`](./skills/07-google-workspace/recipe-plan-weekly-schedule) | Bundled | Review your Google Calendar week, identify gaps, and add events to fill them. |
| [`recipe-post-mortem-setup`](./skills/07-google-workspace/recipe-post-mortem-setup) | Bundled | Create a Google Docs post-mortem, schedule a Google Calendar review, and notify via Chat. |
| [`recipe-reschedule-meeting`](./skills/07-google-workspace/recipe-reschedule-meeting) | Bundled | Move a Google Calendar event to a new time and automatically notify all attendees. |
| [`recipe-review-meet-participants`](./skills/07-google-workspace/recipe-review-meet-participants) | Bundled | Review who attended a Google Meet conference and for how long. |
| [`recipe-review-overdue-tasks`](./skills/07-google-workspace/recipe-review-overdue-tasks) | Bundled | Find Google Tasks that are past due and need attention. |
| [`recipe-save-email-attachments`](./skills/07-google-workspace/recipe-save-email-attachments) | Bundled | Find Gmail messages with attachments and save them to a Google Drive folder. |
| [`recipe-save-email-to-doc`](./skills/07-google-workspace/recipe-save-email-to-doc) | Bundled | Save a Gmail message body into a Google Doc for archival or reference. |
| [`recipe-schedule-recurring-event`](./skills/07-google-workspace/recipe-schedule-recurring-event) | Bundled | Create a recurring Google Calendar event with attendees. |
| [`recipe-send-team-announcement`](./skills/07-google-workspace/recipe-send-team-announcement) | Bundled | Send a team announcement via both Gmail and a Google Chat space. |
| [`recipe-share-doc-and-notify`](./skills/07-google-workspace/recipe-share-doc-and-notify) | Bundled | Share a Google Docs document with edit access and email collaborators the link. |
| [`recipe-share-event-materials`](./skills/07-google-workspace/recipe-share-event-materials) | Bundled | Share Google Drive files with all attendees of a Google Calendar event. |
| [`recipe-share-folder-with-team`](./skills/07-google-workspace/recipe-share-folder-with-team) | Bundled | Share a Google Drive folder and all its contents with a list of collaborators. |
| [`recipe-sync-contacts-to-sheet`](./skills/07-google-workspace/recipe-sync-contacts-to-sheet) | Bundled | Export Google Contacts directory to a Google Sheets spreadsheet. |
| [`recipe-watch-drive-changes`](./skills/07-google-workspace/recipe-watch-drive-changes) | Bundled | Subscribe to change notifications on a Google Drive file or folder. |

</details>

<details>
<summary><strong>08. Research, Scraping & Data (7 skills)</strong></summary>

| Skill | Mode | Description |
|---|---|---|
| [`agent-reach`](./skills/08-research-and-data/agent-reach) | Bundled | 只读读取各平台内容：搜索、读帖、看评论、取字幕、查行情和职位。 Use when 用户提到或贴出链接：小红书/xiaohongshu、B站/bilibili、Twitter/X、Reddit、 YouTube（字幕、转录）、GitHub、V2EX、雪球/股票行情、LinkedIn/Boss直聘 职位、 Instagram、Facebook、小宇宙播客；... |
| [`aweshell-cli`](./skills/08-research-and-data/aweshell-cli) | Bundled | AWESHELL CLI 运维助手 — 内网穿透、文件托管、项目部署 |
| [`book-to-skill`](./skills/08-research-and-data/book-to-skill) | Bundled | Converts books and documents into structured agent skills from local files (PDF, EPUB, DOCX, HTML, Markdown, TXT, RTF, MOBI/AZW) or remote MCP book search (`/book-to-skill searc... |
| [`glasser`](./skills/08-research-and-data/glasser) | Bundled | Use this whenever a task needs external or paid data, or the user mentions Glasser. Always check it before writing a scraper, fetching structured data with a generic web fetch,... |
| [`just-scrape`](./skills/08-research-and-data/just-scrape) | Bundled | Search, scrape, crawl, extract structured data, and monitor web pages via the ScrapeGraph AI CLI. Use when the user asks to search the web, scrape a webpage, grab content from a... |
| [`public-apis`](./skills/08-research-and-data/public-apis) | Bundled | Search and integrate 1,000+ free public APIs across categories (finance, crypto, weather, news, food, books, movies, health, dev tools, geocoding, music, open data, etc.) from t... |
| [`webcmd-browser`](./skills/08-research-and-data/webcmd-browser) | Bundled | Use when a live browser task requires Playwright interaction, authenticated handoff, visible UI verification, or ad-hoc page inspection. |

</details>

---

## 🔐 Security & Hygiene

- **Zero secrets committed:** All API keys and tokens are excluded; [`mcps/mcp.json`](./mcps/mcp.json) uses environment variable placeholders only.
- **Audited with NVIDIA SkillSpector `v2.14.0`:** 0 `REJECT` findings across the entire library. See [`security/SKILL_INSPECTOR_REPORT.md`](./security/SKILL_INSPECTOR_REPORT.md) for `CAUTION` guardrails before executing autonomous scripts.
- **Excluded by policy/hardware:** `Scrapling MCP` (anti-bot bypass), `OmniRoute`, `FreeLLMAPI`, and GPU/desktop-only apps (`HeyGem/Duix.Avatar`, `ComfyUI`, `Handy`).
