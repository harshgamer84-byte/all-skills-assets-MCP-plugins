#!/usr/bin/env python3
"""
qa_mono_pop_short.py - Post-render YouTube Shorts master encode (CRF 21 faststart),
compact 480x854 inline preview MP4, ffprobe stream & loudness audit, and 24-frame (6x4)
decoded QA contact sheet generator for Mono Pop // Liquid Glass Shorts.
"""
import argparse
import json
import os
import subprocess
import sys


def run_capture(cmd):
    return subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Encode Mono Pop // Liquid Glass Shorts master + inline preview + decoded QA sheet")
    ap.add_argument("--input", required=True, help="Raw HyperFrames rendered MP4")
    ap.add_argument("--master-out", required=True, help="Clean CRF 21 1080x1920 faststart MP4")
    ap.add_argument("--inline-out", required=True, help="Compact 480x854 MP4 for inline chat preview")
    ap.add_argument("--sheet-out", required=True, help="Decoded-frame 6x4 QA contact sheet (.jpg)")
    ap.add_argument("--crf", type=int, default=21, help="Master H.264 CRF (default 21)")
    args = ap.parse_args()

    for p in (args.master_out, args.inline_out, args.sheet_out):
        os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", args.input,
            "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            args.master_out,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    subprocess.run(
        [
            "ffmpeg", "-y", "-i", args.master_out,
            "-vf", "scale=480:854",
            "-c:v", "libx264", "-preset", "medium", "-crf", "26",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "112k", "-ar", "48000", "-ac", "2",
            args.inline_out,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    probe = run_capture([
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", args.master_out,
    ])
    meta = json.loads(probe.stdout)
    dur = float(meta["format"]["duration"])
    v_stream = next(s for s in meta["streams"] if s["codec_type"] == "video")
    a_stream = next((s for s in meta["streams"] if s["codec_type"] == "audio"), None)

    fps_sample = max(0.15, 24.0 / max(1.0, dur))
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", args.master_out,
            "-vf", f"fps={fps_sample:.4f},scale=270:-1,tile=6x4",
            "-frames:v", "1", args.sheet_out,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    vol_res = subprocess.run(
        ["ffmpeg", "-i", args.master_out, "-af", "volumedetect", "-f", "null", "/dev/null"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    vol_lines = [ln.strip() for ln in vol_res.stderr.splitlines() if "mean_volume" in ln or "max_volume" in ln]

    report = {
        "master": args.master_out,
        "master_mb": round(os.path.getsize(args.master_out) / (1024 * 1024), 2),
        "inline": args.inline_out,
        "inline_mb": round(os.path.getsize(args.inline_out) / (1024 * 1024), 2),
        "sheet": args.sheet_out,
        "duration_sec": round(dur, 3),
        "resolution": f"{v_stream['width']}x{v_stream['height']}",
        "fps": v_stream.get("r_frame_rate"),
        "has_audio": a_stream is not None,
        "volume": vol_lines,
    }
    print(json.dumps(report, indent=2))
    if v_stream["width"] != 1080 or v_stream["height"] != 1920 or not a_stream:
        sys.exit(1)


if __name__ == "__main__":
    main()
