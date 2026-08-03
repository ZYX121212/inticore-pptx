# Portable adapter

Use this adapter for Cursor, Gemini CLI, OpenCode, Cline, Roo Code, Windsurf, and any host without a stronger native presentation capability.

## Prepare the task-local runtime

```bash
mkdir -p work/inticore-pptx-runtime
cp <skill-dir>/package.json <skill-dir>/package-lock.json work/inticore-pptx-runtime/
npm ci --prefix work/inticore-pptx-runtime --ignore-scripts --no-audit --no-fund
```

Write the deck source inside that runtime directory as an ES module and import `pptxgenjs`. Keep dependency files outside the final deliverable.

If Node is unavailable, create a task-local Python environment and install `<skill-dir>/requirements.txt`. Use `python-pptx` only after checking that its feature set covers every required native object.

## Authoring rules

- Set the slide layout or custom dimensions explicitly.
- Set fonts, sizes, colors, margins, paragraph spacing, and text-box insets explicitly.
- Use native text, shapes, tables, charts, connectors, and freeform geometry.
- Add speaker notes when supported by the backend.
- Keep one source coordinate system and shared helpers for repeated components.
- Run a smoke export before implementing the full deck.

## Render

```bash
python3 <skill-dir>/scripts/render_pptx.py \
  output.pptx \
  --output-dir work/rendered \
  --width <reference-width> \
  --height <reference-height>
```

Freeze the resolved `soffice` and `pdftoppm` paths and their versions. The produced PNGs are the authoritative actual-PPTX renders for this contract.

## Blueprint fallback

When no image generator exists, compose the proposed slide in native PPTX, SVG, or HTML/CSS and render it to a full-slide PNG for user approval. This is a design preview only; after approval, freeze it and reconstruct against it using the same content lock and semantic-object rules.
