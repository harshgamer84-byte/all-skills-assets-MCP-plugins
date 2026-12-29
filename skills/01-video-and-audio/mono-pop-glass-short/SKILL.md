---
name: mono-pop-glass-short
description: End-to-end production pipeline for creating viral "Mono Pop // Liquid Glass" mixed-media 2D/3D vertical YouTube Shorts & Reels (9:16, 1080x1920, 24 fps H.264/AAC MP4) in HyperFrames at `$0` AI video credits. Combines razor-clean layered B&W Swiss newspaper cutouts & halftone clippings (12 fps subtle paper boil), tactile 3D fuzzy/plush Fuz Moji characters with fur-safe alpha cutouts and voice-RMS bounce, deterministic Apple-style Liquid Glass refractive cards & floating crystal bubbles, a restrained single micro-accent per episode, and colorful slightly-radiating chromatic Power Keywords. Use whenever the user asks for a Mono Pop Liquid Glass Short, newspaper cutout + glass + Fuz Moji video, mixed-media B&W editorial Short, or mentions "mono-pop-glass-short" or "Mono Pop style".
metadata:
  tags: mono-pop-glass, liquid-glass, newspaper-cutout, fuz-moji, 2d-3d-mixed-media, black-and-white, radiating-keywords, viral-short, hyperframes, 4-plane-diorama, mp4
---

# Mono Pop // Liquid Glass — 2D/3D Mixed-Media Short Pipeline (v1)

Build unmistakable, high-retention vertical YouTube Shorts & Reels (`1080x1920`, `24` fps hybrid, `45-68s`, H.264/AAC MP4) in the **Mono Pop // Liquid Glass** aesthetic inside HyperFrames at `` `$0` `` AI video-generation credits.

## The 3-Material Sensory Clash & Color Discipline

Every frame locks together three unmistakable tactile materials across 2D and 3D space:

1. **Dry / Flat / Crisp (2D):** Clean archival Swiss Black & White newspaper cutout cards, deckled torn paper edges, vintage B&W halftone portrait clippings, Ben-Day dot panels, and bold condensed ink headlines moving with subtle **12 fps paper boil**.
2. **Soft / Warm / Volumetric (3D):** Tactile **3D fuzzy/plush Fuz Moji** characters (snow-white & charcoal micro-fiber wool fur, glossy obsidian 3D eyes, optional matte-black editorial glasses/props) popping physically *in front of* card rims with live **24 fps voice-RMS squash/stretch**.
3. **Cold / Slick / Optical (3D Glass):** Deterministic Apple-style **curved Liquid Glass pills, frosted Swiss UI docks, and floating 3D crystal bubbles** that genuinely refract, bend, and magnify the B&W newspaper columns underneath.
4. **Color & Radiating Keyword Rule:** The base world stays crisp monochrome B&W with **one restrained micro-accent** (`accent`) for thin Swiss rules, live indicator dots, and subtle glass rim caustics. Whenever a **Power Keyword** lands (in monumental scene typography OR safe-zone captions), it ignites into a **vibrant multi-stop chromatic gradient with a refined, slightly radiating soft bloom aura** (`drawRadiantKeyword()`) that pulses gently with the narrator's voice!

---

## True 4-Plane 2D/3D Diorama Architecture

Every beat renders through `withDepthPlane(ctx, cam, depthMul, fn)` across four physical Z-planes:

