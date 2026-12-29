#!/usr/bin/env python3
"""
prep_shorts_audio.py (v4 — Mono Pop // Liquid Glass)
Tightens narration silences, applies pitch-preserved Shorts tempo, extracts monotonic
word-level timestamps into words.json via local whisper-cli (or faster-whisper fallback),
AND exports a 24 fps normalized voice RMS amplitude envelope (voice_rms_24fps.json) for
live reactive Fuz Moji plush bounce and radiating keyword pulse.
"""
import argparse
import glob
import json
import math
import os
import shutil
import subprocess
import wave
from typing import List, Optional
import numpy as np


def find_whisper_model(explicit: Optional[str]) -> Optional[str]:
    if explicit and os.path.isfile(explicit):
        return explicit
    search_roots = [
        os.path.expanduser("~/.cache/hyperframes/whisper/models"),
        os.path.expanduser("~/.cache"),
        os.path.expanduser("~/.flow-mcp"),
        "/opt/homebrew",
        "/usr/local/share",
    ]
    for root in search_roots:
        if not os.path.isdir(root):
            continue
        for match in glob.glob(os.path.join(root, "**", "ggml-small.en.bin"), recursive=True):
            return match
    return None


def tighten_silences(
    raw_wav: str,
    tight_wav: str,
    rms_thresh: float = 0.012,
    max_gap_ms: int = 210,
    keep_edge_ms: int = 65,
) -> float:
    with wave.open(raw_wav, "rb") as w:
        sr = w.getframerate()
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0

    hop = int(sr * 0.010)
    n_frames = len(raw) // hop
    rms = np.array(
        [math.sqrt(float(np.mean(raw[i * hop : (i + 1) * hop] ** 2)) + 1e-12) for i in range(n_frames)]
    )
    is_speech = rms > rms_thresh
    speech_idx = np.where(is_speech)[0]
    if len(speech_idx) == 0:
        raise RuntimeError("No speech detected above RMS threshold.")

    start_f = max(0, int(speech_idx[0]) - 8)
    end_f = min(n_frames, int(speech_idx[-1]) + 15)
    max_gap_f = max(1, max_gap_ms // 10)
    keep_f = max(1, keep_edge_ms // 10)

    segments = []
    cur = start_f
    i = start_f
    while i < end_f:
        if not is_speech[i]:
            j = i
            while j < end_f and not is_speech[j]:
                j += 1
            if (j - i) > max_gap_f:
                keep_left = i + keep_f
                keep_right = j - keep_f
                if keep_left > cur:
                    segments.append((cur * hop, keep_left * hop))
                cur = keep_right
            i = j
        else:
            i += 1
    if end_f > cur:
        segments.append((cur * hop, end_f * hop))

    fade = int(sr * 0.008)
    pieces = []
    for idx, (s0, s1) in enumerate(segments):
        seg = raw[s0:s1].copy()
        if idx > 0 and len(seg) > fade and len(pieces[-1]) > fade:
            ramp = np.linspace(0.0, 1.0, fade, dtype=np.float32)
            prev = pieces[-1]
            prev[-fade:] = prev[-fade:] * (1.0 - ramp) + seg[:fade] * ramp
            pieces.append(seg[fade:])
        else:
            pieces.append(seg)

    tight = np.concatenate(pieces)
    tight_i16 = np.clip(tight * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(tight_wav, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(tight_i16.tobytes())
    return len(tight) / float(sr)


def extract_rms_envelope(wav_path: str, rms_out: str, fps: int = 24, pad_tail_sec: float = 2.5) -> int:
    with wave.open(wav_path, "rb") as w:
        sr = w.getframerate()
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if w.getnchannels() == 2:
            raw = raw.reshape(-1, 2).mean(axis=1)
    dur_s = len(raw) / float(sr) + pad_tail_sec
    total_frames = int(math.ceil(dur_s * fps))
    hop = sr // fps
    vals = []
    for f in range(total_frames):
        i0 = f * hop
        i1 = min(len(raw), i0 + hop)
        if i0 >= len(raw) or i1 <= i0:
            vals.append(0.0)
        else:
            vals.append(float(np.sqrt(np.mean(raw[i0:i1] ** 2))))
    peak = max(vals) if max(vals) > 1e-6 else 1.0
    norm = [round(min(1.0, v / (peak * 0.72)), 4) for v in vals]
    os.makedirs(os.path.dirname(os.path.abspath(rms_out)), exist_ok=True)
    with open(rms_out, "w", encoding="utf-8") as fh:
        json.dump(norm, fh)
    return len(norm)


def repair_monotonic_words(words: List[dict], audio_dur: float) -> List[dict]:
    for i in range(len(words)):
        if i > 0 and words[i]["start"] < words[i - 1]["end"]:
            words[i]["start"] = words[i - 1]["end"]
        if words[i]["end"] <= words[i]["start"]:
            next_s = words[i + 1]["start"] if i + 1 < len(words) else audio_dur
            span = max(0.10, min(0.32, (next_s - words[i]["start"]) * 0.5 if next_s > words[i]["start"] else 0.28))
            words[i]["end"] = round(min(audio_dur, words[i]["start"] + span), 3)
    return words


def parse_whisper_cli_words(whisper_json_path: str, audio_dur: float) -> List[dict]:
    with open(whisper_json_path, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    words = []
    cur_w = ""
    cur_s = 0.0
    cur_e = 0.0
    for seg in data.get("transcription", []):
        for tok in seg.get("tokens", []):
            txt = tok.get("text", "")
            if txt.startswith("[") and txt.endswith("]"):
                continue
            t0 = tok["offsets"]["from"] / 1000.0
            t1 = tok["offsets"]["to"] / 1000.0
            if txt.startswith(" ") or not cur_w:
                if cur_w.strip():
                    words.append({"text": cur_w.strip(), "start": round(cur_s, 3), "end": round(cur_e, 3)})
                cur_w = txt
                cur_s = t0
                cur_e = t1
            else:
                cur_w += txt
                cur_e = max(cur_e, t1)
    if cur_w.strip():
        words.append({"text": cur_w.strip(), "start": round(cur_s, 3), "end": round(cur_e, 3)})
    return repair_monotonic_words(words, audio_dur)


def transcribe_words(wav_16k: str, whisper_prefix: str, model_arg: Optional[str], audio_dur: float) -> List[dict]:
    cli = shutil.which("whisper-cli")
    model_path = find_whisper_model(model_arg)
    if cli and model_path:
        subprocess.run(
            [cli, "-m", model_path, "-f", wav_16k, "-ojf", "-of", whisper_prefix],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return parse_whisper_cli_words(whisper_prefix + ".json", audio_dur)

    # Cross-platform fallback via faster-whisper if installed
    try:
        from faster_whisper import WhisperModel  # type: ignore
        with wave.open(wav_16k, "rb") as wf:
            audio_np = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        model = WhisperModel("small.en", device="cpu", compute_type="int8")
        segs, _ = model.transcribe(audio_np, word_timestamps=True)
        words = []
        for seg in segs:
            for w in seg.words or []:
                if w.word.strip():
                    words.append({"text": w.word.strip(), "start": round(float(w.start), 3), "end": round(float(w.end), 3)})
        return repair_monotonic_words(words, audio_dur)
    except ImportError as exc:
        raise RuntimeError(
            "Neither whisper-cli + ggml-small.en.bin nor faster-whisper was found. "
            "Pass --whisper-model /path/to/ggml-small.en.bin or install faster-whisper."
        ) from exc


def main() -> None:
    ap = argparse.ArgumentParser(description="Tighten Shorts narration, extract words.json & 24fps voice RMS")
    ap.add_argument("--input", required=True, help="Input dry narration audio (.m4a/.wav/.mp3)")
    ap.add_argument("--out-dir", required=True, help="Output directory for processed WAV files")
    ap.add_argument("--words-out", required=True, help="Destination path for monotonic words.json")
    ap.add_argument("--rms-out", default=None, help="Destination for 24fps voice_rms_24fps.json")
    ap.add_argument("--tempo", type=float, default=1.06, help="Pitch-preserved Shorts tempo multiplier (default 1.06)")
    ap.add_argument("--max-gap-ms", type=int, default=210, help="Silences longer than this are tightened (ms)")
    ap.add_argument("--keep-edge-ms", type=int, default=65, help="Natural breath kept on each side of a cut (ms)")
    ap.add_argument("--whisper-model", default=None, help="Optional path to ggml-small.en.bin")
    args = ap.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    os.makedirs(os.path.dirname(os.path.abspath(args.words_out)), exist_ok=True)
    rms_out = args.rms_out or os.path.join(os.path.dirname(os.path.abspath(args.words_out)), "voice_rms_24fps.json")

    raw_wav = os.path.join(args.out_dir, "voice_raw.wav")
    tight_base = os.path.join(args.out_dir, "voice_tight_1x.wav")
    final_wav = os.path.join(args.out_dir, "voice_tight.wav")
    wav_16k = os.path.join(args.out_dir, "voice_16k.wav")
    whisper_prefix = os.path.join(args.out_dir, "whisper_out")

    subprocess.run(
        ["ffmpeg", "-y", "-i", args.input, "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", raw_wav],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    dur_1x = tighten_silences(raw_wav, tight_base, max_gap_ms=args.max_gap_ms, keep_edge_ms=args.keep_edge_ms)

    if abs(args.tempo - 1.0) > 0.005:
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", tight_base,
                "-af", f"atempo={args.tempo:.4f}",
                "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", final_wav,
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    else:
        os.replace(tight_base, final_wav)

    with wave.open(final_wav, "rb") as wf:
        final_dur = wf.getnframes() / float(wf.getframerate())

    subprocess.run(
        ["ffmpeg", "-y", "-i", final_wav, "-ar", "16000", "-ac", "1", wav_16k],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    words = transcribe_words(wav_16k, whisper_prefix, args.whisper_model, final_dur)
    with open(args.words_out, "w", encoding="utf-8") as fh:
        json.dump(words, fh, indent=2)

    rms_count = extract_rms_envelope(final_wav, rms_out, fps=24)

    end_t = words[-1]["end"] if words else 0.0
    print(f"Tightened 1x={dur_1x:.2f}s -> final={final_dur:.2f}s ({args.tempo:.2f}x) -> {final_wav}")
    print(f"Wrote {len(words)} words (ends {end_t:.2f}s) -> {args.words_out}")
    print(f"Wrote {rms_count} 24fps RMS frames -> {rms_out}")


if __name__ == "__main__":
    main()
