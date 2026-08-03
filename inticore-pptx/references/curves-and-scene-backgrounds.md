# Native curves and scene-background protocol

Use this protocol for arbitrary curves, dashed trajectories, freehand outlines, faint room/environment line art, or decorative scenes behind slide content.

## 1. Separate meaning from atmosphere

Classify each visible line group before reconstruction:

- `semantic_connector`: expresses a relationship between editable nodes;
- `semantic_curve`: a trajectory, data curve, boundary, bracket, or path whose shape carries meaning;
- `illustration_stroke`: part of an independently editable foreground illustration;
- `background_scene`: low-emphasis environmental line art or atmosphere with no information-bearing text or data;
- `surface_atmosphere`: gradient, paper texture, glow, grid, or noise.

Do not place curves and background art into one crop. Semantic curves must remain independent from background scenes and foreground illustrations.

## 2. Choose the native curve construction

Use native PowerPoint objects in this order:

1. Use a straight, elbow, or `kind: "curved"` connector when the curve must remain attached to two nodes.
2. Use a native custom path for a fixed open curve, hand-drawn outline, bracket, or trajectory. Artifact Tool custom paths currently expose `moveTo` and `lineTo`; approximate the source with a dense editable polyline rather than inserting a curve screenshot.
3. Use a native line or chart series for data-driven straight/curved plots when the underlying values are known and the renderer proof passes.
4. Use an isolated raster/vector asset only when the line group is an illustration rather than a semantic curve, or when the fixed renderer cannot reproduce its stroke behavior natively.

Do not describe a curved connector as an arbitrary Bézier path. Its route is chosen by PowerPoint and may move when endpoints move. Use a fixed custom path when the exact silhouette matters more than attachment.

## 3. Trace a fixed curve in source coordinates

Measure the curve centerline in the reference pixel coordinate system. Preserve endpoints, extrema, inflection points, intersections, arrowheads, and dash phase as explicit anchors. Add intermediate points until the rendered polyline stays within the required pixel boundary.

Create a native custom path:

```js
slide.shapes.add({
  geometry: "custom",
  position: { left, top, width, height },
  fill: "none",
  line: {
    style: "solid",
    fill: "#173F78",
    width: 1.25,
  },
  customPaths: [{
    width,
    height,
    commands: [
      { moveTo: { x: 0, y: 18 } },
      { lineTo: { x: 8, y: 12 } },
      { lineTo: { x: 18, y: 8 } },
      { lineTo: { x: 30, y: 10 } },
    ],
  }],
});
```

Use a separate custom path for each independently selectable curve. Match line width, color, transparency, cap, join, dash style, arrowhead, and z-order. Render the actual PPTX because PowerPoint's dash spacing, joins, and antialiasing can differ from the construction preview.

If dense native polylines still cannot reproduce the reference under the frozen renderer, classify the element as `native_renderer_limit`; do not claim that a raster replacement is a native curve.

## 4. Rebuild a scene background

Treat a decorative room, city, laboratory, bookshelf, landscape, or architectural line drawing as a background scene plate when it is semantically one environment and contains no information-bearing content.

Prefer these representations:

1. native fills/gradients for the page surface;
2. native custom paths when the scene is simple and line-level editability is required;
3. one minimum scene plate per independently movable environment region when the scene contains many faint strokes;
4. a content-free texture-only plate for paper/noise atmosphere.

A scene plate may cover a large region, but it is not permission to crop the full reference. It must exclude titles, labels, timelines, foreground characters/products, circles, charts, cards, and data. In a split environment, create separate plates such as `left-living-room` and `right-bookshelf` instead of one full-slide screenshot.

For Route B, generate or extract the background scene separately from the full-slide blueprint. For Route A, isolate the visible background scene without retaining foreground content. Hidden portions may be completed behind foreground objects, but visible pixels must preserve the reference's line color, opacity, matte, and spatial alignment.

## 5. Background placement and matte

Place scene plates above the page fill and below every semantic object. Use transparency only when the line-art edge is clean; otherwise preserve the sampled regional matte. Do not lower opacity again if the source asset already contains faded strokes.

Record for every scene plate:

- semantic owner and region name;
- source and target bounding boxes;
- whether the asset is transparent or matte-backed;
- line/scene opacity already baked into the asset;
- foreground-content contamination result;
- SHA-256 and `ppt/media/` mapping.

## 6. QA gates

- Semantic curves are native connectors, lines, charts, or custom paths unless an explicit renderer limitation is recorded.
- No curve crop contains labels, nodes, dates, numbers, or neighboring curves.
- Every background scene plate contains zero information-bearing text or data.
- Scene plates align with the reference at all visible anchor points and do not create rectangular seams.
- Large background assets pass a contamination audit and are not the complete slide reference.
- Actual PPTX rendering, not the Artifact Tool preview, determines line width, dash phase, joins, opacity, and pixel acceptance.
