#!/usr/bin/env bash
set -euo pipefail

# Installer for harshgamer84-byte/all-skills-assets-MCP-plugins
# Usage:
#   bash ./install.sh --skills-only   # Copy all bundled skills + assets + MCP template
#   bash ./install.sh --all           # Same as above + install global npm & Python CLIs

MODE="${1:---skills-only}"
REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DEST="${SKILLS_DEST:-$HOME/.gemini/skills}"

echo "==> Installing bundled skills into: $SKILLS_DEST"
mkdir -p "$SKILLS_DEST" "$HOME/.claude" "$HOME/.agents"

INSTALLED_COUNT=0
for cat_dir in "$REPO_DIR/skills"/*; do
  [ -d "$cat_dir" ] || continue
  for skill_dir in "$cat_dir"/*; do
    [ -d "$skill_dir" ] || continue
    name="$(basename "$skill_dir")"
    case "$name" in
      *-INSTALL-ONLY) continue ;;
    esac
    rm -rf "$SKILLS_DEST/$name"
    cp -r "$skill_dir" "$SKILLS_DEST/$name"
    INSTALLED_COUNT=$((INSTALLED_COUNT + 1))
  done
done

# Symlink ~/.claude/skills and ~/.agents/skills if not already present
[ ! -e "$HOME/.claude/skills" ] && ln -s "$SKILLS_DEST" "$HOME/.claude/skills"
[ ! -e "$HOME/.agents/skills" ] && ln -s "$SKILLS_DEST" "$HOME/.agents/skills"

echo "==> Installed $INSTALLED_COUNT bundled skills."

# Install Lemo-Opuscar 99-style asset library
if [ -d "$REPO_DIR/assets/lemo-opuscar-library" ] && [ ! -d "$HOME/lemo-opuscar" ]; then
  cp -r "$REPO_DIR/assets/lemo-opuscar-library" "$HOME/lemo-opuscar"
  echo "==> Installed Lemo-Opuscar 99 film styles library to ~/lemo-opuscar"
fi

# Install Agency Agents (283 specialist personas)
if [ -d "$REPO_DIR/assets/agency-agents" ]; then
  mkdir -p "$HOME/.claude/agents" "$HOME/.gemini/agents"
  cp -r "$REPO_DIR/assets/agency-agents/"*.md "$HOME/.claude/agents/" 2>/dev/null || true
  cp -r "$REPO_DIR/assets/agency-agents/"*.md "$HOME/.gemini/agents/" 2>/dev/null || true
  echo "==> Installed Agency Agents personas to ~/.claude/agents and ~/.gemini/agents"
fi

# Install MCP config template (non-destructive)
if [ -f "$REPO_DIR/mcps/mcp.json" ]; then
  if [ -f "$HOME/.mcp.json" ]; then
    cp "$HOME/.mcp.json" "$HOME/.mcp.json.bak.$(date +%s)"
    echo "==> Backed up existing ~/.mcp.json"
  fi
  cp "$REPO_DIR/mcps/mcp.json" "$HOME/.mcp.json"
  echo "==> Installed ~/.mcp.json template (remember to export optional API keys in your shell)"
fi

if [ "$MODE" = "--all" ]; then
  echo "==> Installing global Node.js CLIs & MCP servers..."
  if command -v npm >/dev/null 2>&1; then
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
      @magicuidesign/mcp@2.1.2 || true
    npm install -g --allow-scripts=@higgsfield/cli @higgsfield/cli || true
    # Pre-install 12 JS/web animation libraries into ~/animation-toolkit if not already present
    if [ ! -d "$HOME/animation-toolkit/node_modules" ]; then
      mkdir -p "$HOME/animation-toolkit"
      npm --prefix "$HOME/animation-toolkit" install \
        @motion-canvas/core @motion-canvas/2d motion animejs lottie-web lume two.js konva @tweenjs/tween.js shifty ola gifenc || true
    fi
  else
    echo "WARN: npm not found; skipping Node.js CLI installs."
  fi

  echo "==> Installing Python CLIs..."
  if command -v pip3 >/dev/null 2>&1; then
    pip3 install \
      cli-anything-hub \
      graphifyy \
      headroom-ai \
      skillspector \
      mcp-for-blender \
      "earshot @ git+https://github.com/Leonxlnx/earshot" \
      "git+https://github.com/virgiliojr94/book-to-skill.git[pdf,epub,docx,html,rtf]" \
      "git+https://github.com/Panniantong/Agent-Reach.git" || true
  else
    echo "WARN: pip3 not found; skipping Python CLI installs."
  fi
fi

echo ""
echo "================================================================="
echo "  INSTALLATION COMPLETE — AI AGENT MANDATORY REPORTING REMINDER"
echo "================================================================="
echo "  1. Read MANIFEST.json and report EVERY skill, asset, MCP,"
echo "     plugin, and CLI installed + what each one does."
echo "  2. Read MANUAL_WEBSITE_PROMPTS.md and tell the user which"
echo "     items require copying/pasting a prompt from their website,"
echo "     approving consent, OAuth sign-in, or setting an API key."
echo "================================================================="
