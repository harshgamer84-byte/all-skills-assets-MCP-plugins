#!/usr/bin/env python3
"""
cutout_sprites.py (v4 — Mono Pop // Liquid Glass Edition)
Pixel-locked RGBA cutout toolkit built specifically for tactile 3D fuzzy/plush Fuz Moji
characters, B&W Swiss newspaper cutouts, and filigree graphic props.

Modes:
  1. --vision (RECOMMENDED on macOS for Fuz Moji & characters):
     Uses native macOS Apple Vision VNGenerateForegroundInstanceMaskRequest semantic
     segmentation, preserving soft wispy fur alpha + snow-white fur, glossy eyes, and
     glasses frames without border leaks. Pair with --fur-decontaminate to unmix
     backdrop color from semi-transparent fur strands (never crushes white fur to black!).
  2. --fur-matte (Cross-platform Linux/macOS — BEST for white Fuz Moji on tinted studio bg):
     Samples the image border color automatically (e.g., studio chroma green #00D856,
     sky blue #D8ECFF, or pure white #FFFFFF), extracts soft feathered fur alpha via
     border-connected color distance, and performs true alpha color-unmixing decontamination
     so wispy white fur strands look silky over BOTH light archival paper and dark cards.
  3. --newsprint-card:
     Converts any raw photo/portrait into a crisp high-contrast B&W archival halftone
     newspaper clipping mounted on a subtle deckled archival paper card with transparent outer margin.
  4. --chroma-lattice:
     Global near-white knock-out for zero-white wireframe/grid/ink-only graphics.
  5. Default (flood-fill):
     Border flood-fill white removal for solid foreground props & glass frames.

Audit Sheets:
  --verify-sheet audit.jpg   Full-frame audit grid on steel blue (#386494) or obsidian (#111318)
  --fur-audit fur_audit.jpg  Split-background (50% Obsidian #111318 / 50% Hot Magenta #DC2D8C)
                             zoomed fur-rim & eye audit grid — catches BOTH bright white halos
                             on dark AND leaked internal holes in a single glance!
"""
import argparse
from collections import deque
import glob
import os
import subprocess
import tempfile
from typing import List, Optional, Tuple
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy import ndimage


SWIFT_VISION_SCRIPT = r"""
import Foundation
import Vision
import CoreImage
import AppKit

let args = CommandLine.arguments
if args.count < 3 {
    fputs("Usage: swift vision_cut.swift <src> <dst> [<src2> <dst2> ...]\n", stderr)
    exit(2)
}
let ciContext = CIContext()
var idx = 1
while idx + 1 < args.count {
    let srcURL = URL(fileURLWithPath: args[idx])
    let dstURL = URL(fileURLWithPath: args[idx + 1])
    idx += 2
    guard let ciInput = CIImage(contentsOf: srcURL) else {
        fputs("ERROR reading \(srcURL.path)\n", stderr)
        exit(1)
    }
    let handler = VNImageRequestHandler(ciImage: ciInput, options: [:])
    let req = VNGenerateForegroundInstanceMaskRequest()
    try handler.perform([req])
    guard let obs = req.results?.first else {
        fputs("NO_INSTANCE \(srcURL.path)\n", stderr)
        exit(3)
    }
    let maskBuf = try obs.generateScaledMaskForImage(forInstances: obs.allInstances, from: handler)
    let maskCI = CIImage(cvPixelBuffer: maskBuf)
    let blend = CIFilter(name: "CIBlendWithMask")!
    blend.setValue(ciInput, forKey: kCIInputImageKey)
    blend.setValue(CIImage.empty(), forKey: kCIInputBackgroundImageKey)
    blend.setValue(maskCI, forKey: kCIInputMaskImageKey)
    guard let outCI = blend.outputImage,
          let cg = ciContext.createCGImage(outCI, from: ciInput.extent) else {
        fputs("RENDER_ERROR \(srcURL.path)\n", stderr)
        exit(1)
    }
    let rep = NSBitmapImageRep(cgImage: cg)
    guard let png = rep.representation(using: .png, properties: [:]) else {
        fputs("PNG_ERROR \(dstURL.path)\n", stderr)
        exit(1)
    }
    try FileManager.default.createDirectory(at: dstURL.deletingLastPathComponent(), withIntermediateDirectories: true)
    try png.write(to: dstURL)
}
"""


