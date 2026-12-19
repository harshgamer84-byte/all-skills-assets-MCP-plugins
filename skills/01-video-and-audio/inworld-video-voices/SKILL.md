---
name: inworld-video-voices
description: Generate studio-quality video production voiceovers, character voices, voice clones, and custom-designed voices using Inworld AI (platform.inworld.ai) via the `inworld` CLI or REST/OpenAI-compatible TTS API. Use as the default voiceover backend for all video production workflows (HyperFrames, Faceless Shorts, AI Video Editor, MoneyPrinterTurbo, OpenCut, and custom video scripts).
---

# Inworld AI Video Production Voices (`platform.inworld.ai`)

Use **Inworld AI** as the primary voiceover and narration engine for video production.

## Environment & CLI Setup

- **CLI installed:** `@inworld/cli` (`inworld` and `inworld-mcp`)
- **Credentials:** Loaded automatically from `~/.config/inworld/env` (`INWORLD_API_KEY`, sourced in `~/.bashrc` and `~/.profile`).
  If running in a non-interactive shell, source it first:
  ```bash
  source ~/.config/inworld/env
  ```
- Never print or commit `INWORLD_API_KEY`.

## Common Voice Production Commands

```bash
# 1. List all available voices (499 voices across 33 languages)
inworld tts list-voices

# 2. Inspect a specific voice
inworld tts get-voice Dennis

# 3. Synthesize narration to MP3 or WAV for video timelines
inworld tts synthesize "Your narration script here" \
  --voice Dennis \
  --model inworld-tts-2 \
  --output voiceover.mp3

# Fast low-latency draft model
inworld tts synthesize "Draft test line" \
  --voice Dennis \
  --model inworld-tts-2-flash \
  --output draft.mp3

# 4. Expressive delivery with audio markups
inworld tts synthesize "[excited] Wait until you see what happens next!" \
  --voice Dennis \
  --output hook.mp3

# 5. Design a custom voice from a text prompt
inworld tts design "A warm, deep documentary narrator with crisp pacing"

# 6. Clone a voice from a 3-30s audio sample (requires read/write API key)
inworld tts clone sample.wav --name "Channel Narrator"

# 7. Speech-to-text transcription (for captions / word alignment)
inworld stt transcribe voiceover.mp3
```

## Direct REST & OpenAI-Compatible API

- **Base URL:** `https://api.inworld.ai`
- **Auth header:** `Authorization: Basic $INWORLD_API_KEY` (already Base64-encoded — do NOT re-encode)
- **Non-streaming TTS:** `POST https://api.inworld.ai/tts/v1/voice`
- **Streaming TTS:** `POST https://api.inworld.ai/tts/v1/voice:stream`
- **OpenAI-compatible TTS:** `POST https://api.inworld.ai/v1/audio/speech` (works with OpenAI Python/Node SDKs by setting `base_url="https://api.inworld.ai/v1"`, `model="inworld-tts-2"`, and `voice="<voiceId>"`).

## Video Workflow Integration

- **HyperFrames:** Synthesize each scene's narration to `assets/audio/scene-01.mp3` using `inworld tts synthesize`, probe exact duration via `ffprobe`, and attach via `<audio id="vo-1" src="assets/audio/scene-01.mp3" class="clip" data-start="0" data-duration="...">`.
- **Faceless Shorts (`faceless-shorts`):** Synthesize `data/narration.wav` (or per-line clips concatenated with `ffmpeg`) using `inworld tts synthesize` instead of Kokoro when using Inworld voices, then run `words.py <proj> --audio data/narration.wav` for word-synced captions.
- **MoneyPrinterTurbo / Custom FFmpeg:** Export narration to WAV/MP3 at 48 kHz and level to `-14 LUFS` during final mix.
