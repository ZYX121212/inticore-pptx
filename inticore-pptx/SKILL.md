---
name: inticore-pptx
description: Generate a user-approved full-slide visual blueprint with ImageGen and then recreate it, or directly recreate a supplied PNG/JPG/WebP/screenshot, as a native editable PowerPoint PPTX. Use for 内容先出视觉稿再做PPT, ImageGen设计稿转PPT, 图片转PPT, 截图转PPT, 1:1重制PPT, 原生可编辑PPT, editable PPTX, or when the user rejects a full-slide background image. Preserve approved wording, layout, dimensions, colors, hierarchy, tables, timelines, diagrams, borders, icons, people information, and photographic assets without adding interpretation, rewriting, deleting, or cropping content.
---

# Inticore PPTX

Create or accept a full-slide visual reference, freeze it after user approval, and rebuild each page as editable PowerPoint objects. Use raster images only for inherently photographic or highly detailed illustration assets.

## Route the request

Choose exactly one entry route:

- **Route A — supplied image:** The user already supplied a slide image or screenshot. Treat it as the approved reference and begin reconstruction unless the user asks to redesign it.
- **Route B — content to blueprint:** The user supplied content, documents, notes, data, or a concept but no approved slide image. Use the ImageGen skill to create full-slide visual blueprints, obtain explicit user approval, freeze the approved blueprints, and only then begin reconstruction.

For Route B, read [references/content-to-blueprint.md](references/content-to-blueprint.md) completely before generating any image. After approval, read [references/blueprint-freeze-and-handoff.md](references/blueprint-freeze-and-handoff.md) completely before creating the PPTX. Use the bundled prompts, visual-direction system, approval gates, and handoff records as the complete blueprint workflow.

## Required companion workflow

Use the available Presentations skill for every PPTX task. Read its complete instructions and required artifact-tool documentation before creating files. Follow its export, speaker-note, render, inspection, and overflow-testing requirements.

## Non-negotiable contract

- Never insert the complete reference image as the slide background or a full-slide image.
- Do not add explanations, visual inventions, rewritten copy, inferred content, or stylistic improvements.
- Do not omit, shorten, correct, translate, or paraphrase visible text.
- Keep text editable. Build tables, borders, arrows, timelines, containers, badges, simple icons, and diagrams as native PowerPoint objects.
- Use independent raster assets only for photographs, product renders, portraits, detailed illustrations, or textures that cannot reasonably be recreated as native objects.
- Treat each retained raster as the smallest semantically complete editable unit. A unit must be independently movable, resizable, replaceable, and removable without changing an unrelated neighboring concept. Never retain a full row, timeline strip, multi-panel collage, or grouped illustration band when it can be split into independent milestone, person, product, scene, or icon-level assets.
- Crop raster assets tightly from the source so they do not contain unrelated text, lines, icons, or neighboring panels.
- Match the source aspect ratio, positions, sizes, colors, alignment, layering, and whitespace as closely as practical.
- In Route B, never start PPTX reconstruction until the user explicitly approves the displayed full-page blueprint or blueprints.
- After approval, do not reinterpret, improve, simplify, or regenerate the layout. Treat the frozen blueprint and content lock as the only design specification.
- ImageGen output defines composition and visual language, not factual truth. Reconstruct every word, number, table value, label, and source from the approved content lock rather than trusting rasterized ImageGen text.

## Workflow

### 0. Complete Route B blueprint design when required

Skip this step only for Route A.

1. Build an exact content lock from user-provided material. Separate immutable copy/data from design choices. Do not invent facts or fill evidence gaps.
2. If the user supplied a sufficiently specific brand guide, template, or visual reference, use it. Otherwise generate three distinct full-slide 16:9 visual-direction prototypes using the same representative content and show all three images directly in the conversation.
3. Stop for user selection or revision. Do not generate the final deck or PPTX yet.
4. Lock the chosen visual system: canvas, grid, surface colors, typography hierarchy, icon language, chart language, margins, spacing rhythm, page furniture, and target density.
5. Generate one complete 16:9 ImageGen blueprint per slide. Generate separate images, never a contact sheet or montage. Display every blueprint directly to the user.
6. Apply requested changes as targeted ImageGen edits while preserving all unmentioned elements. Repeat until the user explicitly approves the blueprint set.
7. Freeze the approved images, prompts, content locks, component inventories, editable-text regions, raster-only candidates, and SHA-256 hashes. Run `scripts/freeze_blueprint.py` to create the immutable handoff manifest.
8. Begin reconstruction only from this frozen package. If the user later requests a design change, return to the blueprint stage, create a new version, obtain approval again, and refreeze.

