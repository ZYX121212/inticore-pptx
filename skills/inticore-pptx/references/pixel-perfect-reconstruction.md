# Pixel-perfect reconstruction protocol

Use this protocol whenever the user requests 1:1, 100%, zero-difference, exact, or pixel-level reconstruction. It turns “looks similar” into a deterministic render-and-diff loop while preserving native editability.

## 1. Define the acceptance contract

Before authoring, record:

- the immutable reference file and SHA-256;
- the reference width, height, and color mode;
- the PowerPoint renderer used for final QA;
- the exact output pixel dimensions;
- the slide-to-pixel scale;
- the reference and rendered filenames for each slide.
- whether the reference was generated specifically for this renderer-native contract or supplied externally;
- the required editability class for each P0/P1 element.

Strict acceptance requires all of the following on the actual PPTX render:

- identical pixel dimensions;
- identical normalized color mode;
- `changed_pixels = 0`;
- `changed_pct = 0`;
- `mae = 0`;
- `max_channel_delta = 0`;
- no full-slide reference image embedded in the PPTX;
- required text, tables, lines, shapes, and diagrams remain editable.

Do not substitute SSIM, perceptual similarity, average color error, or visual inspection for this gate. Those metrics can guide diagnosis but cannot produce a pass.

## 2. Freeze the renderer and canvas

Pixel equality is meaningful only under a fixed renderer. Do not compare one iteration rendered by PowerPoint with another rendered by LibreOffice or artifact-tool.

Set the PowerPoint canvas to the exact source aspect ratio. Render every iteration with the same application, version, export path, resolution, font environment, and color mode. Never resize only for the final pass. If dimensions differ, correct the canvas or renderer configuration first.

Run a dimension proof before slide authoring: create a blank deck at the chosen canvas, export it with the authoritative renderer, and verify the output width and height. A comparison performed after `sips`, ImageMagick, Pillow, browser scaling, screenshot scaling, or any other resampling is diagnostic only and can never pass the strict gate. If the renderer cannot emit the reference dimensions exactly, change the canvas or renderer contract before reconstruction.

The artifact preview is useful for fast iteration, but it is never the final authority. Always rerender the exported PPTX.

## 3. Prove native feasibility before freezing a blueprint

For Route B, classify every P0/P1 element before user approval:

- `exact_native`: the fixed renderer can reproduce the geometry and style with editable objects;
- `native_renderer_risk`: editable, but requires a renderer proof for fonts, charts, shadows, gradients, or line geometry;
- `minimum_raster`: an independently editable photo, portrait, product render, or complex illustration;
- `contract_conflict`: the requested pixels and required native editability cannot both be achieved.

Create small renderer proofs for every `native_renderer_risk`. A native doughnut chart that must be vertically stretched, a font that is unavailable in the export environment, or an unsupported blur/shadow is a contract conflict until the blueprint changes or the user approves an exception. Do not freeze a blueprint with unresolved conflicts.

## 4. Build in source-pixel coordinates

Use the reference image as the coordinate system. Measure all object boundaries in source pixels and convert them with a single scale:

```text
ppt_x = source_x * slide_width / source_width
ppt_y = source_y * slide_height / source_height
```

Do not round intermediate coordinates independently. Use shared constants for page margins, columns, rows, baselines, panel corners, and repeated gaps.

Reconstruct in this order:

1. background and page furniture;
2. primary panels and dividers;
3. images and complex illustrations;
4. titles and large text;
5. body text and labels;
6. icons, connectors, borders, and fine decoration.

Correct broad structural drift before changing type size or local offsets. A wrong panel origin can make dozens of correct children appear wrong.

## 5. Match background and raster mattes exactly

Sample the page background and each panel matte from empty reference pixels. Preserve gradients, warm or cool whites, and region-specific fills.

Extract each raster as the smallest semantically complete unit. A crop fails when it includes unrelated text, a neighboring icon, a connector owned by another object, or excessive background. For a relationship diagram, separate each person, icon, curve, and independent scene when they need independent placement.

Rebuild information-bearing curves as native connectors, lines, charts, or custom paths. Treat decorative environment line art separately: a semantic-content-free scene plate may be rasterized even when it covers a large region, but it must not contain any foreground or information-bearing object and must never be the complete reference slide. Apply `curves-and-scene-backgrounds.md`.

Use transparency only when the extracted edge is genuinely clean. Otherwise retain the exact source matte and place it over an identical PowerPoint fill. Compare all four crop edges at 200% or greater.