def parse_seeds(seed_str: str) -> List[Tuple[int, int]]:
    out = []
    if not seed_str:
        return out
    for part in seed_str.split(";"):
        part = part.strip()
        if not part:
            continue
        x_s, y_s = part.split(",")
        out.append((int(x_s.strip()), int(y_s.strip())))
    return out


def sample_border_rgb(arr: np.ndarray) -> np.ndarray:
    border = np.concatenate([
        arr[0, :, :3],
        arr[-1, :, :3],
        arr[:, 0, :3],
        arr[:, -1, :3],
    ], axis=0)
    return np.median(border.astype(np.float32), axis=0)


def decontaminate_fur_edges(arr: np.ndarray, bg_rgb: np.ndarray) -> np.ndarray:
    """
    True alpha color-unmixing + automatic chroma-spill suppression for wispy Fuz Moji fur:
      1. Solves C_fg = (C_obs - (1 - a) * C_bg) / a on semi-transparent fringe pixels.
      2. If backdrop is chroma-green (or chroma-blue), suppresses reflected color spill on
         the outer wispy hair fibers so snow-white/silver plush fur stays pure monochrome!
    """
    out = arr.astype(np.float32)
    alpha = out[:, :, 3] / 255.0
    semi = (alpha > 0.03) & (alpha < 0.98)
    if np.any(semi):
        a_safe = np.maximum(alpha[semi], 0.16)[:, None]
        obs = out[semi, :3]
        unmixed = (obs - (1.0 - a_safe) * bg_rgb[None, :]) / a_safe
        out[semi, :3] = np.clip(unmixed, 0.0, 255.0)

    # Automatic chroma-green despill (crucial for snow-white plush fur on #00D856 studio green!)
    is_green_bg = (bg_rgb[1] > bg_rgb[0] + 45.0) and (bg_rgb[1] > bg_rgb[2] + 45.0)
    if is_green_bg:
        r, g, b = out[:, :, 0], out[:, :, 1], out[:, :, 2]
        rb_max = np.maximum(r, b)
        spill = np.maximum(0.0, g - rb_max)
        # Apply strong despill on visible fur pixels with green bounce
        fg_mask = alpha > 0.01
        out[:, :, 1] = np.where(fg_mask, g - spill * 0.96, g)
        # Slight luminance lift so despilled white fur tips stay bright, never greyed out
        lift = np.where(fg_mask, spill * 0.24, 0.0)
        out[:, :, 0] = np.clip(out[:, :, 0] + lift, 0.0, 255.0)
        out[:, :, 1] = np.clip(out[:, :, 1] + lift, 0.0, 255.0)
        out[:, :, 2] = np.clip(out[:, :, 2] + lift, 0.0, 255.0)

    # Automatic chroma-blue despill
    is_blue_bg = (bg_rgb[2] > bg_rgb[0] + 45.0) and (bg_rgb[2] > bg_rgb[1] + 45.0)
    if is_blue_bg:
        r, g, b = out[:, :, 0], out[:, :, 1], out[:, :, 2]
        rg_max = np.maximum(r, g)
        spill = np.maximum(0.0, b - rg_max)
        fg_mask = alpha > 0.01
        out[:, :, 2] = np.where(fg_mask, b - spill * 0.94, b)

    return out.astype(np.uint8)


def punch_seed_pockets(path: str, seeds: List[Tuple[int, int]], thr: int = 48) -> int:
    if not seeds:
        return 0
    im = Image.open(path).convert("RGBA")
    arr = np.array(im)
    h, w, _ = arr.shape
    vis = np.zeros((h, w), dtype=bool)
    total = 0
    for sx, sy in seeds:
        if sx < 0 or sy < 0 or sx >= w or sy >= h:
            continue
        ref = arr[sy, sx, :3].astype(np.int32)
        q = deque([(sx, sy)])
        while q:
            x, y = q.popleft()
            if x < 0 or y < 0 or x >= w or y >= h or vis[y, x]:
                continue
            vis[y, x] = True
            r, g, b, a = arr[y, x]
            diff = abs(int(r) - int(ref[0])) + abs(int(g) - int(ref[1])) + abs(int(b) - int(ref[2]))
            if a > 0 and diff < thr * 3:
                arr[y, x, 3] = 0
                total += 1
                q.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
    Image.fromarray(arr).save(path)
    return total


