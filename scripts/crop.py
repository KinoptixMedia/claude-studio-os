#!/usr/bin/env python3
"""
One master visual -> every format.

Usage:
    python3 crop.py master.png --out ./out
    python3 crop.py master.png --out ./out --anchor 0.35 0.4
    python3 crop.py master.png --out ./out --only story feed led
    python3 crop.py master.png --out ./out --guides

--anchor is the point the crop keeps, as a fraction of width and height (0.5 0.5 = centre).
If the key subject sits in the left third, use --anchor 0.33 0.5.

--guides draws the safe area over the output, for checking only. Never send
files made with --guides to print or to a client.
"""

import argparse
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    sys.exit("Pillow is missing. Install it:  pip install Pillow")

# name: (width, height, print_dpi_or_None)
FORMATS = {
    "feed":      (1080, 1350, None),   # IG feed 4:5
    "square":   (1080, 1080, None),   # IG square
    "story":     (1080, 1920, None),   # IG/FB story, Reels cover
    "fb":        (1200, 630,  None),   # Facebook link share
    "led":       (1920, 1080, None),   # LED screen / 16:9
    "yt":        (1280, 720,  None),   # YouTube thumb
    "a4":        (2480, 3508, 300),    # A4 @300dpi
    "a3":        (3508, 4961, 300),    # A3 @300dpi
    "a2":        (4961, 7016, 300),    # A2 @300dpi
}

# safe area as a fraction of the shorter side, per format
SAFE = {
    "story": 0.12,   # Instagram UI at top and bottom
    "feed":  0.05,
    "led":   0.08,   # overscan
}


def crop_to(img, w, h, ax, ay):
    """Cover-crop to an exact ratio, keeping the anchor point in frame."""
    src_w, src_h = img.size
    target_ratio = w / h
    src_ratio = src_w / src_h

    if src_ratio > target_ratio:
        new_w = int(src_h * target_ratio)
        new_h = src_h
    else:
        new_w = src_w
        new_h = int(src_w / target_ratio)

    left = int(ax * src_w - new_w / 2)
    top = int(ay * src_h - new_h / 2)
    left = max(0, min(left, src_w - new_w))
    top = max(0, min(top, src_h - new_h))

    out = img.crop((left, top, left + new_w, top + new_h))
    return out.resize((w, h), Image.LANCZOS)


def draw_guides(img, name):
    frac = SAFE.get(name)
    if not frac:
        return img
    img = img.convert("RGBA")
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    w, h = img.size
    m = int(min(w, h) * frac)
    d.rectangle([m, m, w - m, h - m], outline=(255, 0, 100, 200), width=4)
    return Image.alpha_composite(img, layer).convert("RGB")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("master")
    p.add_argument("--out", default="./out")
    p.add_argument("--anchor", nargs=2, type=float, default=[0.5, 0.5],
                   metavar=("X", "Y"))
    p.add_argument("--only", nargs="+", choices=list(FORMATS))
    p.add_argument("--guides", action="store_true")
    p.add_argument("--prefix", default=None)
    a = p.parse_args()

    src = Path(a.master)
    if not src.exists():
        sys.exit(f"File not found: {src}")

    img = Image.open(src)
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    prefix = a.prefix or src.stem
    ax, ay = a.anchor

    requested = a.only or list(FORMATS)
    warnings = []

    for name in requested:
        w, h, dpi = FORMATS[name]
        if w > img.width or h > img.height:
            warnings.append(f"{name} ({w}x{h}) is larger than the source ({img.width}x{img.height})")
        res = crop_to(img, w, h, ax, ay)
        if a.guides:
            res = draw_guides(res, name)

        if dpi:
            path = out_dir / f"{prefix}_{name}.tif"
            res.save(path, dpi=(dpi, dpi), compression="tiff_lzw")
        else:
            path = out_dir / f"{prefix}_{name}.png"
            res.save(path, optimize=True)
        print(f"  {path.name}  {w}x{h}")

    if warnings:
        print("\nWARNING: upscaling, quality will drop:")
        for w_ in warnings:
            print(f"  ! {w_}")
        print("  Run the master through an upscaler before printing.")

    print(f"\nDone: {out_dir.resolve()}")


if __name__ == "__main__":
    main()
