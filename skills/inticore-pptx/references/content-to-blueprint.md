# Content-to-blueprint protocol

Use this protocol only when the user has content but no approved slide image. The output of this stage is a user-approved full-slide bitmap design reference, not a PPTX and not a background image for the final PPTX.

## 1. Build the content lock

Before blueprint generation, record the exact content that must survive reconstruction:

- slide number and role;
- title, subtitle, body copy, labels, captions, footnotes, sources, and page number;
- exact figures, units, periods, table rows/columns, chart categories, and series;
- required diagrams, panels, callouts, timelines, images, logos, and SO WHAT statements;
- language and allowed foreign terms;
- items that may be visually abbreviated in the blueprint but must be complete in PPTX;
- unresolved or illegible content that requires the user rather than invention.

Store this as UTF-8 JSON or Markdown under the temporary build directory. Treat the user's wording and supplied facts as immutable. Generated imagery is not a source of truth.

Before finalizing an agent-authored title, read and apply `slide-title-system.md`. Use a direct topic title such as `市场分析`, `用户痛点`, or `市场规模与发展趋势`. Move the page's judgment or conclusion into the subtitle, chart title, key metric, or insight box. Once the title enters the content lock, preserve it exactly.

## 2. Choose the visual-direction path

If the user supplied a specific template, brand guide, or visual reference, derive one visual system from it and generate the first full-slide prototype.

If no style is fixed, generate three independent 16:9 prototypes using the same representative content. Choose three meaningfully different directions from the following vocabulary; these are flexible design dimensions, not fixed palettes:

- structured consulting: dense grid, restrained rules, analytical hierarchy;
- editorial premium: strong typographic contrast, deliberate negative space, refined image treatment;
- technical system: modular architecture, precise connectors, cool functional surfaces;
- warm human: softer surfaces, approachable illustration or photography, calm hierarchy;
- financial precise: compact tables, direct labels, conservative numeric emphasis;
- brand narrative: expressive hero composition with disciplined supporting evidence.

Change more than color. Vary grid, hierarchy, visual weight, chart language, surface system, image behavior, and spacing. Keep information content and density comparable so the user evaluates design rather than different content.

Show each prototype as a separate full-size image in the conversation. A contact sheet, file list, HTML page, URL, or text description does not satisfy the selection gate. Stop and ask the user to select or revise a direction.

Before prompting the selected blueprint generator, read `visual-enhancement-system.md`. Select only the chart treatments and background-atmosphere devices that materially support the page. These are design options, not mandatory decorations. Route A remains fidelity-first: never introduce them when directly reconstructing a supplied image unless the user explicitly asks for redesign.

## 3. Lock the selected visual system

Record:

- 16:9 canvas size and safe margins;
- column/row grid and major alignment anchors;
- page, panel, card, table, footer, and image-matte colors;
- title/body/label/metric/source typography hierarchy;
- font character: geometric, humanist, serif, grotesk, condensed, etc.;
- line weights, corner radii, shadows, dividers, and spacing rhythm;
- icon family and stroke/fill behavior;
- chart colors, axes, labels, legends, annotations, and data emphasis;
- chart archetype, conclusion-led title, highlight series/data point, de-emphasis treatment, direct-label strategy, and native reconstruction plan;
- background atmosphere recipe, intensity, protected content zones, and fallback flat fill;
- header, footer, source, page-number, and section-marker system;
- intended information density and white-space behavior;
- complex visual regions likely to remain as local raster assets.

Do not allow later pages to drift to another palette, grid, icon language, chart language, or surface system.

## 4. Construct each blueprint prompt

Use the blueprint capability selected by the runtime adapter. Generate a complete full-slide bitmap, not a wireframe or component collage. Use one generation per slide or per revision. If no image generator exists, use the portable SVG/HTML/PPTX composition fallback and render it as a full-slide PNG.

Use this prompt scaffold and omit irrelevant fields:

```text
Use case: productivity-visual
Asset type: full-slide PowerPoint visual blueprint, one complete 16:9 slide
Primary request: design slide <N> from the locked content below
Target audience and purpose: <audience; decision or communication goal>
Canvas: exact 16:9 landscape; full-bleed slide; safe margins <values>
Locked visual system: <palette, surfaces, grid, typography character, icon and chart language>
Chart treatment: <consulting / minimal / dark-tech / editorial infographic / big-number conclusion / waterfall / time series / comparison bars / radar / matrix; conclusion title; highlight and de-emphasis rules>
Background atmosphere: <none or one restrained recipe; low-intensity gradient/grid/lines/glow/texture/numerals/corner accent/page rule/noise>
Page role: <cover / argument / comparison / process / data / conclusion>
Content hierarchy: <title, primary message, supporting modules, footnote>
Title behavior: direct topic label; normally one line; conclusion belongs in subtitle/chart title/insight box
Required components: <complete component list and relative importance>
Layout geometry: <columns, rows, proportions, anchors, reading order>
Text (verbatim): <exact locked copy, labels, numbers, units, sources>
Image or illustration treatment: <only if required>
Editability plan: reserve clean regions for native text, tables, charts, shapes, and connectors
Constraints: one slide only; preserve all required components and information density; no added facts; no invented logos; no watermark; no montage; no multiple slides; no visible execution metadata
Avoid: generic dashboard cards, low-fidelity wireframe, HTML screenshot appearance, random English, tiny decorative pseudo-text, excessive rounded cards, unrelated imagery
```

Quote important strings and numbers verbatim. Generated text may still be imperfect; assess it only for approximate text length, wrapping, placement, hierarchy, and visual balance. The frozen content lock remains authoritative.

## 5. Evaluate each generated blueprint

Reject and regenerate when any of these occurs:

- more than one slide appears in the image;
- the result is a contact sheet, device mockup, web dashboard, wireframe, or low-fidelity skeleton;
- required panels, charts, tables, notes, sources, or conclusions are missing;
- information density is materially lower than the content plan;
- the palette, grid, surface system, typography character, icon language, or chart language drifted;
- layout is visually attractive but cannot plausibly be reconstructed with editable PowerPoint objects;
- visible text is in the wrong language beyond allowed foreign terms;
- extra claims, metrics, logos, or decorative content were invented;
- the page has no clear editable text regions or component boundaries;
- a newly authored page title reads like a sentence, combines several claims, duplicates the conclusion, or fails to identify the page topic directly;
- the design relies on a single full-page illustration that would force rasterizing the final slide.
- charts use default-office styling, excessive colors, redundant legends, meaningless gridlines, or labels detached from their data;
- decorative background devices compete with text, charts, diagrams, or footnotes, or would require rasterizing editable content;

## 6. Revise with invariants

For user feedback, edit the existing blueprint rather than starting over whenever possible. State the requested change and repeat invariants:

```text
Change only: <specific requested change>.
Keep unchanged: canvas, content regions, all approved copy/data, visual system, component count, proportions, alignment anchors, page furniture, and every unmentioned element.
```

Show the revised full slide. Do not treat silence or a vague positive reaction as approval. Require explicit approval such as “确认、锁定、按这个做 PPT”.

## 7. Approval boundary

After explicit approval:

- copy the approved images into the temporary project workspace;
- create a frozen handoff manifest with SHA-256 hashes;
- do not run the blueprint generator again during reconstruction;
- do not alter layout, palette, component type, or content hierarchy in the PPTX stage;
- if a design change is requested, version the blueprint, regain approval, and refreeze.

Read `blueprint-freeze-and-handoff.md` next.
