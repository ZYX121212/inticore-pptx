# Final QA checklist

## Blueprint approval and integrity (Route B only)

- Every slide has a complete 16:9 blueprint displayed to and explicitly approved by the user.
- The frozen manifest has `approval_status: "approved"` and each blueprint/content-lock SHA-256 matches the files used for reconstruction.
- The PPTX stage did not regenerate, reinterpret, simplify, or redesign an approved blueprint.
- Exact copy, figures, units, table values, chart values, labels, and sources come from the frozen content lock rather than generated-image text.
- Every P0/P1 visible element is registered and checked against its blueprint bounding box.
- Every P0/P1 element has a resolved native-feasibility class; no `contract_conflict` remains and every `native_renderer_risk` has an authoritative-renderer proof.
- Any post-approval design change created a new blueprint version and received renewed approval.
- Every newly authored page title is a direct topic label that identifies the page immediately; explanatory claims are placed in subtitles, chart titles, metrics, or insight boxes.
- Page titles are normally one line, do not read like paragraphs, and do not duplicate chart takeaways or `SO WHAT` statements.
- User-supplied or locked title wording remains unchanged unless the user explicitly approved an edit.

## Content

- Every visible source word, number, punctuation mark, label, and footnote is present.
- No text was rewritten, corrected, translated, summarized, or added.
- No panel, table row, timeline stage, legend, footer, or callout is missing.

## Editability

- All text is editable.
- Tables, borders, arrows, timelines, containers, and simple icons are native objects.
- The complete source image is not present as a full-slide image or background.
- Raster images are limited to photos, product renders, detailed portraits, or complex illustrations.
- Every retained raster is the minimum semantic unit and is independently movable without carrying another concept's text, border, connector, or label.
- Every `ppt/media/` file maps to exactly one asset-manifest entry; no unexplained, duplicate, full-row, full-region, or full-slide raster remains.
- Every information-bearing curve is an editable connector, line, chart, or custom path unless an explicit native-renderer limitation is recorded.
- Curved connectors are used only when endpoint attachment is intended; fixed silhouettes use custom paths rather than PowerPoint's automatic connector routing.
- Every large background scene plate is semantic-content-free, independently removable, placed behind all information, and passes contamination inspection.

## Visual fidelity

- For 1:1/100% requests, every slide's actual PPTX render has the same pixel dimensions as its frozen reference and passes strict comparison with `changed_pixels = 0`, `changed_pct = 0`, `mae = 0`, and `max_channel_delta = 0`.
- Neither the reference nor authoritative render was resized, resampled, screenshot-scaled, cropped, or padded for the passing comparison.
- A per-slide diff ledger and diff image were produced; no montage, average score, SSIM score, or visual judgment was used as the final acceptance gate.
- The render used for the passing comparison came from the exported PPTX under the fixed renderer contract, not from an authoring-backend preview.
- No full-slide or full-region reference raster was used to manufacture a passing pixel result.
- Slide aspect ratio matches the source.
- Major regions, margins, columns, rows, and baselines align with the source.
- Font size, weight, color, alignment, and line spacing are close to the source.
- Exact visible spaces and punctuation are preserved, including spaces around quotation marks and separators.
- Primary titles and representative body blocks were compared by rendered ink bounds, not only by text-box bounds.
- Text styles specify an explicit typeface, horizontal insets, autofit behavior, and line spacing where multiline text requires it.
- Multiline blocks match the source's first-line position, per-line interval, and final-line position.
- Rules, borders, fills, arrowheads, and corner radii are consistent.
- Raster crops are sharp and contain no neighboring text or unrelated objects.
- Each asset manifest records semantic owner, source/target box, SHA-256, alpha/matte mode, underlay fill, and native-exclusion reason.
- Page and panel fills were sampled from the source rather than assumed to be pure white.
- Shared slide code uses named background constants such as `BG` and `PANEL_BG`; repeated near-white literals were not chosen independently.
- Each raster crop's empty corner/edge RGB matches the PowerPoint fill beneath it; no rectangular matte, halo, or color seam is visible.
- Matte matching was checked on the actual rendered PPTX at 200% or greater, including crop corners and all four edges.
- Layering matches the source.
- Approved charts preserve their conclusion-led titles, key-data emphasis, muted context, direct labels, limited palette, and selected chart archetype; no default PowerPoint chart styling remains.
- Native charts passed a renderer proof for plot-area bounds, internal margins, aspect behavior, labels, colors, and geometry before full-slide authoring.
- Background atmosphere stays behind content, remains low intensity, and does not reduce text, chart, diagram, source-note, or footnote legibility.
- Decorative room/environment scenes preserve their visible anchor points, line opacity, and regional matte without containing foreground text, timelines, charts, labels, or data.
- No optional aesthetic enhancement was introduced after blueprint approval or added to a fidelity-only Route A reconstruction.

## Technical validation

- Artifact preview was inspected at full size.
- Actual exported PPTX was rendered and inspected at full size.
- `scripts/compare_slide_pixels.py` exited successfully for every slide in strict mode.
- Reference hashes, render hashes, metrics, renderer, and output dimensions are recorded in the QA ledger.
- The blank-deck dimension proof matches the frozen exact output dimensions.
- Every failing iteration records a failure class and smallest responsible object ID; full-slide residuals were resolved at renderer/canvas/background level before local tuning.
- No unexpected text wrapping or font substitution remains.
- No object is clipped, overlapped unintentionally, or outside the slide canvas.
- Overflow test passes.
- `[Sources]` speaker notes document the supplied reference and retained raster assets.
- Only the final PPTX remains in the user-facing output directory.