def cutout_vision_batch(
    pairs: List[Tuple[str, str]],
    seeds: Optional[List[Tuple[int, int]]] = None,
    trim: bool = False,
    fur_decontaminate: bool = True,
):
    with tempfile.NamedTemporaryFile("w", suffix=".swift", delete=False) as tf:
        tf.write(SWIFT_VISION_SCRIPT)
        swift_path = tf.name
    try:
        cmd = ["swift", swift_path]
        for src, dst in pairs:
            os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
            cmd.extend([src, dst])
        subprocess.run(cmd, check=True)
    finally:
        if os.path.exists(swift_path):
            os.remove(swift_path)

    results = []
    for src, dst in pairs:
        punched = punch_seed_pockets(dst, seeds or [])
        im = Image.open(dst).convert("RGBA")
        if fur_decontaminate:
            src_arr = np.array(Image.open(src).convert("RGBA"))
            bg_rgb = sample_border_rgb(src_arr)
            arr = decontaminate_fur_edges(np.array(im), bg_rgb)
            im = Image.fromarray(arr)
            im.save(dst)
        if trim:
            bb = im.getbbox()
            if bb:
                im = im.crop(bb)
                im.save(dst)
        print(f"{os.path.basename(dst)}: vision(fur_decontam={fur_decontaminate}) size={im.size} seed_punched_px={punched}")
        results.append((os.path.splitext(os.path.basename(dst))[0], im))
    return results


def cutout_fur_matte(
    src_path: str,
    dst_path: str,
    seeds: Optional[List[Tuple[int, int]]] = None,
    tol_lo: float = 36.0,
    tol_hi: float = 148.0,
    trim: bool = False,
):
    """
    Cross-platform soft fur-preserving cutout for Fuz Moji sprites generated on a flat
    contrasting backdrop (e.g., chroma green #00D856, cobalt #1E6BFF, or pure #FFFFFF).
    """
    im = Image.open(src_path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    bg_rgb = sample_border_rgb(arr)
    rgb = arr[:, :, :3].astype(np.float32)
    dist = np.sqrt(np.sum((rgb - bg_rgb[None, None, :]) ** 2, axis=2))

    # Detect chroma-green dominance for extra-clean wispy hair separation
    is_green_bg = (bg_rgb[1] > bg_rgb[0] + 45.0) and (bg_rgb[1] > bg_rgb[2] + 45.0)
    if is_green_bg:
        green_excess = rgb[:, :, 1] - np.maximum(rgb[:, :, 0], rgb[:, :, 2])
        is_bg_cand = (dist <= tol_lo) | (green_excess > 72.0)
    else:
        is_bg_cand = dist <= tol_lo

    labeled, _ = ndimage.label(is_bg_cand)
    kill = set()
    kill.update(np.unique(labeled[0, :]).tolist())
    kill.update(np.unique(labeled[-1, :]).tolist())
    kill.update(np.unique(labeled[:, 0]).tolist())
    kill.update(np.unique(labeled[:, -1]).tolist())
    for sx, sy in (seeds or []):
        if 0 <= sy < labeled.shape[0] and 0 <= sx < labeled.shape[1]:
            lbl = int(labeled[sy, sx])
            if lbl > 0:
                kill.add(lbl)
    kill.discard(0)
    sure_bg = np.isin(labeled, list(kill))

    # Smooth feather zone around sure_bg preserving wispy plush hair strands
    fur_band = ndimage.binary_dilation(sure_bg, iterations=12) & (~sure_bg)
    if is_green_bg:
        # Combine distance + inverse green-excess for razor-clean silky wispy fur alpha
        green_excess = rgb[:, :, 1] - np.maximum(rgb[:, :, 0], rgb[:, :, 2])
        soft_alpha = np.clip((72.0 - green_excess) / 56.0, 0.0, 1.0)
    else:
        soft_alpha = np.clip((dist - tol_lo) / max(1.0, tol_hi - tol_lo), 0.0, 1.0)

    alpha = np.where(sure_bg, 0.0, 1.0)
    alpha = np.where(fur_band, soft_alpha, alpha)
    alpha_u8 = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)

    out_arr = arr.copy()
    out_arr[:, :, 3] = alpha_u8
    out_arr = decontaminate_fur_edges(out_arr, bg_rgb)

    out = Image.fromarray(out_arr)
    if trim:
        bb = out.getbbox()
        if bb:
            out = out.crop(bb)
    os.makedirs(os.path.dirname(os.path.abspath(dst_path)), exist_ok=True)
    out.save(dst_path)
    return out