1. **Plane `Z=0` (`0.28x - 0.35x` Parallax — Archival Paper Stage & Halftone Grids):** Clean archival newsprint ground (`COL.paper`), procedural Ben-Day halftone panels (`drawHalftonePanel`), and heavy Swiss ink grid bars (`drawSwissRule`).
2. **Plane `Z=1` (`0.58x - 0.72x` Parallax — Layered 2D Newspaper Cutout Cards & Headlines):** Overlapping B&W clipping cards (`drawNewsprintCard` with crisp elevation shadows, optional deckled torn edges, B&W halftone portraits, and zero-gibberish procedural editorial columns) plus monumental behind-glass headlines and **colorful radiating Power Keywords** (`drawRadiantKeyword`).
3. **Plane `Z=2` (`1.00x` Parallax — Curved Liquid Glass Cards + 3D Pop-Out Fuz Moji Cast):** Floating refractive Liquid Glass UI cards (`drawLiquidGlassCard` sampling the live underlying canvas buffer at `1.08x` body / `1.22x` curved rim!) paired with multi-pose animated 3D Fuz Moji sprites (`drawAnimatedFuzMoji`). **Signature move:** anchor the Fuz Moji's plush paws *over* the top curved rim of the Liquid Glass card with a soft contact shadow so 3D depth reads instantly.
4. **Plane `Z=3` (`1.50x - 1.85x` Parallax — Floating 3D Glass Bubbles & Safe-Zone Glass Dock):** Drifting 3D crystal orbs (`drawGlassBubble` at `1.32x` core optical magnification), fixed bottom editorial metadata glass dock (`y = 1715`), and safe-zone frosted Liquid Glass captions (`y = 1450`) where spoken `RADIANT_WORDS` burst into slightly radiating color.

---

## Dependencies

- **`hyperframes` and `hyperframes-cli`**: Required for `check --json`, `snapshot`, and deterministic `24 fps` render.
- **Local tools**: `ffmpeg`, `ffprobe`, `python3` (`numpy`, `pillow`, `scipy`), `whisper-cli` (`ggml-small.en.bin`) OR `faster-whisper`, plus `swift` on macOS for native Apple Vision (`--vision`) cutouts (cross-platform `--fur-matte` works on both Linux and macOS!).
- **Fonts (`assets/fonts/`)**: Copy bold condensed headline, clean Swiss sans, and archival editorial serif TTFs into `$PROJ/assets/fonts/` as `HeadlineCondensedBold.ttf`, `SwissSansBold.ttf`, and `EditorialSerif.ttf` (e.g., macOS `DIN Condensed Bold.ttf` / `HelveticaNeue` / `Georgia`, or Linux `Archivo` / `Inter` / `LiberationSerif`).
- **Zero-credit media**: `image-generator` (Nano Banana / built-in image gen) for 3D plush Fuz Moji pose sheets and B&W archival portrait clippings; `flow_narrate` or local Kokoro TTS for `$0` narration.

---

## 5 Curated Palettes (Monochrome + Single Micro-Accent + Radiating Keywords)

Select one palette per episode from `references/palettes.json` by setting `ACTIVE_PALETTE_ID`:

| Palette ID | Base World (`paper` / `ink`) | Single Micro-Accent | Radiating Keyword Gradient | Best Topic Fit |
| --- | --- | --- | --- | --- |
| `swiss_cyan_prism` *(Default)* | Archival `#F4F2EC` / Ink `#0D0E12` | Electric Cyan `#00B8FF` | Cyan → Indigo → Magenta (`#00D2FF → #5B7CFA → #FF4FD8`) | AI, tech breakdowns, creator economy, viral listicles |
| `editorial_vermilion` | Broadsheet `#F5F0E6` / Ink `#101012` | Signal Vermilion `#FF3B30` | Vermilion → Amber → Gold (`#FF3B30 → #FF8A00 → #FFD426`) | Business scandals, money psychology, exposés |
| `acid_citrus_editorial` | Gallery `#F6F6F2` / Ink `#0B0C0E` | Acid Citrus `#B8E600` | Lime → Mint → Cyan (`#B8FF00 → #00E896 → #00D0FF`) | Productivity, design critiques, modern culture |
| `ultraviolet_archive` | Silver `#EFEFF4` / Ink `#0C0B14` | Electric Violet `#8B5CF6` | Violet → Pink → Sky (`#9333EA → #EC4899 → #38BDF8`) | Future trends, psychology, creative strategy |
| `obsidian_glass_night` *(Dark)* | Obsidian `#0E1015` / Bone `#F4F2EC` | Emerald Mint `#10F5A6` | Mint → Sky → Rose (`#10F5A6 → #38BDF8 → #F472B6`) | Late-night mysteries, luxury tech, deep dives |

