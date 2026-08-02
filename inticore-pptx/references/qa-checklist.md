# Final QA checklist

## Blueprint approval and integrity (Route B only)

- Every slide has a complete 16:9 blueprint displayed to and explicitly approved by the user.
- The frozen manifest has `approval_status: "approved"` and each blueprint/content-lock SHA-256 matches the files used for reconstruction.
- The PPTX stage did not regenerate, reinterpret, simplify, or redesign an approved blueprint.
- Exact copy, figures, units, table values, chart values, labels, and sources come from the frozen content lock rather than ImageGen text.
- Every P0/P1 visible element is registered and checked against its blueprint bounding box.
- Any post-approval design change created a new blueprint version and received renewed approval.

## Content

- Every visible source word, number, punctuation mark, label, and footnote is present.
- No text was rewritten, corrected, translated, summarized, or added.
- No panel, table row, timeline stage, legend, footer, or callout is missing.

## Editability

- All text is editable.
- Tables, borders, arrows, timelines, containers, and simple icons are native objects.
- The complete source image is not present as a full-slide image or background.
- Raster images are limited to photos, product renders, detailed portraits, or complex illustrations.

## Visual fidelity

- Slide aspect ratio matches the source.
- Major regions, margins, columns, rows, and baselines align with the source.
- Font size, weight, color, alignment, and line spacing are close to the source.
- Exact visible spaces and punctuation are preserved, including spaces around quotation marks and separators.
- Primary titles and representative body blocks were compared by rendered ink bounds, not only by text-box bounds.
- Text styles specify an explicit typeface, horizontal insets, autofit behavior, and line spacing where multiline text requires it.
- Multiline blocks match the source's first-line position, per-line interval, and final-line position.
- Rules, borders, fills, arrowheads, and corner radii are consistent.
- Raster crops are sharp and contain no neighboring text or unrelated objects.
- Page and panel fills were sampled from the source rather than assumed to be pure white.
- Shared slide code uses named background constants such as `BG` and `PANEL_BG`; repeated near-white literals were not chosen independently.
- Each raster crop's empty corner/edge RGB matches the PowerPoint fill beneath it; no rectangular matte, halo, or color seam is visible.
- Matte matching was checked on the actual rendered PPTX at 200% or greater, including crop corners and all four edges.
- Layering matches the source.

## Technical validation

- Artifact preview was inspected at full size.
- Actual exported PPTX was rendered and inspected at full size.
- No unexpected text wrapping or font substitution remains.
- No object is clipped, overlapped unintentionally, or outside the slide canvas.
- Overflow test passes.
- `[Sources]` speaker notes document the supplied reference and retained raster assets.
- Only the final PPTX remains in the user-facing output directory.
