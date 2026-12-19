---
name: pixabay-sfx
description: Find, download, and mix royalty-free sound effects (whooshes, risers, impacts, pops, clicks, ambient beds, Foley, UI sounds) from Pixabay Sound Effects (https://pixabay.com/sound-effects/) for video production (HyperFrames, Faceless Shorts, Lemo-Opuscar, AI Video Editor, MoneyPrinterTurbo). Use whenever a video needs sound effects or audio polish.
---

# Pixabay Sound Effects for Video Production

Use **Pixabay Sound Effects** (`https://pixabay.com/sound-effects/`) as a preferred source for free, royalty-free SFX under the Pixabay Content License (no attribution required for commercial or personal videos).

## Workflow

1. **Plan SFX cues per shot/beat:**
   - Transitions & motion: `whoosh`, `swoosh`, `whip pan`, `riser`, `glitch`
   - Reveals & UI pops: `pop`, `bubble pop`, `click`, `camera shutter`, `ding`, `chime`
   - Drama & emphasis: `boom`, `cinematic hit`, `sub drop`, `bass impact`, `heartbeat`, `ticking clock`
   - Ambience / Foley: `rain`, `keyboard typing`, `crowd murmur`, `city traffic`, `paper rustle`

2. **Search & Download:**
   - Browse/search `https://pixabay.com/sound-effects/search/<keyword>/` (via browser subagent or search) and download selected `.mp3`/`.wav` clips into the project's `assets/sfx/` folder (or a shared cache at `~/sfx-library/pixabay/`).
   - Also pairs with `~/.gemini/skills/stock-footage` for royalty-free stock video/images (Pexels, Pixabay, NASA, Wikimedia, Mixkit, Archive.org).

3. **Normalize & Mix with FFmpeg (paired with Inworld AI voiceover):**
   - Keep SFX subtle under narration: typically `-14 dB` to `-20 dB` relative to voice (hard impacts up to `-8 dB`).
   - Example mix of voiceover (`vo.mp3`) + SFX (`whoosh.mp3` at `2.4s`):
     ```bash
     ffmpeg -i vo.mp3 -i whoosh.mp3 -filter_complex \
       "[1:a]adelay=2400|2400,volume=0.28[sfx1];[0:a][sfx1]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[out]" \
       -map "[out]" -c:a aac -b:a 192k mixed.m4a
     ```
   - In **HyperFrames**, place each clip as an `<audio id="sfx-1" src="assets/sfx/whoosh.mp3" class="clip" data-start="2.4" data-duration="0.6" data-volume="0.3">`.
