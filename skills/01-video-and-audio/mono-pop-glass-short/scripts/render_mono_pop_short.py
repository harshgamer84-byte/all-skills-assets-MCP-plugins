#!/usr/bin/env python3
"""
Fast deterministic multi-worker 1080x1920 @ 24fps Canvas -> FFmpeg renderer for Mono Pop // Liquid Glass Shorts.
Works cross-platform (macOS, Linux, Windows) without requiring the HyperFrames CLI.
Spawns N parallel headless Chromium workers against a local HTTP server, renders exact frames,
and muxes with assets/audio/full_master.wav into renders/full_raw.mp4.
"""
import argparse
import base64
from concurrent.futures import ProcessPoolExecutor
import http.server
import os
import shutil
import socketserver
import subprocess
import threading
import time
from playwright.sync_api import sync_playwright


def detect_chrome_executable():
    candidates = [
        os.environ.get("CHROME_EXECUTABLE"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        "/usr/bin/google-chrome",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def render_chunk(args):
    worker_id, port, out_dir, frame_indices, fps, chrome_path = args
    with sync_playwright() as p:
        launch_opts = {
            "headless": True,
            "args": ["--no-sandbox", "--disable-gpu"],
        }
        if chrome_path:
            launch_opts["executable_path"] = chrome_path
        browser = p.chromium.launch(**launch_opts)
        page = browser.new_page(viewport={"width": 1080, "height": 1920})
        page.goto(f"http://127.0.0.1:{port}/index.html", wait_until="networkidle")
        page.evaluate('() => window.__hf.buildReady["mono-pop-glass"]')

        for idx in frame_indices:
            t = idx / float(fps)
            data_url = page.evaluate(f'''() => {{
                window.__monoPopRenderAt({t:.6f});
                return document.getElementById("stage").toDataURL("image/jpeg", 0.95);
            }}''')
            raw = base64.b64decode(data_url.split(",", 1)[1])
            with open(os.path.join(out_dir, f"frame_{idx:05d}.jpg"), "wb") as fh:
                fh.write(raw)
        browser.close()
    return worker_id, len(frame_indices)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj", required=True, help="Path to Mono Pop HyperFrames project directory")
    ap.add_argument("--duration", type=float, required=True, help="Composition duration in seconds")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--out", default=None, help="Output MP4 path (default: <proj>/renders/full_raw.mp4)")
    ap.add_argument("--keep-frames", action="store_true", help="Keep intermediate frame JPEGs")
    args = ap.parse_args()

    proj = os.path.abspath(args.proj)
    os.chdir(proj)
    frames_dir = os.path.join(proj, "renders", "_frames")
    os.makedirs(frames_dir, exist_ok=True)
    total_frames = int(round(args.duration * args.fps))
    chrome_path = detect_chrome_executable()

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass

    class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
        allow_reuse_address = True
        daemon_threads = True

    httpd = ThreadedTCPServer(("127.0.0.1", 0), QuietHandler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    t0 = time.time()
    buckets = [[] for _ in range(args.workers)]
    for i in range(total_frames):
        buckets[i % args.workers].append(i)

    jobs = [(wid, port, frames_dir, buckets[wid], args.fps, chrome_path) for wid in range(args.workers)]
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        for wid, count in ex.map(render_chunk, jobs):
            print(f"Worker {wid} rendered {count} frames ({time.time() - t0:.1f}s)")

    httpd.shutdown()

    raw_mp4 = args.out or os.path.join(proj, "renders", "full_raw.mp4")
    audio_wav = os.path.join(proj, "assets", "audio", "full_master.wav")
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-framerate", str(args.fps),
            "-i", os.path.join(frames_dir, "frame_%05d.jpg"),
            "-i", audio_wav,
            "-c:v", "libx264", "-preset", "fast", "-crf", "16",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            "-shortest",
            raw_mp4,
        ],
        check=True,
    )
    if not args.keep_frames:
        shutil.rmtree(frames_dir, ignore_errors=True)
    print(f"RENDER_COMPLETE: {total_frames} frames -> {raw_mp4} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
