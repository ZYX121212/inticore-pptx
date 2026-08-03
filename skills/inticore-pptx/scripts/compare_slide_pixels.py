#!/usr/bin/env python3
"""Strict pixel comparator for frozen references and actual PPTX renders."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Compare a frozen slide reference with an actual PPTX render. "
            "Exit 0 only when every normalized RGBA pixel is identical."
        )
    )
    parser.add_argument("reference", type=Path)
    parser.add_argument("rendered", type=Path)
    parser.add_argument("--diff-out", type=Path, help="Write an amplified RGB diff image.")
    parser.add_argument("--json-out", type=Path, help="Write the metrics as JSON.")
    parser.add_argument(
        "--amplify",
        type=int,
        default=8,
        help="Amplification factor for --diff-out (default: 8).",
    )
    return parser.parse_args()


def fail(message: str) -> int:
    print(json.dumps({"exact_match": False, "error": message}, ensure_ascii=False, indent=2))
    return 2


def main() -> int:
    args = parse_args()
    if not args.reference.is_file():
        return fail(f"Reference not found: {args.reference}")
    if not args.rendered.is_file():
        return fail(f"Rendered image not found: {args.rendered}")

    try:
        reference_image = Image.open(args.reference).convert("RGBA")
        rendered_image = Image.open(args.rendered).convert("RGBA")
    except Exception as exc:  # Pillow provides the useful decoder message.
        return fail(str(exc))

    if reference_image.size != rendered_image.size:
        return fail(
            "Dimension mismatch: "
            f"reference={reference_image.size[0]}x{reference_image.size[1]}, "
            f"rendered={rendered_image.size[0]}x{rendered_image.size[1]}"
        )

    absolute = ImageChops.difference(reference_image, rendered_image)
    bands = absolute.split()
    changed_mask = bands[0]
    for band in bands[1:]:
        changed_mask = ImageChops.lighter(changed_mask, band)
    mask_histogram = changed_mask.histogram()
    total_pixels = reference_image.size[0] * reference_image.size[1]
    changed_pixels = total_pixels - mask_histogram[0]
    raw_bbox = changed_mask.getbbox()
    bbox = list(raw_bbox) if raw_bbox else None

    channel_histogram = absolute.histogram()
    total_channel_values = total_pixels * 4
    absolute_sum = 0
    max_channel_delta = 0
    for channel in range(4):
        histogram = channel_histogram[channel * 256 : (channel + 1) * 256]
        absolute_sum += sum(value * count for value, count in enumerate(histogram))
        nonzero_values = [value for value, count in enumerate(histogram) if count]
        if nonzero_values:
            max_channel_delta = max(max_channel_delta, nonzero_values[-1])

    metrics = {
        "exact_match": changed_pixels == 0,
        "reference": str(args.reference.resolve()),
        "rendered": str(args.rendered.resolve()),
        "reference_sha256": sha256(args.reference),
        "rendered_sha256": sha256(args.rendered),
        "width": reference_image.size[0],
        "height": reference_image.size[1],
        "color_mode": "RGBA",
        "total_pixels": total_pixels,
        "changed_pixels": changed_pixels,
        "changed_pct": changed_pixels * 100.0 / total_pixels,
        "mae": absolute_sum / total_channel_values,
        "max_channel_delta": max_channel_delta,
        "diff_bbox": bbox,
    }

    payload = json.dumps(metrics, ensure_ascii=False, indent=2)
    print(payload)

    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(payload + "\n", encoding="utf-8")

    if args.diff_out:
        args.diff_out.parent.mkdir(parents=True, exist_ok=True)
        factor = max(args.amplify, 1)
        rgb_diff = absolute.convert("RGB").point(lambda value: min(255, value * factor))
        rgb_diff.save(args.diff_out)

    return 0 if metrics["exact_match"] else 1


if __name__ == "__main__":
    sys.exit(main())