---

## 10 Non-Negotiable Rules & Hard-Won Pitfalls

1. **Strict `` `$0` `` AI Video Credit Lock:** Never spend paid video-generation credits unless explicitly asked. Generate static 3D Fuz Moji sprites and B&W editorial portraits, then animate everything deterministically in HyperFrames Canvas.
2. **Cap Image-Generation Concurrency to `3` Parallel Calls Max:** Keep generation waves to 3 calls at a time to avoid transient HTTP `503` errors.
3. **NEVER Dark-Clamp White Fuz Moji Fur — Use `--vision` or `--fur-matte`!** Snow-white and silver plush Fuz Moji characters have wispy semi-transparent hair strands. Naive binary flood-fill or dark edge clamping turns white fur into ugly muddy black halos. Generate Fuz Moji sprites on a **flat contrasting studio backdrop** (e.g., studio chroma green `#00D856` or clean `#FFFFFF` on macOS) and extract with `cutout_sprites.py --vision` (macOS) or `cutout_sprites.py --fur-matte` (Linux/macOS), which performs true alpha color-unmixing decontamination. Always inspect `--fur-audit review/moji_fur_audit.jpg` (50% Obsidian `#111318` / 50% Hot Magenta `#DC2D8C`) before rendering!
4. **Never Rely on CSS `backdrop-filter: url()` for Liquid Glass:** Chromium headless renders frequently misread SVG displacement backdrop filters. Always use the engine's deterministic Canvas offscreen backdrop capture (`drawLiquidGlassCard()` and `drawGlassBubble()`), which guarantees identical, flicker-free optical refraction across every frame and GPU.
5. **Keep 2D Newsprint Body Copy Crisp (Zero AI Gibberish):** Use `drawNewsprintCard({ columns: 2 })` for crisp legible archival newspaper columns and `cutout_sprites.py --newsprint-card` to mount clean B&W halftone portraits — never rely on AI-generated dense paragraph text unless it sits intentionally out-of-focus behind heavy frosted glass.
6. **Master the Fuz Moji Rim-Overlap Pop-Out:** In key beats, draw the Liquid Glass card *first* and anchor the 3D Fuz Moji *directly over its top rim* with `contactShadow` enabled — this single overlap sells the 2D-vs-3D tactile clash instantaneously.
7. **Reserve Radiating Color Strictly for Power Keywords (Max 1–2 Per Beat):** Keep 85%+ of each frame strictly archival B&W + clear glass + micro-accent so that when `drawRadiantKeyword()` or a `RADIANT_WORDS` caption fires, the colorful slightly-radiating bloom hits like an electric visual punch.
8. **Never Trim Stepped Pose Pairs (`--no-trim` default):** Keep original full canvas dimensions across multi-pose Fuz Moji sprite sets (`moji_peek`, `moji_point`, `moji_shock`, `moji_smirk`, `moji_think`, `moji_celebrate`) so `drawAnimatedFuzMoji()` swaps with zero position slip.
9. **Protect Safe Zones (`y = 1450` Captions, `y = 1715` Dock):** Keep Fuz Moji heroes and hero Liquid Glass cards between `y = 260` and `y = 1320` so nothing collides with the frosted Liquid Glass caption pill (`y = 1450`) or YouTube Shorts right-side buttons (`x > 930, y > 1100`).
10. **Mandatory Visual QA Gate Before Delivery:** Run `hyperframes check --json` (`0 errors, 0 warnings`), inspect `24–32` pre-render snapshots across every beat, render `1080x1920 @ 24 fps`, run `scripts/qa_mono_pop_short.py`, and visually verify `review/final_decoded_sheet.jpg` before presenting the final master.

---

## End-to-End 7-Stage Workflow

