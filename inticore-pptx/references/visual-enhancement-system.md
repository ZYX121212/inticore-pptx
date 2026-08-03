# Visual enhancement system

Use this reference only during Route B blueprint design, or when the user explicitly requests a redesign of a supplied slide. These choices improve appearance without changing meaning. Once the user approves a blueprint, freeze them and reconstruct them faithfully; never add a second beautification pass during PPTX production.

## Chart visual directions

Choose the direction that best matches the message and data structure:

| Direction | Best use | Visual behavior |
|---|---|---|
| Consulting report | decision support and business analysis | disciplined grid, restrained palette, precise annotations |
| Minimal data | one clear pattern or comparison | generous whitespace, thin axes, few marks |
| Dark technology | technical or AI narrative | dark field, high-contrast key series, restrained glow |
| Editorial infographic | explanatory or magazine-like story | typographic hierarchy, annotated visual sequence |
| Big-number conclusion | one decisive metric | oversized metric, short conclusion, minimal supporting chart |
| Waterfall | contribution and bridge analysis | start/end emphasis, muted intermediate steps |
| Time series | trend, inflection, forecast | direct endpoint labels, event annotations, forecast distinction |
| Comparison bars | category or option comparison | sorted bars, direct values, one highlighted winner or gap |
| Radar | multidimensional profile | few dimensions, readable labels, one primary profile plus muted benchmark |
| Matrix | portfolio, priority, positioning | meaningful axes, sparse quadrants, highlighted priority items |

Apply all of these rules:

1. Use the conclusion as the chart title. Avoid neutral titles such as “Sales chart” when the evidence supports a precise takeaway.
2. Delete gridlines, axes, ticks, legends, and borders that do not help interpretation.
3. Emphasize only the key series, point, interval, category, or gap. Render context data in one muted neutral family.
4. Place labels beside the relevant data whenever space allows. Avoid distant legends and back-and-forth eye movement.
5. Limit functional chart colors: normally one accent, one neutral family, and one warning/contrast color only when semantically necessary.
6. Preserve exact values, units, periods, categories, series, zero baselines, and uncertainty/forecast distinctions from the content lock.
7. Avoid 3D effects, decorative gradients inside data marks, heavy shadows, crowded markers, pseudo-precision, and default PowerPoint themes.
8. Choose a reconstruction path before approval: native chart for stable conventional charts; native shapes and text for highly styled infographic charts.

Do not use radar charts when dimensions are numerous or incomparable. Do not use matrices without meaningful axes. Do not force a chart type merely for variety.

## Restrained background atmosphere

Use zero, one, or at most two compatible devices on a slide. Keep them subordinate to content:

- extremely light gradient;
- warm paper white;
- fine grid;
- pale geometric lines;
- localized glow;
- faint data texture;
- oversized low-opacity numeral;
- brand-color corner accent;
- thin page-edge rule;
- subtle noise.

Intensity constraints:

- Keep decorative contrast low enough that it is not read as content.
- Keep atmosphere out of dense text, chart-label, table, source-note, and footnote zones.
- Prefer broad, slow tonal changes over visible bands or strong vignettes.
- Use geometry or numerals only when they reinforce the page topic or hierarchy.
- Keep noise and texture extremely subtle; never let them reduce small-text legibility.
- Use brand accents as page furniture, not as competing focal points.
- Provide a flat-fill fallback whenever the effect may render inconsistently across PowerPoint engines.

Avoid full-slide stock textures, strong glassmorphism, neon bloom, busy patterns, multiple unrelated glows, high-opacity giant text, and decorative elements that cross data marks or body copy.

## Approval and reconstruction lock

Record the selected chart direction and background recipe in the visual-system lock. After approval:

- do not switch chart archetype, emphasis logic, or label strategy;
- do not add new gradients, grids, textures, glow, numerals, accents, or page rules;
- reconstruct atmosphere with native objects where practical;
- retain raster only for an independently editable subtle texture or noise layer;
- verify actual PPTX rendering for contrast, seams, banding, and chart-label legibility.
