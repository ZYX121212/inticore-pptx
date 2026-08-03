#!/usr/bin/env python3
"""Render a PPTX through LibreOffice and Poppler at exact output dimensions."""

from __future__ import annotations

import argparse
import json
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path


def resolve_command(explicit: str | None, *names: str) -> str:
    if explicit:
        path = shutil.which(explicit) or explicit
        if Path(path).is_file():
            return str(Path(path).resolve())
        raise SystemExit(f"command not found: {explicit}")
    for name in names:
        path = shutil.which(name)
        if path:
            return str(Path(path).resolve())
    raise SystemExit(f"required command not found: {' or '.join(names)}")


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, check=True, capture_output=True, text=True)


def version(command: str, args: list[str]) -> str:
    result = subprocess.run(
        [command, *args], check=False, capture_output=True, text=True
    )
    lines = (result.stdout or result.stderr).strip().splitlines()
    return lines[0] if lines else "unknown"


def png_info(path: Path) -> tuple[int, int, int]:
    with path.open("rb") as handle:
        signature = handle.read(8)
        if signature != b"\x89PNG\r\n\x1a\n":
            raise SystemExit(f"renderer output is not PNG: {path}")
        length = struct.unpack(">I", handle.read(4))[0]
        chunk_type = handle.read(4)
        if chunk_type != b"IHDR" or length != 13:
            raise SystemExit(f"invalid PNG header: {path}")
        width, height, _depth, color_type, _compression, _filter, _interlace = struct.unpack(
            ">IIBBBBB", handle.read(13)
        )
    return width, height, color_type


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--soffice")
    parser.add_argument("--pdftoppm")
    parser.add_argument("--prefix", default="slide")
    parser.add_argument("--ledger", type=Path)
    args = parser.parse_args()

    source = args.pptx.resolve()
    if not source.is_file() or source.suffix.lower() != ".pptx":
        raise SystemExit(f"PPTX not found: {source}")
    if args.width <= 0 or args.height <= 0:
        raise SystemExit("width and height must be positive integers")

    soffice = resolve_command(args.soffice, "soffice", "libreoffice")
    pdftoppm = resolve_command(args.pdftoppm, "pdftoppm")
    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="inticore-pptx-render-") as temp_name:
        temp_dir = Path(temp_name)
        run(
            [
                soffice,
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(temp_dir),
                str(source),
            ]
        )
        pdf = temp_dir / f"{source.stem}.pdf"
        if not pdf.is_file():
            raise SystemExit("LibreOffice did not produce the expected PDF")

        raster_prefix = temp_dir / "page"
        run(
            [
                pdftoppm,
                "-png",
                "-scale-to-x",
                str(args.width),
                "-scale-to-y",
                str(args.height),
                str(pdf),
                str(raster_prefix),
            ]
        )

        pages = sorted(temp_dir.glob("page-*.png"))
        if not pages:
            raise SystemExit("Poppler did not produce any slide images")
        rendered: list[str] = []
        for index, page in enumerate(pages, start=1):
            destination = output_dir / f"{args.prefix}-{index:02d}.png"
            width, height, color_type = png_info(page)
            if (width, height) != (args.width, args.height):
                raise SystemExit(
                    f"renderer returned {(width, height)}, expected {(args.width, args.height)}"
                )
            if color_type not in {2, 6}:
                raise SystemExit(
                    f"renderer returned unsupported PNG color type {color_type}; expected RGB/RGBA"
                )
            shutil.copyfile(page, destination)
            rendered.append(str(destination))

    ledger = {
        "source": str(source),
        "renderer": {
            "soffice": soffice,
            "soffice_version": version(soffice, ["--version"]),
            "pdftoppm": pdftoppm,
            "pdftoppm_version": version(pdftoppm, ["-v"]),
        },
        "output": {
            "width": args.width,
            "height": args.height,
            "color_mode": "RGB",
            "slides": rendered,
        },
    }
    if args.ledger:
        args.ledger.parent.mkdir(parents=True, exist_ok=True)
        args.ledger.write_text(
            json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(json.dumps(ledger, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
