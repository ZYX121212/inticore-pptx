#!/usr/bin/env python3
"""Freeze approved slide blueprints into a hash-verified handoff manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_existing(base: Path, value: str, label: str) -> Path:
    path = Path(value)
    if not path.is_absolute():
        path = (base / path).resolve()
    if not path.is_file():
        raise SystemExit(f"{label} does not exist: {path}")
    return path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("spec", type=Path, help="Draft JSON handoff specification")
    parser.add_argument("--out", type=Path, required=True, help="Frozen manifest path")
    args = parser.parse_args()

    spec_path = args.spec.resolve()
    data: dict[str, Any] = json.loads(spec_path.read_text(encoding="utf-8"))
    if data.get("approval_status") != "approved":
        raise SystemExit('approval_status must be exactly "approved"')
    slides = data.get("slides")
    if not isinstance(slides, list) or not slides:
        raise SystemExit("slides must be a non-empty list")

    base = spec_path.parent
    for index, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict):
            raise SystemExit(f"slide {index} must be an object")
        blueprint = resolve_existing(base, str(slide.get("blueprint_path", "")), f"slide {index} blueprint")
        content_lock = resolve_existing(base, str(slide.get("content_lock_path", "")), f"slide {index} content lock")
        slide["blueprint_path"] = str(blueprint)
        slide["blueprint_sha256"] = sha256(blueprint)
        slide["content_lock_path"] = str(content_lock)
        slide["content_lock_sha256"] = sha256(content_lock)
        if not isinstance(slide.get("components"), list) or not slide["components"]:
            raise SystemExit(f"slide {index} components must be a non-empty list")
        if not isinstance(slide.get("visual_element_registry"), list) or not slide["visual_element_registry"]:
            raise SystemExit(f"slide {index} visual_element_registry must be a non-empty list")

    data["package_version"] = str(data.get("package_version", "1.0"))
    data["freeze_source_spec"] = str(spec_path)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(args.out.resolve())


if __name__ == "__main__":
    main()
