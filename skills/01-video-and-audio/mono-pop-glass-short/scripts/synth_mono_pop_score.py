#!/usr/bin/env python3
"""
synth_mono_pop_score.py - Deterministic 3-act Mono Pop // Liquid Glass score + 12-cue
tactile Foley synthesizer (liquid glass pops, shimmers, newsprint slides/rips, plush Fuz Moji
boops, radiating keyword chimes, and deliberate dead-silence drops), mixed with dry voiceover
and loudness-normalized to -14.0 LUFS.

Example cue JSON schema:
{
  "bpm": 118,
  "groove_end": 50.0,
  "silence_drops": [[18.4, 20.1]],
  "energy_windows": [[34.0, 42.0]],
  "climax_chords": [
    {"t": 50.2, "freqs": [261.63, 329.63, 392.00, 493.88, 587.33], "dur": 4.0}
  ],
  "sfx": [
    {"t": 0.12, "kind": "paper_slide", "gain": 0.42, "pan": -0.15},
    {"t": 0.45, "kind": "bubble_pop", "gain": 0.50, "pan": 0.18},
    {"t": 1.10, "kind": "keyword_radiate", "gain": 0.46, "pan": 0.0},
    {"t": 2.30, "kind": "plush_boop", "gain": 0.48, "pan": 0.10}
  ]
}
"""
import argparse
import json
import math
import os
import subprocess
import wave
from typing import Dict, List
import numpy as np

SR = 48000


def sub_pluck(freq: float, dur_s: float = 0.42) -> np.ndarray:
    n = int(SR * dur_s)
    t = np.arange(n, dtype=np.float32) / SR
    env = (1.0 - np.exp(-t / 0.004)) * np.exp(-t / 0.18)
    body = (
        0.78 * np.sin(2 * np.pi * freq * t)
        + 0.18 * np.sin(2 * np.pi * 2.0 * freq * t) * np.exp(-t / 0.08)
        + 0.06 * np.sin(2 * np.pi * 3.0 * freq * t) * np.exp(-t / 0.03)
    )
    click = 0.22 * np.sin(2 * np.pi * (freq * 2.4) * t) * np.exp(-t / 0.009)
    return (body + click) * env


def swiss_tick(rng: np.random.Generator, bright: float = 1.0) -> np.ndarray:
    n = int(SR * 0.038)
    t = np.arange(n, dtype=np.float32) / SR
    noise = rng.standard_normal(n).astype(np.float32)
    hi = noise - np.convolve(noise, np.ones(6, dtype=np.float32) / 6.0, mode="same")
    ping = np.sin(2 * np.pi * (3400.0 * bright) * t) * np.exp(-t / 0.003)
    return (0.45 * hi + 0.55 * ping) * np.exp(-t / 0.007)


def glass_bell(freq: float, dur_s: float = 0.85) -> np.ndarray:
    n = int(SR * dur_s)
    t = np.arange(n, dtype=np.float32) / SR
    sig = (
        0.68 * np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.36)
        + 0.24 * np.sin(2 * np.pi * (freq * 2.756) * t) * np.exp(-t / 0.14)
        + 0.10 * np.sin(2 * np.pi * (freq * 5.404) * t) * np.exp(-t / 0.06)
    )
    return sig * (1.0 - np.exp(-t / 0.003))


def neo_rhodes_chord(freqs: List[float], dur_s: float = 3.8) -> np.ndarray:
    n = int(SR * dur_s)
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, dtype=np.float32)
    env = (1.0 - np.exp(-t / 0.09)) * np.exp(-t / (dur_s * 0.65))
    trem = 1.0 + 0.05 * np.sin(2 * np.pi * 4.2 * t)
    for f in freqs:
        tone = (
            0.74 * np.sin(2 * np.pi * f * t)
            + 0.18 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t / 0.45)
            + 0.08 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t / 0.10)
        )
        out += tone / max(1, len(freqs))
    return out * env * trem