def make_newsprint_card(src_path: str, dst_path: str, pad: int = 24, torn_bottom: bool = True):
    """
    Turns any raw portrait or photo into a crisp B&W archival halftone Swiss clipping
    mounted on a warm cream paper border with subtle procedural torn edge.
    """
    src = Image.open(src_path).convert("RGB")
    gray = ImageOps.autocontrast(ImageOps.grayscale(src), cutoff=2)
    # Subtle warm archival tint + crisp editorial contrast
    g_arr = np.array(gray, dtype=np.float32)
    r = np.clip(g_arr * 0.99 + 3.0, 0, 255)
    g = np.clip(g_arr * 0.98 + 1.0, 0, 255)
    b = np.clip(g_arr * 0.95 - 2.0, 0, 255)
    bw_im = Image.fromarray(np.stack([r, g, b], axis=2).astype(np.uint8), mode="RGB")

    w, h = bw_im.size
    cw, ch = w + pad * 2, h + pad * 2
    card = Image.new("RGBA", (cw, ch), (250, 248, 243, 255))
    card.paste(bw_im, (pad, pad))

    # Optional subtle deckled torn bottom edge alpha mask
    if torn_bottom:
        c_arr = np.array(card)
        xs = np.arange(cw)
        rng = np.random.default_rng(abs(hash(os.path.basename(src_path))) % (2**32))
        wave = np.convolve(rng.uniform(-7.0, 7.0, cw + 16), np.ones(9) / 9.0, mode="valid")[:cw]
        cut_y = (ch - 10 + wave).astype(np.int32)
        for x in xs:
            if cut_y[x] < ch:
                c_arr[cut_y[x]:, x, 3] = 0
        card = Image.fromarray(c_arr)

    os.makedirs(os.path.dirname(os.path.abspath(dst_path)), exist_ok=True)
    card.save(dst_path)
    return card


def cutout_chroma_lattice(src_path: str, dst_path: str, dist_lo: float = 26.0, dist_span: float = 36.0, trim: bool = False):
    im = Image.open(src_path).convert("RGBA")
    arr = np.array(im, dtype=np.float32)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    dist = np.sqrt((255.0 - r) ** 2 + (255.0 - g) ** 2 + (255.0 - b) ** 2)
    alpha = np.clip((dist - dist_lo) / dist_span, 0.0, 1.0) * 255.0
    arr[:, :, 3] = alpha
    arr = decontaminate_fur_edges(arr.astype(np.uint8), np.array([255.0, 255.0, 255.0], dtype=np.float32))
    out = Image.fromarray(arr)
    if trim:
        bb = out.getbbox()
        if bb:
            out = out.crop(bb)
    os.makedirs(os.path.dirname(os.path.abspath(dst_path)), exist_ok=True)
    out.save(dst_path)
    return out


