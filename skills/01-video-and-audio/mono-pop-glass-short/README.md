# mono-pop-glass-short (v1)

Reusable Agent Skill for producing **Mono Pop // Liquid Glass** mixed-media 2D/3D vertical YouTube Shorts & Reels (`1080x1920`, `24 fps` hybrid, H.264/AAC MP4) in HyperFrames at `$0` AI video credits.

## Aesthetic DNA

- **2D Newspaper Cutout Layers:** Crisp archival Swiss B&W broadsheet cards, deckled torn edges, halftone portrait clippings, Ben-Day dot fields, and subtle **12 fps stepped paper boil**.
- **3D Tactile Fuz Moji:** Soft, hyper-fluffy 3D plush emoji characters popping *over* the rims of glass cards with live **24 fps voice-RMS squash/stretch** and fur-safe alpha cutouts.
- **Deterministic Apple-Style Liquid Glass:** Real procedural Canvas backdrop refraction (`1.08x` frosted core + `1.22x` curved rim distortion + animated specular glare + floating `1.32x` magnifying crystal glass bubbles) that works identically in headless Chromium without flaky CSS filters.
- **Monochrome + Single Micro-Accent + Radiating Keywords:** Keeps 85%+ of each frame ultra-clean B&W with one restrained accent token, while triggered **Power Keywords** burst into a vibrant animated chromatic gradient with a soft, slightly radiating glow aura.

## What's Inside

- `SKILL.md`: Complete 7-stage workflow, 4-plane Z-architecture (`Z=0` to `Z=3`), fur-safe cutout protocol, and 10 non-negotiable QA rules.
- `references/engine_mono_pop_glass_template.js`: Full 4-plane HyperFrames Canvas engine (`withDepthPlane`, `drawNewsprintCard`, `drawLiquidGlassCard`, `drawGlassBubble`, `drawAnimatedFuzMoji`, `drawRadiantKeyword`, safe-zone Liquid Glass captions, and `"glass_wipe"` transitions).
- `references/palettes.json`: 5 switchable monochrome + single micro-accent + radiating keyword palettes (`swiss_cyan_prism`, `editorial_vermilion`, `acid_citrus_editorial`, `ultraviolet_archive`, `obsidian_glass_night`).
- `references/index_template.html` & `references/hyperframes_template.json`: Ready-to-run HyperFrames project templates.
- `scripts/cutout_sprites.py`: v4 fur-safe sprite extraction (`--vision` macOS / `--fur-matte` cross-platform / `--newsprint-card` B&W portrait cards) with alpha color-unmixing decontamination and split Obsidian/Hot-Magenta `--fur-audit` sheets.
- `scripts/prep_shorts_audio.py`: Silence-tightening, pitch-preserved Shorts tempo, monotonic `words.json`, and 24 fps `voice_rms_24fps.json`.
- `scripts/synth_mono_pop_score.py`: 3-act neo-Rhodes & glass-bell score + 12 tactile Foley SFX (`bubble_pop`, `glass_shimmer`, `keyword_radiate`, `paper_slide`, `paper_rip`, `plush_boop`, etc.) normalized to `-14.0 LUFS`.
- `scripts/render_mono_pop_short.py`: Fast cross-platform multi-worker headless Chromium (`1080x1920 @ 24 fps`) + FFmpeg renderer (no HyperFrames CLI required).
- `scripts/qa_mono_pop_short.py`: `CRF 21` `1080x1920` Shorts master + `480x854` inline preview + `ffprobe` loudness audit + 24-frame decoded QA sheet.

## Produced Sample Short (`examples/`)

- **`The Fake Price Trap`** (*The Economist* Decoy Effect Experiment — MIT Sloan 2008, `49.0s`, `24 fps`, `-14 LUFS` target, `$0` AI video credits):
  - `examples/the_fake_price_trap_preview_480x854.mp4` — Compact playable preview MP4.
  - `examples/the_fake_price_trap_cover.jpg` — `1080x1920` Shorts cover frame.
  - `examples/the_fake_price_trap_contact_sheet.jpg` — 24-frame decoded H.264 QA contact sheet.