def build_sfx(kind: str, rng: np.random.Generator, opts: Dict) -> np.ndarray:
    if kind == "bubble_pop":
        dur_s = float(opts.get("dur", 0.13))
        f0 = float(opts.get("f0", 340.0))
        f1 = float(opts.get("f1", 1120.0))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        freq = f0 + (f1 - f0) * (1.0 - np.exp(-t / 0.032))
        phase = 2 * np.pi * np.cumsum(freq) / SR
        return np.sin(phase) * (1.0 - np.exp(-t / 0.004)) * np.exp(-t / 0.036)

    if kind == "glass_shimmer":
        dur_s = float(opts.get("dur", 0.72))
        base = float(opts.get("freq", 1046.5))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        sig = np.zeros(n, dtype=np.float32)
        for mult, delay in [(1.0, 0.0), (1.25, 0.045), (1.5, 0.09), (2.0, 0.14)]:
            i0 = int(delay * SR)
            if i0 < n:
                td = t[: n - i0]
                sig[i0:] += 0.35 * np.sin(2 * np.pi * base * mult * td) * (1.0 - np.exp(-td / 0.005)) * np.exp(-td / 0.24)
        return sig

    if kind == "glass_tap":
        n = int(SR * 0.16)
        t = np.arange(n, dtype=np.float32) / SR
        f = float(opts.get("freq", 1980.0))
        return (
            0.70 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.022)
            + 0.32 * np.sin(2 * np.pi * (f * 1.48) * t) * np.exp(-t / 0.011)
        ) * (1.0 - np.exp(-t / 0.0015))

    if kind == "keyword_radiate":
        # Luminous, slightly radiating harmonic sparkle for colorful keyword pop
        dur_s = float(opts.get("dur", 0.65))
        root = float(opts.get("freq", 587.33))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        env = (1.0 - np.exp(-t / 0.012)) * np.exp(-t / 0.26)
        chord = (
            0.40 * np.sin(2 * np.pi * root * t)
            + 0.32 * np.sin(2 * np.pi * root * 1.5 * t)
            + 0.26 * np.sin(2 * np.pi * root * 2.0 * t)
            + 0.18 * np.sin(2 * np.pi * root * 2.5 * t) * np.exp(-t / 0.14)
        )
        return chord * env

    if kind == "paper_slide":
        dur_s = float(opts.get("dur", 0.20))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.standard_normal(n).astype(np.float32)
        lp = np.convolve(noise, np.ones(8, dtype=np.float32) / 8.0, mode="same")
        bp = lp - np.convolve(lp, np.ones(28, dtype=np.float32) / 28.0, mode="same")
        env = (np.sin(np.pi * t / dur_s) ** 1.1) * np.exp(-t / (dur_s * 0.85))
        return bp * env * 1.9

    if kind == "paper_rip":
        dur_s = float(opts.get("dur", 0.26))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.standard_normal(n).astype(np.float32)
        grit = noise * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * (42 + 65 * t / dur_s) * t)))
        hp = grit - np.convolve(grit, np.ones(14, dtype=np.float32) / 14.0, mode="same")
        env = (1.0 - np.exp(-t / 0.008)) * np.exp(-t / 0.11)
        return np.tanh(hp * 1.4) * env * 0.85

    if kind == "plush_boop":
        # Tactile bouncy soft chirp when Fuz Moji pops over a glass rim
        dur_s = float(opts.get("dur", 0.16))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        f = 220.0 + 260.0 * np.sin(np.pi * np.clip(t / 0.08, 0.0, 1.0))
        phase = 2 * np.pi * np.cumsum(f) / SR
        return np.sin(phase) * (1.0 - np.exp(-t / 0.006)) * np.exp(-t / 0.055)

    if kind == "camera_shutter":
        n = int(SR * 0.11)
        t = np.arange(n, dtype=np.float32) / SR
        c1 = np.sin(2 * np.pi * 2400 * t) * np.exp(-t / 0.004)
        shift = int(0.036 * SR)
        c2 = np.zeros(n, dtype=np.float32)
        if shift < n:
            td = t[: n - shift]
            c2[shift:] = 0.75 * np.sin(2 * np.pi * 1750 * td) * np.exp(-td / 0.006)
        snap = rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.009) * 0.35
        return (c1 + c2 + snap) * 0.85

    if kind == "card_snap":
        n = int(SR * 0.09)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.standard_normal(n).astype(np.float32) * np.exp(-t / 0.012)
        thump = np.sin(2 * np.pi * 310 * t) * np.exp(-t / 0.015)
        return (0.55 * noise + 0.55 * thump) * 0.80

    if kind == "ui_tick":
        n = int(SR * 0.04)
        t = np.arange(n, dtype=np.float32) / SR
        return np.sin(2 * np.pi * 2900 * t) * np.exp(-t / 0.0035) * 0.85

    if kind == "whoosh":
        dur_s = float(opts.get("dur", 0.24))
        f0 = float(opts.get("f0", 220))
        f1 = float(opts.get("f1", 1300))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        noise = rng.standard_normal(n).astype(np.float32)
        freq = f0 + (f1 - f0) * (t / dur_s)
        phase = 2 * np.pi * np.cumsum(freq) / SR
        sm = np.convolve(noise, np.ones(16, dtype=np.float32) / 16.0, mode="same")
        return (0.70 * sm + 0.30 * np.sin(phase) * sm) * (np.sin(np.pi * t / dur_s) ** 1.3)

    if kind == "sub_hit":
        dur_s = float(opts.get("dur", 0.32))
        f0 = float(opts.get("f0", 118.0))
        f1 = float(opts.get("f1", 42.0))
        n = int(SR * dur_s)
        t = np.arange(n, dtype=np.float32) / SR
        freq = f1 + (f0 - f1) * np.exp(-t / 0.045)
        phase = 2 * np.pi * np.cumsum(freq) / SR
        return np.sin(phase) * (1.0 - np.exp(-t / 0.003)) * np.exp(-t / 0.13)

    raise ValueError(f"Unknown SFX kind: {kind}")


