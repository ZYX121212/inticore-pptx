#!/usr/bin/env python3
"""Detect portable presentation capabilities without modifying the host."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from pathlib import Path


HOSTS = ("auto", "codex", "workbuddy", "claude-code", "generic")


def command_path(*names: str) -> str | None:
    for name in names:
        path = shutil.which(name)
        if path:
            return str(Path(path).resolve())
    return None


def command_version(path: str | None, args: list[str]) -> str | None:
    if not path:
        return None
    try:
        result = subprocess.run(
            [path, *args],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    output = (result.stdout or result.stderr).strip().splitlines()
    return output[0] if output else None


def infer_host(explicit: str) -> tuple[str, list[str]]:
    if explicit != "auto":
        return explicit, [f"host forced with --host {explicit}"]

    signals: list[tuple[str, str]] = []
    env = os.environ
    if env.get("CODEX_HOME") or env.get("CODEX_THREAD_ID"):
        signals.append(("codex", "Codex environment variable detected"))
    if env.get("CLAUDE_CODE") or env.get("CLAUDE_CODE_ENTRYPOINT"):
        signals.append(("claude-code", "Claude Code environment variable detected"))
    if env.get("WORKBUDDY_HOME") or env.get("WORKBUDDY_SESSION"):
        signals.append(("workbuddy", "WorkBuddy environment variable detected"))

    hosts = {host for host, _ in signals}
    if len(hosts) == 1:
        host = next(iter(hosts))
        return host, [reason for _, reason in signals]
    if len(hosts) > 1:
        return "generic", ["conflicting host signals; pass --host explicitly"]
    return "generic", ["no reliable active-host signal; pass --host when known"]


def node_module_available(node: str | None, module: str) -> bool:
    if not node:
        return False
    result = subprocess.run(
        [node, "-e", f"require.resolve('{module}')"],
        check=False,
        capture_output=True,
        text=True,
    )
    return result.returncode == 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=HOSTS, default="auto")
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args()

    host, host_reasons = infer_host(args.host)
    node = command_path("node")
    npm = command_path("npm")
    python = command_path("python3", "python")
    soffice = command_path("soffice", "libreoffice")
    pdftoppm = command_path("pdftoppm")
    magick = command_path("magick", "convert")

    capabilities = {
        "node": {"path": node, "version": command_version(node, ["--version"])},
        "npm": {"path": npm, "version": command_version(npm, ["--version"])},
        "python": {"path": python, "version": command_version(python, ["--version"])},
        "soffice": {"path": soffice, "version": command_version(soffice, ["--version"])},
        "pdftoppm": {"path": pdftoppm, "version": command_version(pdftoppm, ["-v"])},
        "image_cli": {"path": magick, "version": command_version(magick, ["--version"])},
        "pptxgenjs_preinstalled": node_module_available(node, "pptxgenjs"),
    }
    portable_authoring = bool(node and npm)
    portable_rendering = bool(soffice and pdftoppm)
    result = {
        "host": host,
        "host_reasons": host_reasons,
        "capabilities": capabilities,
        "recommendation": {
            "adapter": f"runtime-{host}.md" if host != "generic" else "runtime-portable.md",
            "portable_authoring_ready": portable_authoring,
            "portable_rendering_ready": portable_rendering,
            "pixel_perfect_possible": portable_rendering,
        },
    }

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"host: {host}")
        for reason in host_reasons:
            print(f"  - {reason}")
        print(f"portable authoring: {'ready' if portable_authoring else 'blocked'}")
        print(f"portable rendering: {'ready' if portable_rendering else 'blocked'}")
        print(f"adapter: {result['recommendation']['adapter']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
