# Background-layer extraction protocol

Use this protocol when a frozen reference contains warm/cool paper variation, a subtle gradient, faint room or environmental line art, or cropped assets whose matte must merge into the slide.

## 1. Decompose the background before authoring

Register four independent layers:

1. `native_surface`: the sampled base fill or native gradient;
2. `texture_plate`: content-free paper/noise/color variation;
3. `scene_plate`: one removable environmental region such as a living room or bookshelf;
4. `semantic_objects`: every title, label, chart, timeline, foreground illustration, icon, and data object.

Place them in that order. Never merge a scene plate with a semantic object. Split spatially independent environments into separate plates.

## 2. Extract a content-free texture plate

Run `scripts/extract_content_free_texture.py` against the immutable reference. Supply a measured base color when corner sampling is not representative.

The extractor retains only pixels close to the base surface color. This restores the original low-amplitude paper/gradient field while rejecting dark text, icons, borders, and illustrations. Start conservatively, then tune `--distance` and `--min-channel` from sampled reference pixels.

Do not automatically exclude every semantic bounding box. Large exclusions flatten the background beneath native objects and create broad residual regions. Prefer a strict near-surface color mask across the full canvas. Add `--exclude-rect` only where light semantic pixels survive the mask or a photographic region has colors indistinguishable from the surface.

Treat the extracted image as a texture layer, not as visual content. It may span the canvas only when it contains no readable or reconstructable information.

## 3. Audit texture contamination

Before admitting the texture plate:

- render it alone over a high-contrast checkerboard and over the sampled base fill;
- inspect it at 200% or greater;
- verify that no word, number, icon, chart, circle, connector, foreground figure, or panel boundary is readable;
- inspect the alpha bounding box and opaque-pixel ratio;
- compare suspicious regions with the semantic-object inventory;
- record the extraction parameters and SHA-256 in the asset manifest.

If information remains visible, lower the color-distance threshold, raise the minimum-channel threshold, or exclude only the smallest contaminated rectangle. Never solve contamination by covering it with a later native object.

## 4. Extract environmental scene plates

Treat faint room, office, city, laboratory, or landscape line art as a `scene_plate` only when it is a single atmospheric environment with no information-bearing content.

For each plate:

- crop to the smallest independently movable environment region;
- remove titles, subtitles, timelines, foreground people/products, circular scene illustrations, captions, and data;
- preserve the original line color and baked opacity;
- use transparency only when the antialiased strokes remain clean;
- otherwise retain the sampled regional matte and reproduce the same underlay fill;
- align the plate by several visible anchors, not only by its outer rectangle.

When the page contains left and right environments, use separate assets such as `left-living-room` and `right-bookshelf`. A single full-width crop is not a valid shortcut.

## 5. Keep foreground illustration units separate

A scene circle, product, person, device, or event illustration in front of the environment is a semantic asset, not part of the scene plate. Crop one minimum semantic unit per object. Keep its date, caption, circle border, timeline node, arrow, and explanatory text native whenever feasible.

Transparent isolated assets must not retain a rectangular matte. Matte-backed assets must use the exact sampled underlay. Inspect every edge for halos.

## 6. Measure improvement without relaxing acceptance

Record pixel metrics before and after each background-layer change:

- `changed_pixels` and `changed_pct`;
- `mae` and `max_channel_delta`;
- diff bounding box;
- extraction parameters;
- responsible layer and object IDs.

An improved percentage proves only that the iteration helped. It is not acceptance. Pixel-perfect mode still requires `changed_pixels = 0` and `max_channel_delta = 0` on the actual PPTX render.

## 7. Diagnose residuals after background recovery

After the texture and scene layers align, classify remaining diff islands:

- glyph-shaped residuals: font family, font file, weight, hinting, text inset, baseline, or renderer antialiasing;
- thin line halos: stroke width, dash phase, cap/join, transparency, or native renderer antialiasing;
- rectangular patches: incorrect matte, oversized crop, or missed texture region;
- missing faint strokes: scene mask threshold too strict or scene plate cropped too tightly;
- broad low-amplitude residual: base color, gradient, color management, or texture threshold mismatch.

Test fonts and line styles in isolated renderer proofs. If the frozen renderer cannot reproduce the approved pixels with editable objects, register `native_renderer_limit` and report the exact residual metrics instead of claiming a pass.