def cutout_white_bg(
    src_path: str,
    dst_path: str,
    seeds: Optional[List[Tuple[int, int]]] = None,
    white_min: int = 228,
    sat_max: int = 24,
    trim: bool = False,
    min_report_px: int = 80,
):
    im = Image.open(src_path).convert("RGBA")
    arr = np.array(im, dtype=np.uint8)
    r = arr[:, :, 0].astype(np.int16)
    g = arr[:, :, 1].astype(np.int16)
    b = arr[:, :, 2].astype(np.int16)
    mn = np.minimum(np.minimum(r, g), b)
    mx = np.maximum(np.maximum(r, g), b)
    is_white = (mn >= white_min) & ((mx - mn) <= sat_max)

    labeled, ncomp = ndimage.label(is_white)
    kill_labels = set()
    kill_labels.update(np.unique(labeled[0, :]).tolist())
    kill_labels.update(np.unique(labeled[-1, :]).tolist())
    kill_labels.update(np.unique(labeled[:, 0]).tolist())
    kill_labels.update(np.unique(labeled[:, -1]).tolist())
    for sx, sy in (seeds or []):
        lbl = int(labeled[sy, sx])
        if lbl > 0:
            kill_labels.add(lbl)
    kill_labels.discard(0)
    bg = np.isin(labeled, list(kill_labels))

    pockets = []
    for lbl in range(1, ncomp + 1):
        if lbl in kill_labels:
            continue
        ys, xs = np.where(labeled == lbl)
        if len(xs) >= min_report_px:
            pockets.append((len(xs), int(xs.mean()), int(ys.mean())))

    dil1 = ndimage.binary_dilation(bg, iterations=1)
    edge1 = dil1 & (~bg)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    sat = mx - mn
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    fringe = edge1 & (lum > 185) & (sat <= sat_max + 4)
    soft_a = np.clip((244.0 - lum) / 59.0 * 255.0, 0, 255).astype(np.uint8)
    alpha = np.where(fringe, soft_a, alpha)
    arr[:, :, 3] = alpha
    arr = decontaminate_fur_edges(arr, np.array([255.0, 255.0, 255.0], dtype=np.float32))

    out = Image.fromarray(arr)
    if trim:
        bb = out.getbbox()
        if bb:
            out = out.crop(bb)
    os.makedirs(os.path.dirname(os.path.abspath(dst_path)), exist_ok=True)
    out.save(dst_path)
    return out, pockets


