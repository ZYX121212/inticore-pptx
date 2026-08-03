#!/usr/bin/env python3
"""Build a deterministic portable Skill ZIP for WorkBuddy and other agents."""

from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


SKIP_PARTS = {"__pycache__", "node_modules", ".DS_Store"}


def include(path: Path) -> bool:
    return not any(part in SKIP_PARTS or part.endswith(".pyc") for part in path.parts)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    source = args.skill_dir.resolve()
    skill_file = source / "SKILL.md"
    if not skill_file.is_file():
        raise SystemExit(f"missing SKILL.md: {skill_file}")
    if source.name != "inticore-pptx":
        raise SystemExit("skill directory must be named inticore-pptx")

    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    files = sorted(path for path in source.rglob("*") if path.is_file() and include(path))
    if not files:
        raise SystemExit("skill directory is empty")

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = Path(source.name) / path.relative_to(source)
            info = zipfile.ZipInfo(str(relative).replace("\\", "/"))
            info.date_time = (2026, 1, 1, 0, 0, 0)
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    result = {"package": str(output), "sha256": digest, "files": len(files)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
