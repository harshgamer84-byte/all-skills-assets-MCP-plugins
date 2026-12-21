---
name: web-and-video-animation-stack
description: Complete 14-library animation toolkit covering video animation (Remotion, Manim, Motion Canvas), website/UI animation (Motion, Anime.js, Lottie, Magic UI MCP, Lume 3D), and 2D/tweening/GIF building blocks (Two.js, Konva, Tween.js, Shifty, Ola, gifenc).
---

# 14-Repo Web & Video Animation Stack

All 14 open-source animation libraries and tools are installed and ready to use:

## 1. Video Animation
- **Remotion Skills** (`remotion-dev/skills`) — 14 `remotion-*` skills installed in `~/.gemini/skills/`.
- **Manim Community** (`ManimCommunity/manim`) — Installed at `~/venvs/manim/bin/manim` (symlinked to `~/.local/bin/manim`) with `manimce-best-practices` & `manim-video` skills. Render scenes with `manim -pqm scene.py SceneName`.
- **Motion Canvas** (`motion-canvas/motion-canvas`) — `@motion-canvas/core` & `@motion-canvas/2d` installed in `~/animation-toolkit`; scaffold new projects with `npm init @motion-canvas@latest`.

## 2. Website & UI Animation
- **Motion** (`motiondivision/motion`) — `npm install motion` (smooth React/DOM spring & scroll animations).
- **Anime.js** (`juliangarnier/anime`) — `npm install animejs` (SVG, CSS, DOM & JS timeline animations).
- **Lottie Web** (`airbnb/lottie-web`) — `npm install lottie-web` (render After Effects JSON/Bodymovin animations).
- **Magic UI** (`magicuidesign/magicui`) — Configured via `@magicuidesign/mcp` (`magicui` in `~/.mcp.json`) for animated React/Tailwind components (`npx shadcn@latest add @magicui/<component>`).
- **Lume** (`lume/lume`) — `npm install lume` (HTML/WebGL 3D web experiences built on Three.js).

## 3. Animation Building Blocks (Pre-installed in `~/animation-toolkit`)
- **Two.js** (`jonobr1/two.js`) — `npm install two.js` (renderer-agnostic 2D SVG/Canvas/WebGL drawing).
- **Konva** (`konvajs/konva`) — `npm install konva` (interactive 2D HTML5 Canvas scenes, drag/drop, hit detection).
- **Tween.js** (`tweenjs/tween.js`) — `npm install @tweenjs/tween.js` (object property interpolation & easing).
- **Shifty** (`jeremyckahn/shifty`) — `npm install shifty` (lightweight zero-dependency JS tweening engine).
- **Ola** (`franciscop/ola`) — `npm install ola` (smooth physics-like reactive value interpolation).
- **gifenc** (`mattdesl/gifenc`) — `npm install gifenc` (fast pure-JS animated GIF encoder for Node.js & browsers).

## Quick Tip
For standalone Node scripts or prototypes, import directly from `~/animation-toolkit/node_modules`, or `npm install <pkg>` inside your target project.
