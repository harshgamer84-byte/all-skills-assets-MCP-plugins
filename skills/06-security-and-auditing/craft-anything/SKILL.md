---
name: craft-anything
description: Pure-Rust reverse-engineering workbench, CLI, and MCP server (storytold/craft-anything) with 320 tools for studying apps, websites, binaries, Electron/JS bundles, and rebuilding software cleanly.
---

# Craft Anything

Craft Anything (`storytold/craft-anything`) provides 320 reverse-engineering and clean-room reconstruction tools for websites, Electron/JS apps, native binaries, Android/Apple/Java/.NET artifacts, and databases.

## Modes
- **Clean room (default):** Uses only externally visible evidence (screenshots, DOM/layout, visible behavior).
- **Deep mode (`--deep`):** Enables binary/JS/decompiler inspection (and Ghidra if installed) for private analysis.

## Usage
- Desktop app binary installed at `~/.local/bin/craft-anything` (requires desktop GUI/X11/Wayland).
- Headless CLI & MCP server (`craft-anything-cli commands`, `craft-anything-cli mcp`, `craft-anything-cli rebuild <url> "<prompt>"`): build from `https://github.com/storytold/craft-anything` with `cargo build --release -p craft-anything-cli` (requires Rust ≥ 1.97).
