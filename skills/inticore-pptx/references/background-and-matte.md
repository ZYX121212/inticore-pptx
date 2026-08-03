# Background and raster-matte protocol

Use this protocol whenever a slide contains cropped photos, product renders, portraits, detailed illustrations, or near-white page/card backgrounds.

## 1. Measure source fills

Choose 5–9 visibly empty pixels from each distinct region: page background, card interior, table body, footer band, or other panel. Avoid borders, shadows, anti-aliased text, and compression artifacts.

Run:

```bash
python scripts/sample_matte.py reference.png \
  --point 220,170 --point 450,155 --point 800,400
```

Use the median RGB/hex as the region's initial PowerPoint fill. Create named constants such as `BG`, `CARD_BG`, and `TABLE_BG`. Never infer `#FFFFFF` from appearance alone.

## 2. Classify the region

- Per-channel sample range `0–3`: use one solid fill.
- Range `4–10`: inspect for compression noise or slightly different regional fills; use region-specific constants when needed.
- Range above `10`: treat the region as a gradient, texture, shadow, or contaminated sample set. Resample clean points before deciding.

These thresholds are practical QA heuristics, not color-science guarantees.

Also compare samples across the full region, not only near the intended crop. A consistent spatial trend indicates a gradient; high-frequency low-amplitude variation indicates paper/noise texture. A single solid fill cannot satisfy either pattern. Recreate a gradient natively when possible. If texture is required for strict fidelity, admit a content-free texture-only asset; it must contain no semantic slide content and must be listed separately in the asset manifest.

## 3. Measure every raster crop

Run:

```bash
python scripts/sample_matte.py product-crop.png --compare '#F9F9F7' --tolerance 3
```

The script samples inset corners and edge midpoints. A passing result means every sampled channel is within the tolerance of the target fill. If it fails:

1. verify that the target fill belongs to the crop's source region;
2. tighten or expand the crop to a clean local matte;
3. use a separate region fill beneath the crop;
4. use transparency only if the subject edge remains clean at full size;
5. do not recolor photographic content merely to manufacture a pass.

For a large decorative background scene plate, run a semantic-contamination inspection in addition to matte sampling. The plate must contain no title glyphs, labels, timeline baseline/nodes, foreground scene circles, chart marks, cards, or data. Split separate environment regions rather than using a full-slide crop. See `curves-and-scene-backgrounds.md` for the representation decision.

## 4. Check halos and gradients

A crop can pass broad matte checks but still show a halo around an anti-aliased subject. Inspect at 200% or greater. If a halo appears, restore the original matte or produce a clean alpha edge. For gradients or textured paper, preserve the local source context behind the subject rather than flattening it to a single unrelated color.

For monochrome line-art icons, prefer a true alpha mask derived from luminance only when the source has a clean, uniform matte. Preserve the original RGB stroke values and inspect thin anti-aliased pixels; thresholding them to opaque black/blue creates jagged edges, while leaving the old matte creates a box. Do not use automatic background removal on photographs or softly shaded product renders unless the edge survives full-size inspection.

Reject any crop whose empty border contains more than one regional matte. This usually means the crop crosses a card boundary or includes neighboring layout. Split the asset or rebuild the border natively.

## 5. Verify the exported PPTX

Render the actual PPTX. Recheck all crop corners and edges against adjacent PowerPoint fills. The final condition is visual continuity: no rectangular patch, white box, colored seam, or edge halo should reveal the crop boundary.

Use edge probes on the authoritative render, not a resized screenshot. Inspect the four outside/inside pixel pairs around each crop and record the maximum channel delta. A visible seam remains a failure even when the broad slide similarity score improves.