def add_stereo(bus_l: np.ndarray, bus_r: np.ndarray, t0: float, sig: np.ndarray, gain: float = 1.0, pan: float = 0.0) -> None:
    i0 = int(t0 * SR)
    total = len(bus_l)
    if i0 < 0 or i0 >= total:
        return
    n = min(len(sig), total - i0)
    if n <= 0:
        return
    gl = gain * math.cos((pan + 1.0) * math.pi / 4.0)
    gr = gain * math.sin((pan + 1.0) * math.pi / 4.0)
    bus_l[i0 : i0 + n] += sig[:n] * gl
    bus_r[i0 : i0 + n] += sig[:n] * gr


def in_any_window(t: float, windows: List[List[float]]) -> bool:
    for w0, w1 in windows:
        if w0 <= t <= w1:
            return True
    return False


def main() -> None:
    ap = argparse.ArgumentParser(description="Synthesize 3-act Mono Pop // Liquid Glass score + tactile Foley master")
    ap.add_argument("--voice", required=True, help="48kHz mono dry voiceover WAV")
    ap.add_argument("--cues", required=True, help="JSON cue sheet file")
    ap.add_argument("--output", required=True, help="Final normalized stereo WAV output path")
    ap.add_argument("--duration", type=float, required=True, help="Total duration in seconds")
    ap.add_argument("--voice-cut", type=float, default=None, help="Optional voice cutoff timestamp")
    ap.add_argument("--mp3-preview", default=None, help="Optional compact MP3 output for listening QA")
    args = ap.parse_args()

    with open(args.cues, "r", encoding="utf-8") as fh:
        cfg = json.load(fh)

    total_n = int(SR * args.duration)
    with wave.open(args.voice, "rb") as w:
        if w.getframerate() != SR:
            raise ValueError(f"Voice WAV must be {SR} Hz, got {w.getframerate()} Hz")
        v_raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if w.getnchannels() == 2:
            v_raw = v_raw.reshape(-1, 2).mean(axis=1)

    voice = np.zeros(total_n, dtype=np.float32)
    cut_n = min(total_n, len(v_raw), int(SR * args.voice_cut) if args.voice_cut else total_n)
    voice[:cut_n] = v_raw[:cut_n]
    if args.voice_cut and cut_n > int(SR * 0.025):
        taper = int(SR * 0.020)
        voice[cut_n - taper : cut_n] *= np.linspace(1.0, 0.0, taper, dtype=np.float32)

    rng = np.random.default_rng(int(cfg.get("seed", 2026)))
    bgm_l = np.zeros(total_n, dtype=np.float32)
    bgm_r = np.zeros(total_n, dtype=np.float32)
    sfx_l = np.zeros(total_n, dtype=np.float32)
    sfx_r = np.zeros(total_n, dtype=np.float32)

    bpm = float(cfg.get("bpm", 118.0))
    beat = 60.0 / bpm
    groove_end = float(cfg.get("groove_end", args.duration - 0.5))
    silence_drops = cfg.get("silence_drops", [])
    energy_windows = cfg.get("energy_windows", [])
    bass_a = cfg.get("bass_a", [65.41, 82.41, 98.00, 110.00, 98.00, 82.41, 73.42, 65.41])
    bass_b = cfg.get("bass_b", [65.41, 65.41, 110.00, 123.47, 98.00, 82.41, 98.00, 73.42])

    max_steps = int(math.ceil(groove_end / beat)) + 2
    for step in range(max_steps):
        tb = 0.06 + step * beat
        if tb >= groove_end:
            break
        if in_any_window(tb, silence_drops):
            continue
        is_hi = in_any_window(tb, energy_windows)
        f = bass_b[step % len(bass_b)] if is_hi else bass_a[step % len(bass_a)]
        add_stereo(bgm_l, bgm_r, tb, sub_pluck(f), gain=0.22 if is_hi else 0.18, pan=-0.08)
        if step % 2 == 1 or is_hi:
            add_stereo(bgm_l, bgm_r, tb + beat * 0.5, swiss_tick(rng, 1.0 + 0.12 * (step % 3)), gain=0.055 if is_hi else 0.042, pan=0.22)
        if step % 4 == 0:
            bell_hz = 523.25 if (step // 4) % 2 == 0 else 659.25
            add_stereo(bgm_l, bgm_r, tb, glass_bell(bell_hz), gain=0.050 if is_hi else 0.038, pan=0.24)
        if step % 8 == 0:
            ch = [261.63, 329.63, 392.00, 493.88] if (step // 8) % 2 == 0 else [220.00, 261.63, 329.63, 392.00]
            add_stereo(bgm_l, bgm_r, tb, neo_rhodes_chord(ch, beat * 7.5), gain=0.14, pan=-0.12)

    for chord in cfg.get("climax_chords", []):
        ct = float(chord["t"])
        freqs = [float(x) for x in chord["freqs"]]
        cdur = float(chord.get("dur", 3.8))
        add_stereo(bgm_l, bgm_r, ct, neo_rhodes_chord(freqs, cdur), gain=float(chord.get("gain", 0.22)), pan=0.0)
        for k, f in enumerate(freqs):
            add_stereo(bgm_l, bgm_r, ct + k * 0.18, glass_bell(f * 2.0, 1.0), gain=0.045, pan=-0.28 + k * 0.14)

    for cue in cfg.get("sfx", []):
        sig = build_sfx(cue["kind"], rng, cue)
        add_stereo(sfx_l, sfx_r, float(cue["t"]), sig, gain=float(cue.get("gain", 0.40)), pan=float(cue.get("pan", 0.0)))

    mix_l = voice * float(cfg.get("voice_gain", 0.94)) + bgm_l * float(cfg.get("bgm_gain", 0.46)) + sfx_l * float(cfg.get("sfx_gain", 0.62))
    mix_r = voice * float(cfg.get("voice_gain", 0.94)) + bgm_r * float(cfg.get("bgm_gain", 0.46)) + sfx_r * float(cfg.get("sfx_gain", 0.62))

    tail = int(SR * 0.35)
    if tail < total_n:
        fc = np.linspace(1.0, 0.0, tail, dtype=np.float32)
        mix_l[-tail:] *= fc
        mix_r[-tail:] *= fc

    stereo = np.stack([mix_l, mix_r], axis=1)
    peak = float(np.max(np.abs(stereo))) + 1e-9
    if peak > 0.94:
        stereo *= 0.94 / peak

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    tmp_wav = args.output + ".raw.wav"
    with wave.open(tmp_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16).tobytes())

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", tmp_wav,
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", args.output,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    os.remove(tmp_wav)

    if args.mp3_preview:
        os.makedirs(os.path.dirname(os.path.abspath(args.mp3_preview)), exist_ok=True)
        subprocess.run(
            ["ffmpeg", "-y", "-i", args.output, "-c:a", "libmp3lame", "-b:a", "96k", args.mp3_preview],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    print(f"Synthesized normalized {args.duration:.2f}s stereo master -> {args.output}")


if __name__ == "__main__":
    main()