### Stage 1: Concept, Palette, Fuz Moji Cast & 4-Plane Beat Map
1. Lock the script (`160–220` words for a `48–65s` Short, `3.3–3.6` words/sec), choose a palette ID from `references/palettes.json`, mark `10–14` **Power Keywords** for `RADIANT_WORDS`, and plan `24–34` rapid beats (`~1.6–2.4s` avg).
2. Design `1` canonical 3D plush **Fuz Moji** mascot (e.g., silky snow-white & charcoal spherical wool plush with glossy obsidian eyes, matte-black glasses, and tiny plush paws) and plan `6–10` expressive poses + `4–6` archival B&W editorial portrait/object clippings.

### Stage 2: Tightened Voiceover, `words.json` & 24 fps `voice_rms_24fps.json` (`$0` Credits)
```bash
python3 "$SKILL_DIR/scripts/prep_shorts_audio.py" \
  --input /path/to/narration.m4a \
  --out-dir "$PROJ/assets/audio" \
  --words-out "$PROJ/assets/words.json" \
  --rms-out "$PROJ/assets/voice_rms_24fps.json" \
  --tempo 1.06
```
Inspect `words.json` to fix any proper-noun typos and confirm every Power Keyword matches `RADIANT_WORDS` in `engine.js`.

### Stage 3: Wave-Based Zero-Credit Asset Generation (3 Calls Max per Wave)
- **Fuz Moji Canonical Cast (`1:1` or `2:3`, flat `#00D856` studio green OR `#FFFFFF` on macOS):** Generate 1 canonical hero Fuz Moji first, then image-edit directly from that canonical sprite into `6–10` distinct poses (`peek_over_rim`, `shock_wide_eyes`, `point_up`, `smug_glasses_tilt`, `confused_squint`, `celebrate_jump`) so fur texture and eyes stay 100% identity-locked.
- **Archival B&W Editorial Portraits & Props (`3:4` or `1:1`):** Vintage high-contrast B&W photographic/halftone subjects representing the story's people, products, or historical moments.

### Stage 4: Fur-Safe Cutouts, Newsprint Card Mounting & Split Fur Audit
```bash
# 1a. macOS: Fuz Moji cast -> Apple Vision + fur color unmixing + split Obsidian/Magenta audit
python3 "$SKILL_DIR/scripts/cutout_sprites.py" \
  --batch-dir "$PROJ/assets/raw_moji" \
  --out-dir "$PROJ/assets/cutouts" \
  --vision \
  --verify-sheet "$PROJ/review/moji_obsidian_audit.jpg" \
  --fur-audit "$PROJ/review/moji_fur_audit.jpg"

# 1b. Linux/Cross-Platform: Fuz Moji cast generated on flat chroma green/blue backdrop
python3 "$SKILL_DIR/scripts/cutout_sprites.py" \
  --batch-dir "$PROJ/assets/raw_moji" \
  --out-dir "$PROJ/assets/cutouts" \
  --fur-matte \
  --verify-sheet "$PROJ/review/moji_obsidian_audit.jpg" \
  --fur-audit "$PROJ/review/moji_fur_audit.jpg"

# 2. Raw portraits/photos -> archival B&W deckled Swiss newspaper cutout cards
python3 "$SKILL_DIR/scripts/cutout_sprites.py" \
  --batch-dir "$PROJ/assets/raw_photos" \
  --out-dir "$PROJ/assets/cards" \
  --newsprint-card
```
Inspect `review/moji_fur_audit.jpg` visually — verify silky bright fur edges on the dark obsidian half AND zero holes on the hot-magenta half.

### Stage 5: 3-Act Mono Pop Score & Tactile Foley SFX (`-14.0 LUFS`)
Author `assets/audio/audio_cues.json` (`116–122 BPM` sub-pluck + Swiss ticks + glass bells + neo-Rhodes chords + `1–2` dead-silence twist drops + frame-exact SFX: `bubble_pop`, `glass_shimmer`, `keyword_radiate`, `paper_slide`, `paper_rip`, `plush_boop`, `camera_shutter`):

