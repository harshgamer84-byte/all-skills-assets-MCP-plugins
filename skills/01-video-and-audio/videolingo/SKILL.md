---
name: videolingo
description: Netflix-level automated AI video translation, semantic subtitle splitting, alignment, and voice-cloned dubbing studio (Huanshere/VideoLingo) — translates videos into any language with burned-in dual subtitles and multi-provider TTS/voice cloning.
---

# VideoLingo — AI Video Translation, Subtitling & Dubbing

Installed workspace: `~/VideoLingo` (upstream: `https://github.com/Huanshere/VideoLingo`, Apache-2.0).

## How to Use
1. Start the local HTTP API or Streamlit web UI from `~/VideoLingo`:
   - Web UI: `cd ~/VideoLingo && .venv/bin/python start.py` (or `.venv/bin/streamlit run st.py`)
   - Headless HTTP API: `cd ~/VideoLingo && .venv/bin/python start.py --api`
2. Configure your OpenAI-compatible LLM API URL/key, ASR backend (`qwen-asr` local CPU/GPU, ElevenLabs, or MAI-Transcribe-2), and TTS/dubbing provider (Edge TTS free, OpenAI, Fish Audio, GPT-SoVITS, F5-TTS, or custom Inworld adapter in `core/tts_backend/custom_tts.py`) in `~/VideoLingo/config.yaml` (never commit keys).
3. Pipeline steps: download/load video → word-level ASR alignment → NLP + LLM semantic subtitle splitting → context-aware translation → optional voice-cloned dubbing + audio ducking → burned-in subtitle render via FFmpeg.
