# Runtime selection

## Contents

- Detection
- Backend choice
- Blueprint capability
- Portable dependencies
- Invariants

## Detection

When the host is known, pass it explicitly from the Skill directory:

```bash
python3 scripts/detect_runtime.py --host codex --json
```

Use `--host workbuddy`, `--host claude-code`, or `--host generic` as appropriate. Use `--host auto` only when the active host is unknown. Record the result in the task ledger. Presence of an executable alone does not prove that it is the active host.

## Backend choice

Choose in this order:

1. A host-provided presentation capability that creates native editable PPTX and exposes a deterministic actual-PPTX renderer.
2. PptxGenJS 4.0.1 in a task-local Node runtime.
3. `python-pptx` only when Node is unavailable and the requested page does not require a feature it cannot reproduce faithfully.

Never downgrade a previously approved Codex workflow merely because the portable path exists. Never claim full support when the selected backend cannot create or render a required object.

## Blueprint capability

Choose in this order:

1. The host's native image-generation or image-editing tool.
2. A user-configured trusted image MCP or connector.
3. A portable HTML/SVG/PPTX composition rendered to PNG for approval.

The portable fallback may compose typography, shapes, charts, supplied photos, and line art. It must not fabricate photorealistic subjects. Ask for a supplied asset or configured image generator when the design depends on one.

## Portable dependencies

Install dependencies only into the task workspace, never into the Skill directory or a broad system location. Copy `package.json` to a task-local runtime directory and run `npm install` there. For Python fallback, create a task-local virtual environment and install `requirements.txt`.

Rendering requires one of:

- a host-provided PowerPoint renderer;
- Microsoft PowerPoint export controlled by the host;
- LibreOffice/soffice plus Poppler `pdftoppm` through `scripts/render_pptx.py`.

If no actual-PPTX renderer exists, creation may continue only as a draft. Pixel-perfect acceptance remains blocked.

## Invariants

- Keep the same semantic-object, typography, matte, renderer-contract, and strict-diff rules on every host.
- Keep all temporary runtimes and render files in the task workspace.
- Do not require an external API key unless the user selects a capability that needs it.
- Do not use a full-slide reference image to manufacture a passing diff.