```bash
python3 "$SKILL_DIR/scripts/synth_mono_pop_score.py" \
  --voice "$PROJ/assets/audio/voice_tight.wav" \
  --cues "$PROJ/assets/audio/audio_cues.json" \
  --output "$PROJ/assets/audio/full_master.wav" \
  --duration 55.0 \
  --mp3-preview "$PROJ/review/full_master_qc.mp3"
```

### Stage 6: Build & Audit the HyperFrames 4-Plane Liquid Glass Engine
1. Copy `references/hyperframes_template.json`, `references/index_template.html`, and `references/engine_mono_pop_glass_template.js` (as `engine.js`) into `$PROJ/`.
2. Populate `IMG_MANIFEST`, `ACTIVE_PALETTE_ID`, `RADIANT_WORDS`, `ACCENT_WORDS`, and your `24–34` rapid `SHOTS` using `withDepthPlane()`, `drawNewsprintCard()`, `drawLiquidGlassCard()`, `drawGlassBubble()`, `drawAnimatedFuzMoji()`, and `drawRadiantKeyword()`.
3. Mix crisp 4-way whip-pans (`transition: "left"|"up"`) with signature expanding refractive **`transition: "glass_wipe"`** transitions at major act changes.
4. Run `hyperframes check --json` (`0 errors, 0 warnings`) and visually inspect `24–32` snapshots across every beat.

### Stage 7: Full Render, Decoded-Frame QA & Delivery
```bash
node "$HF_SCRIPT" render --fps 24 --output "$PROJ/renders/full_raw.mp4"

python3 "$SKILL_DIR/scripts/qa_mono_pop_short.py" \
  --input "$PROJ/renders/full_raw.mp4" \
  --master-out "$PROJ/renders/final_1080x1920.mp4" \
  --inline-out "$PROJ/review/inline_480x854.mp4" \
  --sheet-out "$PROJ/review/final_decoded_sheet.jpg"
```
Inspect `review/final_decoded_sheet.jpg` to confirm crisp refractions, legible radiating keywords, zero caption/Fuz-Moji collisions, and `-14 LUFS` audio before delivering.

---

## Bundled Files

- `references/engine_mono_pop_glass_template.js`: 4-plane 2D/3D HyperFrames Canvas engine with deterministic Apple-style Liquid Glass refraction (`drawLiquidGlassCard`, `drawGlassBubble`), 12 fps stepped newspaper cutout cards (`drawNewsprintCard`, `drawHalftonePanel`), 24 fps voice-RMS Fuz Moji rig (`drawAnimatedFuzMoji`), colorful slightly-radiating Power Keywords (`drawRadiantKeyword`), safe-zone Liquid Glass captions (`y = 1450`), and `"glass_wipe"` + 4-way whip-pan transitions.
- `references/palettes.json`: 5 curated monochrome + single micro-accent + radiating keyword palettes (`swiss_cyan_prism`, `editorial_vermilion`, `acid_citrus_editorial`, `ultraviolet_archive`, `obsidian_glass_night`).
- `references/index_template.html` & `references/hyperframes_template.json`: Ready-to-run HyperFrames composition templates.
- `scripts/cutout_sprites.py`: v4 fur-safe RGBA cutout CLI (`--vision`, `--fur-matte`, `--newsprint-card`, `--chroma-lattice`) with true alpha color-unmixing decontamination and split Obsidian/Hot-Magenta `--fur-audit` contact sheets.
- `scripts/prep_shorts_audio.py`: Silence-tightening, pitch-preserved Shorts tempo, monotonic `words.json` (`whisper-cli` or `faster-whisper`), and 24 fps `voice_rms_24fps.json`.
- `scripts/synth_mono_pop_score.py`: Deterministic 3-act Swiss neo-Rhodes + glass-bell score + 12 tactile Foley SFX + `-14.0 LUFS` master.
- `scripts/qa_mono_pop_short.py`: Post-render `CRF 21` YouTube Shorts encoder, `480x854` inline preview encoder, `ffprobe` loudness/spec audit, and 24-frame decoded QA contact sheet.
