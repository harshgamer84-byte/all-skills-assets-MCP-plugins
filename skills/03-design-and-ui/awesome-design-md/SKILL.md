---
name: awesome-design-md
description: Access 134 real-world brand design systems (`DESIGN.md` files for Apple, Spotify, Airbnb, Nike, Tesla, Linear, Stripe, Vercel, Notion, Figma, etc.) from VoltAgent/awesome-design-md stored locally under `brands/`. Use whenever the user asks to design or style a page, landing page, or app to match a famous brand's exact colors, typography, spacing, shadows, and visual language.
---

# Awesome Design MD (`VoltAgent/awesome-design-md`)

A local collection of **134 brand `DESIGN.md` files** is stored in `brands/` inside this skill folder.

## How to Use

1. Find the requested brand's `DESIGN.md`:
   ```bash
   find ~/.gemini/skills/awesome-design-md/brands -iname "*apple*" -o -iname "*DESIGN.md" | grep -i "<brand>"
   ```
2. Read the brand's `DESIGN.md` completely (colors, typography scale, spacing tokens, layout rhythm, border radii, elevation/shadows, motion style, and anti-patterns).
3. Copy or apply that `DESIGN.md` directly into the target project and build the UI strictly following its design tokens and layout grammar.
4. Combine with `scroll-craft`, `impeccable`, or `frontend-design` when building Apple-style scroll-driven launch pages or high-craft interfaces.