### 1. Inspect the reference

Open the approved image at original resolution. For Route B, verify that its SHA-256 matches the frozen handoff manifest before measuring it. Record its pixel dimensions and use that aspect ratio for the slide canvas. Identify all visible text and structural regions before writing code.

Sample the actual background and panel fills from several empty pixels in the reference. Do not assume that an apparently white page is `#FFFFFF`: many references use warm white, cool white, paper texture, subtle gradients, or region-specific mattes. Define shared `BG`, `PANEL_BG`, and other region-fill constants from these measurements before placing any cropped assets.

Read [references/background-and-matte.md](references/background-and-matte.md) whenever the page contains cropped raster assets or any near-white background. Use `scripts/sample_matte.py` to record source-region colors and crop-edge colors instead of relying on visual judgment alone.

Create an object inventory:

- editable text boxes;
- native shapes, rules, borders, arrows, tables, charts, timelines, and callouts;
- repeated components and alignment grids;
- raster-only photographic or illustration assets;
- foreground/background layering relationships.

Read [references/reconstruction-patterns.md](references/reconstruction-patterns.md) when the page contains dense tables, workflows, portraits, product imagery, charts, or complicated icon systems.

### 2. Transcribe exactly

For Route A, transcribe every visible word, number, punctuation mark, footnote, header, and label exactly as shown. Zoom or crop the source for inspection when text is small. Do not silently guess illegible copy; ask only when the source truly cannot resolve it.

For Route B, use the frozen content lock as the authoritative text and data source. Use the blueprint only to determine geometry, hierarchy, wrapping intent, styling, and component relationships. ImageGen spelling or numeric artifacts must never overwrite the content lock.

Preserve visible spaces around quotation marks, separators, Latin text, numbers, and Chinese punctuation. Compare the source string and authored string character by character before layout tuning; typography cannot compensate for missing or added characters.

Read [references/typography-and-text-fit.md](references/typography-and-text-fit.md) for every dense slide or whenever the reference and rendered text differ in width, weight, baseline, or line spacing. Use `scripts/measure_text_ink.py` to compare rendered ink bounds and per-line row spans.

### 3. Establish geometry

Use the source pixel coordinate system as the reconstruction coordinate system whenever possible. Set the PowerPoint slide size to the source image width and height or an exact proportional equivalent.

Measure major regions first, then nested objects:

1. page margins, title, header, and footer;
2. primary columns, panels, and tables;
3. internal rows, dividers, nodes, and labels;
4. icons, image crops, fine rules, and decorative details.

Prefer shared constants and helper functions for repeated typography, shapes, rules, and cells.

Treat the visible glyph bounds as the target, not merely the text-box rectangle. Measure the source text's ink bounding box, line tops, line bottoms, and line-to-line intervals. Record font family, explicit typeface, font size, weight, alignment, text-box insets, line spacing, vertical alignment, wrapping, and autofit as independent parameters.

### 4. Prepare raster-only assets

Crop photographs, portraits, product renders, and complex illustrations into separate files under the temporary build directory. Inspect every crop at full size.

Before cropping, define the asset boundary by semantic ownership rather than rectangular convenience. Ask: “If the user moves or replaces this object, should any neighboring concept move with it?” If the answer is no, split them. For timelines and process diagrams, create one raster asset per milestone or scene; keep dates, captions, connectors, baselines, arrows, containers, and labels as separate native PowerPoint objects. For comparison layouts, create one asset per person, product, or side. A single strip containing several otherwise independent illustrations fails the editable-object requirement even when it contains no text.