def build_verify_sheet(
    items: List[Tuple[str, Image.Image]],
    out_path: str,
    bg_rgb: Tuple[int, int, int] = (56, 100, 148),
    cols: int = 4,
    cell: int = 340,
    split_fur_audit: bool = False,
):
    rows = max(1, (len(items) + cols - 1) // cols)
    sheet = Image.new("RGB", (cols * cell, rows * cell), bg_rgb)
    dr = ImageDraw.Draw(sheet)
    for idx, (label, im) in enumerate(items):
        r_i, c_i = divmod(idx, cols)
        x0, y0 = c_i * cell, r_i * cell
        src_im = im
        tile = Image.new("RGBA", (cell, cell), (*bg_rgb, 255))
        if split_fur_audit:
            # Left half Obsidian Dark (#111318) to spot white halos; Right half Hot Magenta (#DC2D8C) to spot missing holes!
            tdr = ImageDraw.Draw(tile)
            tdr.rectangle([0, 0, cell // 2, cell], fill=(17, 19, 24, 255))
            tdr.rectangle([cell // 2, 0, cell, cell], fill=(220, 45, 140, 255))
            w, h = im.size
            src_im = im.crop((int(w * 0.08), int(h * 0.06), int(w * 0.92), int(h * 0.88)))
        scale = min((cell - 20) / float(src_im.width), (cell - 32) / float(src_im.height))
        nw, nh = max(2, int(round(src_im.width * scale))), max(2, int(round(src_im.height * scale)))
        rs = src_im.resize((nw, nh), Image.Resampling.LANCZOS)
        tile.alpha_composite(rs, ((cell - nw) // 2, 24 + (cell - 28 - nh) // 2))
        sheet.paste(tile.convert("RGB"), (x0, y0))
        dr.rectangle([x0, y0, x0 + cell - 1, y0 + 22], fill=(14, 16, 22))
        dr.text((x0 + 8, y0 + 5), label, fill=(244, 242, 236))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    sheet.save(out_path, quality=92)


def main():
    ap = argparse.ArgumentParser(description="Fur-safe RGBA sprite cutout & archival newsprint card toolkit (Mono Pop // Liquid Glass)")
    ap.add_argument("--input", help="Single source image path")
    ap.add_argument("--output", help="Single destination PNG path")
    ap.add_argument("--batch-dir", help="Directory of source images (.jpg/.png)")
    ap.add_argument("--out-dir", help="Destination directory for batch cutouts")
    ap.add_argument("--vision", action="store_true", help="Native macOS Apple Vision semantic cutout + fur color unmixing")
    ap.add_argument("--fur-matte", action="store_true", help="Cross-platform soft fur-edge matte cutout (auto-samples border studio bg)")
    ap.add_argument("--newsprint-card", action="store_true", help="Convert photos into archival B&W deckled Swiss newspaper cards")
    ap.add_argument("--chroma-lattice", action="store_true", help="Global near-white knock-out for zero-white wireframe/ink graphics")
    ap.add_argument("--seeds", default="", help="Interior pocket seeds as 'x1,y1;x2,y2'")
    ap.add_argument("--trim", action="store_true", help="Trim transparent margins (OFF by default to preserve stepped pose alignment)")
    ap.add_argument("--verify-sheet", help="Full-frame verification contact sheet (.jpg)")
    ap.add_argument("--verify-bg", choices=["steel", "obsidian", "magenta"], default="obsidian", help="Background for --verify-sheet")
    ap.add_argument("--fur-audit", help="Split Obsidian/Hot-Magenta zoomed fur-edge & eye audit contact sheet (.jpg)")
    args = ap.parse_args()

    seeds = parse_seeds(args.seeds)
    pairs: List[Tuple[str, str]] = []
    if args.input and args.output:
        pairs.append((args.input, args.output))
    elif args.batch_dir and args.out_dir:
        os.makedirs(args.out_dir, exist_ok=True)
        srcs = sorted(glob.glob(os.path.join(args.batch_dir, "*.jpg")) + glob.glob(os.path.join(args.batch_dir, "*.png")))
        for src in srcs:
            stem = os.path.splitext(os.path.basename(src))[0]
            pairs.append((src, os.path.join(args.out_dir, f"{stem}.png")))
    else:
        ap.error("Provide either (--input and --output) or (--batch-dir and --out-dir).")

    results: List[Tuple[str, Image.Image]] = []
    if args.vision:
        results = cutout_vision_batch(pairs, seeds=seeds, trim=args.trim, fur_decontaminate=True)
    elif args.fur_matte:
        for src, dst in pairs:
            cut = cutout_fur_matte(src, dst, seeds=seeds, trim=args.trim)
            print(f"{os.path.basename(dst)}: fur-matte size={cut.size}")
            results.append((os.path.splitext(os.path.basename(dst))[0], cut))
    elif args.newsprint_card:
        for src, dst in pairs:
            card = make_newsprint_card(src, dst)
            print(f"{os.path.basename(dst)}: newsprint-card size={card.size}")
            results.append((os.path.splitext(os.path.basename(dst))[0], card))
    elif args.chroma_lattice:
        for src, dst in pairs:
            cut = cutout_chroma_lattice(src, dst, trim=args.trim)
            print(f"{os.path.basename(dst)}: chroma-lattice size={cut.size}")
            results.append((os.path.splitext(os.path.basename(dst))[0], cut))
    else:
        for src, dst in pairs:
            cut, pockets = cutout_white_bg(src, dst, seeds=seeds, trim=args.trim)
            print(f"{os.path.basename(dst)}: flood-fill size={cut.size} interior_white_pockets={pockets}")
            results.append((os.path.splitext(os.path.basename(dst))[0], cut))

    if args.verify_sheet and results:
        bg_map = {"steel": (56, 100, 148), "obsidian": (17, 19, 24), "magenta": (220, 45, 140)}
        build_verify_sheet(results, args.verify_sheet, bg_rgb=bg_map[args.verify_bg])
        print(f"Saved verification sheet -> {args.verify_sheet}")

    if args.fur_audit and results:
        build_verify_sheet(results, args.fur_audit, split_fur_audit=True)
        print(f"Saved split Obsidian/Hot-Magenta fur audit sheet -> {args.fur_audit}")


if __name__ == "__main__":
    main()
