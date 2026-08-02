# Typography and text-fit protocol

Use this protocol when reconstructing any prominent title, dense body block, table, timeline label, or text whose rendered style does not match the reference.

## 1. Lock the exact string

Transcribe the source character by character. Preserve spaces around quotation marks, em dashes, slashes, Latin text, percentages, and numbers. Confirm the string before adjusting geometry.

## 2. Measure visible ink

Text-box coordinates do not describe where glyphs actually appear. Measure the source text's dark-pixel bounding box and line spans:

```bash
python scripts/measure_text_ink.py reference.png --region 35,65,1530,75
python scripts/measure_text_ink.py preview.png --region 35,65,1530,75
```

Compare:

- left and right ink edges;
- top and bottom ink edges;
- ink width and height;
- each line's top/bottom row;
- line-to-line intervals.

At source resolution, target roughly 1–2 pixels of difference for prominent text when practical.

## 3. Resolve font identity before size

Set `typeface` explicitly. Check whether the requested font exists in both the construction renderer and PowerPoint environment. If the source font is unknown or unavailable, render a short candidate set and compare glyph silhouette, stroke weight, width, and height.

Do not compensate for a wrong typeface only by enlarging or shrinking the font. A size-only correction can match width while leaving glyph shape, weight, and spacing visibly wrong.

## 4. Control the text box

Set these independently:

- box `left`, `top`, `width`, and `height`;
- `typeface` and font size;
- bold/weight and color;
- `insets`, especially left and right;
- alignment and vertical alignment;
- `lineSpacing` for multiline text;
- `wrap` and `autoFit`.

Default horizontal insets commonly move glyphs about 10 pixels from the authored box edge. During fidelity work, use explicit insets and `autoFit: "none"` unless the source clearly uses automatic fitting.

## 5. Tune in the correct order

1. exact string and punctuation;
2. typeface and weight;
3. horizontal insets and box position;
4. font size and ink width/height;
5. vertical position and baseline;
6. multiline line spacing;
7. wrapping and final box height.

For multiline text, match the first line, the interval between lines, and the last line. Matching only the first line leaves compressed or expanded blocks visibly wrong.

## 6. Verify both renderers

Compare the artifact preview with the source, then render the exported PPTX and compare again. Font substitution can occur during PPTX rendering even when the construction preview is correct. Fix the actual deck result, not only the intermediate preview.