After building the PPTX, inspect `ppt/media/` and verify that no composite row or full-region raster survived. The media count and filenames should correspond to the documented minimum semantic units. Record any justified exception in `source-notes.txt`.

Reject a crop when it includes neighboring words, rules, icons, or excessive page background. Adjust the crop or use an appropriate image-editing workflow when clean isolation is impossible.

For every retained crop, sample its empty corner and edge pixels and compare them with the PowerPoint fill directly underneath it. The crop matte and underlying slide/card fill must match closely enough that no rectangular boundary is visible. Prefer transparency for a genuinely isolated object; otherwise preserve the source-region matte and reproduce that exact matte in PowerPoint. Never place a warm-white crop on a pure-white card, or vice versa.

Treat anti-aliased edge halos separately from the crop's broad matte. Removing a background is acceptable only when the subject edge remains clean at full size; otherwise retain the original matte and match the PowerPoint region to it. Do not recolor photographic pixels to force a match.

Document every retained raster asset in `source-notes.txt` and the slide's `[Sources]` speaker-notes block.

### 5. Rebuild with native objects

Implement the slide in a JavaScript ES module using `@oai/artifact-tool` as required by the Presentations skill.

Set `typeface` explicitly for every shared text style. Do not rely only on `fontFamily` or an application default. Set text-box insets explicitly; default PowerPoint/artifact-tool insets can shift visible glyphs by roughly 10 pixels even when the object coordinates are correct. Use `autoFit: "none"` during fidelity reconstruction so automatic shrinking does not hide a typography mismatch.

Use this priority order:

1. native text boxes for all text;
2. native PowerPoint tables when the reference is tabular, or precisely aligned native cell rectangles when fidelity requires it;
3. native lines, shapes, connectors, and simple symbols for diagrams and icons;
4. native charts when the reference represents data and the data values are readable;
5. independent cropped images only for raster-only assets.

Create connectors before diagram nodes so arrows remain behind nodes. Keep foreground object order consistent with the reference.

### 6. Preview and correct

Export a preview PNG from artifact-tool and inspect it at full-slide size. Compare it with the reference for:

- unexpected text wrapping;
- font substitution;
- missing or changed words;
- incorrect line thickness or color;
- image crops containing foreign content;
- visible rectangular mattes or halos around cropped assets;
- background/panel fills that were assumed rather than sampled from the source;
- panel, column, row, and baseline drift;
- broken layering or hidden objects;
- inconsistent repeated objects.
- text ink bounds that differ from the source despite matching text-box coordinates;
- incorrect text-box insets, line spacing, baseline positions, or font fallback;

Inspect cropped assets at 200% or greater. Sample pixels immediately outside each crop boundary in the rendered preview and compare them with the crop's empty edge pixels. Correct the PowerPoint fill, crop bounds, transparency, or layering whenever a rectangular seam remains.

For each primary title and representative body block, compare the preview's ink bounding box and line spans with the reference. Target approximately 1–2 pixels of positional difference at source resolution. If the exact font is unavailable, test installed candidates and choose by glyph silhouette, weight, ink width, and ink height before adjusting font size. Do not use font size alone to conceal a wrong typeface.

Replace unstable emoji with native shapes, plain text symbols, or isolated icon assets. Never accept a system emoji that changes color or appearance during export.

### 7. Validate the actual PPTX

Render the exported PPTX with the Presentations skill's rendering tool, inspect the rendered slide individually, and run the slide overflow test. Fix all unintended clipping, overlap, wrapping, or displacement before delivery.

Repeat the matte comparison against the actual PPTX render, not only the artifact preview. Office/LibreOffice export can expose seams that were not obvious in the construction preview.

Repeat the typography comparison against the actual PPTX render because font substitution and text metrics can change during export. Recheck titles for one-line fit and body blocks for every line's baseline interval.

Use [references/qa-checklist.md](references/qa-checklist.md) for the final pass.

### 8. Deliver cleanly

Place only the final PPTX in the user-facing output directory. Keep previews, inspection NDJSON, crop files, scripts, and rendered QA images in the temporary work directory.

State briefly that the deck is native/editable, that the complete reference or blueprint image was not embedded, and that rendering and overflow checks passed. Cite the final PPTX exactly once.
