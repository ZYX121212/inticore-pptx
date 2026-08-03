#!/usr/bin/env python3
"""Measure dark text ink bounds and horizontal line spans inside an image region."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image


def parse_region(value: str) -> tuple[int, int, int, int]:
    try:
        x, y, width, height = (int(part) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("region must be X,Y,WIDTH,HEIGHT") from exc
    if width <= 0 or height <= 0:
        raise argparse.ArgumentTypeError("region width and height must be positive")
    return x, y, width, height


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--region", type=parse_region, required=True)
    parser.add_argument("--max-red", type=int, default=90)
    parser.add_argument("--max-green", type=int, default=110)
    parser.add_argument("--max-blue", type=int, default=140)
    parser.add_argument("--min-row-pixels", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    image = Image.open(args.image).convert("RGB")
    x, y, width, height = args.region
    if x < 0 or y < 0 or x + width > image.width or y + height > image.height:
        parser.error(f"region {args.region} exceeds image bounds {image.size}")

    pixels: list[tuple[int, int]] = []
    rows: list[int] = []
    for py in range(y, y + height):
        row_count = 0
        for px in range(x, x + width):
            red, green, blue = image.getpixel((px, py))
            if red <= args.max_red and green <= args.max_green and blue <= args.max_blue:
                pixels.append((px, py))
                row_count += 1
        if row_count >= args.min_row_pixels:
            rows.append(py)

    if not pixels:
        parser.error("no pixels matched the supplied thresholds")

    spans: list[list[int]] = []
    for row in rows:
        if not spans or row > spans[-1][-1] + 1:
            spans.append([row])
        else:
            spans[-1].append(row)

    xs = [point[0] for point in pixels]
    ys = [point[1] for point in pixels]
    bbox = [min(xs), min(ys), max(xs) + 1, max(ys) + 1]
    result = {
        "image": str(args.image),
        "region": list(args.region),
        "ink_bbox": bbox,
        "ink_width": bbox[2] - bbox[0],
        "ink_height": bbox[3] - bbox[1],
        "line_spans": [[span[0], span[-1]] for span in spans],
        "line_intervals": [spans[index][0] - spans[index - 1][0] for index in range(1, len(spans))],
    }

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{args.image}: bbox={tuple(bbox)} width={result['ink_width']} height={result['ink_height']}")
        print(f"  line_spans={result['line_spans']}")
        print(f"  line_intervals={result['line_intervals']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
