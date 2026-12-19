---
name: public-apis
description: Search and integrate 1,000+ free public APIs across categories (finance, crypto, weather, news, food, books, movies, health, dev tools, geocoding, music, open data, etc.) from the local public-apis catalog (`references/catalog.md`). Use whenever building a feature or prototype that can leverage a free public API instead of building data collection from scratch.
---

# Public APIs Catalog (`public-apis/public-apis`)

A local copy of the `public-apis/public-apis` directory (1,000+ free public APIs) is stored at `references/catalog.md` inside this skill folder.

## How to Use

1. Search categories or keywords locally (zero tokens spent fetching the repo):
   ```bash
   rg -i "weather|crypto|recipe|movie" ~/.gemini/skills/public-apis/references/catalog.md
   ```
2. List all categories:
   ```bash
   rg "^### " ~/.gemini/skills/public-apis/references/catalog.md
   ```
3. Pick an API with `Auth: No` or `Auth: apiKey`, inspect its official docs, and build the integration directly.
