#!/usr/bin/env python3
"""Extract a near-surface, semantic-content-free texture plate from a slide image."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from statistics import median

from PIL import Image


def parse_rgb(value: str) -> tuple[int, int, int]:
    value = value.strip()
    if re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        return tuple(int(value[i : i + 2], 16) for i in (1, 3, 5))
    parts = value.split(",")
    if len(parts) != 3:
        raise argparse.ArgumentTypeError("RGB must be #RRGGBB or r,g,b")
    rgb = tuple(int(part.strip()) for part in parts)
    if any(channel < 0 or channel > 255 for channel in rgb):
        raise argparse.ArgumentTypeError("RGB channels must be within 0..255")
    return rgb


def parse_rect(value: str) -> tuple[int, int, int, int]:
    parts = tuple(int(part.strip()) for part in value.split(","))
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("rectangle must be x1,y1,x2,y2")
    x1, y1, x2, y2 = parts
    if x2 <= x1 or y2 <= y1:
        raise argparse.ArgumentTypeError("rectangle must have positive width and height")
    return parts


def sampled_base(image: Image.Image, border: int) -> tuple[int, int, int]:
    width, height = image.size
    border = max(1, min(border, width // 4, height // 4))
    pixels: list[tuple[int, int, int]] = []
    for y in range(height):
        for x in range(width):
            if x < border or x >= width - border or y < border or y >= height - border:
                r, g, b = image.getpixel((x, y))
                if min(r, g, b) >= 220:
                    pixels.append((r, g, b))
    if not pixels:
        raise ValueError("unable to sample a light base color from the border")
    return tuple(int(median(channel)) for channel in zip(*pixels))


def inside_any(x: int, y: int, rectangles: list[tuple[int, int, int, int]]) -> bool:
    return any(x1 <= x < x2 and y1 <= y < y2 for x1, y1, x2, y2 in rectangles)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--base", type=parse_rgb, help="sampled base color: #RRGGBB or r,g,b")
    parser.add_argument("--border", type=int, default=12, help="border width for automatic base sampling")
    parser.add_argument("--distance", type=int, default=12, help="maximum RGB L1 distance from base")
    parser.add_argument("--min-channel", type=int, default=236, help="minimum allowed R/G/B channel")
    parser.add_argument(
        "--exclude-rect",
        type=parse_rect,
        action="append",
        default=[],
        metavar="X1,Y1,X2,Y2",
        help="small contaminated region to force transparent; repeat as needed",
    )
    parser.add_argument("--report", type=Path, help="write extraction metadata as JSON")
    args = parser.parse_args()

    if args.distance < 0:
        parser.error("--distance must be non-negative")
    if not 0 <= args.min_channel <= 255:
        parser.error("--min-channel must be within 0..255")

    source = Image.open(args.reference).convert("RGB")
    base = args.base or sampled_base(source, args.border)
    plate = Image.new("RGBA", source.size, (0, 0, 0, 0))
    source_pixels = source.load()
    plate_pixels = plate.load()
    kept = 0

    for y in range(source.height):
        for x in range(source.width):
            if inside_any(x, y, args.exclude_rect):
                continue
            r, g, b = source_pixels[x, y]
            distance = abs(r - base[0]) + abs(g - base[1]) + abs(b - base[2])
            if min(r, g, b) >= args.min_channel and distance <= args.distance:
                plate_pixels[x, y] = (r, g, b, 255)
                kept += 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    plate.save(args.output)

    alpha = plate.getchannel("A")
    report = {
        "reference": str(args.reference.resolve()),
        "output": str(args.output.resolve()),
        "width": source.width,
        "height": source.height,
        "base_rgb": list(base),
        "distance": args.distance,
        "min_channel": args.min_channel,
        "exclude_rects": [list(rect) for rect in args.exclude_rect],
        "kept_pixels": kept,
        "total_pixels": source.width * source.height,
        "opaque_pct": kept * 100.0 / (source.width * source.height),
        "alpha_bbox": list(alpha.getbbox()) if alpha.getbbox() else None,
        "sha256": sha256(args.output),
        "contamination_audit_required": True,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    print(payload)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