If the page contains low-amplitude paper texture or a gradient, reproduce only that atmosphere as a procedural native gradient or a content-free texture asset. The texture asset must contain no text, icons, panels, or other semantic content. Record it in the asset manifest and media audit.

## 6. Reproduce text by visible ink

Lock the exact string before tuning. Match typeface and weight before font size. Set box position, size, insets, alignment, line spacing, vertical alignment, wrapping, and autofit explicitly.

Use `measure_text_ink.py` to compare visible glyph bounds and line spans. A 1–2 pixel difference is an iteration milestone, not final acceptance. Continue until the full-slide strict diff is zero.

If the source font is unavailable, search installed fonts and compare candidate glyph silhouettes. Do not declare success while font substitution remains. If no editable rendering can produce the reference pixels under the fixed renderer, document that exact blocker instead of claiming 100%.

## 7. Admit raster assets by manifest

Create one asset-manifest entry per retained image:

```json
{
  "asset_id": "s05-user-portrait",
  "semantic_owner": "user portrait",
  "source_bbox_px": [82, 132, 430, 574],
  "target_bbox_px": [82, 132, 430, 574],
  "mode": "matched_matte",
  "underlay_fill": "#F6F3EE",
  "sha256": "...",
  "native_exclusion_reason": "photographic portrait"
}
```

The source box must not include another object's label, border, connector, number, or background panel. After export, unzip the PPTX and reconcile every `ppt/media/` file against the manifest. Missing, composite, duplicate, or unexplained media fails the slide.

## 8. Use the smallest corrective unit

After each failing diff, find its bounding box and identify the smallest object responsible. Correct that object only. Avoid global shifts or broad font changes after the major geometry is stable.

Typical diff patterns:

- a full-width band: wrong canvas, background, divider, or vertical offset;
- repeated rectangles: wrong shared component dimensions or fill;
- text-shaped noise: typeface, size, weight, inset, baseline, or antialiasing mismatch;
- a visible crop rectangle: matte mismatch or oversized crop;
- thin halos: line thickness, transparency, or antialiased edge mismatch;
- several distant islands: a composite raster should have been split into minimum units.

Do not crop a complete row merely because it is faster. Minimum semantic units make localized correction possible and preserve editability.

## 9. Diagnose before correcting

Classify each failed comparison before editing:

- `dimension_or_renderer`: dimensions, renderer, color mode, or resampling differ;
- `background_or_texture`: broad full-slide or panel-wide residuals;
- `typography`: glyph-shaped residuals, baseline drift, substitution, or wrapping;
- `geometry`: panel, rule, connector, chart, or node bounds differ;
- `matte_or_alpha`: crop rectangles, halos, or seams;
- `missing_or_composite_asset`: absent islands or several concepts moving together;
- `layering`: correct objects are obscured or duplicated;
- `native_renderer_limit`: the fixed renderer cannot produce the approved pixels with the required editable object.

A full-slide diff bounding box is not permission to nudge every object. Resolve renderer, canvas, and background first. A small island should lead to one local correction. Preserve a previously validated object unless the diff implicates it.

## 10. Run the two-render loop

For every iteration:

1. export an artifact preview;
2. inspect structure, text wrapping, assets, mattes, and layering;
3. export the PPTX;
4. render the actual PPTX with the fixed renderer;
5. run the strict pixel comparator;
6. inspect the diff image and bounding box;
7. fix the smallest responsible object;
8. rerender and repeat.

Example:

```bash
python scripts/compare_slide_pixels.py \
  frozen-reference.png actual-pptx-render.png \
  --diff-out work/slide-02-diff.png \
  --json-out work/slide-02-metrics.json
```

The command exits `0` only for an exact match. Exit `1` means same-sized images differ. Exit `2` means invalid input or incompatible dimensions.

## 11. Maintain a per-slide ledger

For each page, keep:

- reference hash;
- actual PPTX render hash;
- changed pixel count and percentage;
- MAE and maximum channel delta;
- diff bounding box;
- remaining responsible objects;
- failure class and owner object ID;
- last correction;
- background extraction parameters and texture/scene asset hashes;
- metrics immediately before and after the last correction;
- pass/fail status.

Reset a slide to failing whenever its code, shared theme, font, renderer, or asset changes. Shared edits can invalidate pages that previously passed.

## 12. Exit only at zero

Inspect and compare every page independently. The deck is complete only when every slide reports `exact_match: true` and the editability/media audit passes.

Never write “100% restored,” “zero difference,” “pixel-perfect,” or equivalent language based on visual inspection alone. If zero cannot be achieved, report the exact residual metrics and blocker and keep the deliverable labeled as an approximation.
