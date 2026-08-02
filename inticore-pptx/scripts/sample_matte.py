#!/usr/bin/env python3
"""Sample image mattes and compare crop edges with a target RGB color."""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from PIL import Image


def parse_point(value: str) -> tuple[int, int]:
    try:
        x, y = value.split(",", 1)
        return int(x), int(y)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("point must be X,Y") from exc


def parse_hex(value: str) -> tuple[int, int, int]:
    raw = value.lstrip("#")
    if len(raw) != 6:
        raise argparse.ArgumentTypeError("color must be #RRGGBB")
    try:
        return tuple(int(raw[i : i + 2], 16) for i in (0, 2, 4))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("color must be #RRGGBB") from exc


def to_hex(rgb: tuple[int, int, int]) -> str:
    return "#" + "".join(f"{value:02X}" for value in rgb)


def edge_points(width: int, height: int, inset: int) -> list[tuple[int, int]]:
    x0 = min(max(inset, 0), width - 1)
    y0 = min(max(inset, 0), height - 1)
    x1 = max(width - 1 - x0, 0)
    y1 = max(height - 1 - y0, 0)
    return [
        (x0, y0), (width // 2, y0), (x1, y0),
        (x0, height // 2), (x1, height // 2),
        (x0, y1), (width // 2, y1), (x1, y1),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--point", action="append", type=parse_point, default=[])
    parser.add_argument("--inset", type=int, default=3)
    parser.add_argument("--compare", type=parse_hex)
    parser.add_argument("--tolerance", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    image = Image.open(args.image).convert("RGB")
    points = args.point or edge_points(image.width, image.height, args.inset)
    invalid = [point for point in points if not (0 <= point[0] < image.width and 0 <= point[1] < image.height)]
    if invalid:
        parser.error(f"points outside image bounds {image.size}: {invalid}")

    samples = [image.getpixel(point) for point in points]
    median = tuple(round(statistics.median(channel)) for channel in zip(*samples))
    ranges = tuple(max(channel) - min(channel) for channel in zip(*samples))
    result = {
        "image": str(args.image),
        "size": [image.width, image.height],
        "samples": [
            {"point": list(point), "rgb": list(rgb), "hex": to_hex(rgb)}
            for point, rgb in zip(points, samples)
        ],
        "median_rgb": list(median),
        "median_hex": to_hex(median),
        "channel_ranges": list(ranges),
    }

    passed = True
    if args.compare:
        deltas = [tuple(abs(value - target) for value, target in zip(rgb, args.compare)) for rgb in samples]
        max_delta = max(max(delta) for delta in deltas)
        passed = max_delta <= args.tolerance
        result.update({
            "target_rgb": list(args.compare),
            "target_hex": to_hex(args.compare),
            "tolerance": args.tolerance,
            "max_channel_delta": max_delta,
            "pass": passed,
        })

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"{args.image}: median={result['median_hex']} rgb={tuple(median)} ranges={tuple(ranges)}")
        for sample in result["samples"]:
            print(f"  {tuple(sample['point'])}: {sample['hex']} {tuple(sample['rgb'])}")
        if args.compare:
            status = "PASS" if passed else "FAIL"
            print(f"  compare={result['target_hex']} tolerance={args.tolerance} max_delta={result['max_channel_delta']} {status}")

    return 0 if passed else 2


if __name__ == "__main__":
    sys.exit(main())
