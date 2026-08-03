# Reconstruction patterns

## Classification table

| Reference element | Preferred PowerPoint object |
|---|---|
| Headline, body, labels, footnotes | Text box |
| Table cells and headers | Native table or aligned native rectangles + text |
| Borders, separators, axes | Native lines |
| Cards, badges, stages, arrows | Native shapes |
| Timeline and process flow | Native connectors first, then nodes and labels |
| Relationship curve attached to nodes | Native curved connector |
| Fixed trajectory, bracket, boundary, or arbitrary open curve | Native custom path with dense editable line segments |
| Donut/bar/line chart with readable data | Native chart |
| Simple line icon | Native shape or stable monochrome symbol |
| Photo, product render, detailed portrait | Tightly cropped independent image |
| Complex, faint, content-free room/environment line art | Minimum background scene plate or native custom paths |
| Full slide reference | Never embed |

## Dense tables

Measure the outer table bounds, header height, column widths, and row heights before adding content. Build grid lines consistently and use one text-style function for headers and one for cells. Verify every cell for wrapping after actual PPTX rendering.

## Timelines and process diagrams

Measure a shared baseline and node spacing. Create all arrow connectors before nodes. Keep node diameters, number-label positions, arrowheads, and caption baselines consistent. Use repeated helper calls rather than manually varying coordinates.

## Portrait and product pages

Crop portraits and products separately. Keep text, labels, metrics, financing bars, founder information, QR placeholders, and dividers native. A crop may include natural photographic background needed for edge blending, but it must not contain editable slide copy.

Before placing each crop, sample its corner and edge matte and reproduce that region's source fill beneath it. Do not default cards to pure white. If the crop spans a gradient or texture, either preserve a sufficiently large local background patch behind the subject or isolate the subject with clean transparency; verify the choice on the rendered PPTX.

## Icon-heavy pages

Prefer simple native outlines or stable monochrome characters. Avoid emoji because PowerPoint, LibreOffice, and artifact previews can substitute colored glyphs. If an exact complex icon is essential, crop or source it as an independent icon asset and document it.

## Charts and numeric graphics

Use native charts when categories and values are readable. When the reference is a highly styled infographic rather than a conventional chart, rebuild bars, labels, axes, legends, and annotations as separate native objects. Preserve the displayed values exactly.

For approved Route B chart designs, follow `visual-enhancement-system.md`. Preserve the approved conclusion-led title, highlight/de-emphasis hierarchy, direct labels, palette size, and chart archetype. Prefer native charts when their formatting is stable; use native shapes when exact infographic composition matters more. Never fall back to the default PowerPoint chart theme.

## Background atmosphere

Rebuild approved atmosphere with native fills, gradients, lines, translucent shapes, text, or page furniture whenever practical. Keep it behind all information-bearing objects and preserve the approved low intensity. Use a local raster texture only for subtle paper grain or noise that cannot be reproduced reliably, and keep it independent from text, charts, diagrams, and other editable content. Route A must reproduce only the atmosphere visible in the supplied reference.

For decorative environment line art, use `curves-and-scene-backgrounds.md`. A large scene plate is allowed only when it is semantic-content-free and excludes every title, label, timeline, foreground object, chart, and data mark. Split spatially independent environments instead of retaining one full-slide background screenshot.

## Fidelity hierarchy

Resolve mismatches in this order:

1. missing or changed content;
2. geometry and alignment;
3. typography and wrapping;
4. background/matte continuity, color, and line weight;
5. icon detail and decorative polish.

## Approved generated blueprints

Treat the approved bitmap as a geometric and stylistic specification, never as a factual source or final background. Use the frozen content lock for all editable copy and data. Preserve the blueprint's component types: do not replace a matrix with cards, a timeline with bullets, or a continuous diagram with unrelated boxes merely because the substitute is easier to author.

If the blueprint generator rendered text incorrectly, place the correct locked text into the same intended region and match the visible line count, hierarchy, alignment, and approximate wrapping. If the correct text cannot fit without materially changing the approved layout, return to the blueprint stage instead of silently shrinking it below the intended semantic level.
