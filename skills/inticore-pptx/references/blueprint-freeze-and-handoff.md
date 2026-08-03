# Blueprint freeze and reconstruction handoff

Use this protocol after the user explicitly approves generated blueprints.

## Required package

Create one manifest containing:

- `package_version` and deck identifier;
- `approval_status: "approved"` and a short approval record;
- target language and slide canvas;
- locked visual-system summary;
- one entry per slide with blueprint path and SHA-256;
- content-lock path and SHA-256;
- final blueprint prompt or prompt-record path;
- component inventory;
- editable text regions;
- native table/chart/shape/connector requirements;
- authoritative PowerPoint renderer, exact output dimensions, font environment, and dimension-proof result;
- native-feasibility classification and renderer-proof result for every P0/P1 element;
- permitted local raster assets and why each is necessary;
- visual-element registry with pixel bounding boxes and tolerance priority.

Use `scripts/freeze_blueprint.py` to hash and validate the package. Keep the generated manifest in the temporary build directory and use it during reconstruction and QA.

## Element priority and tolerance

Register every visible element or coherent decorative group:

- `P0`: title, key message, main chart/diagram, major panels, SO WHAT, page furniture, key figures, and user-highlighted regions. Measure individually; target 1–2 source pixels where practical.
- `P1`: body blocks, table cells, icons, labels, arrows, dividers, secondary panels. Measure individually or with internal anchors; target 2–4 pixels.
- `P2`: texture, repeated ticks, fine decorative marks, subtle shadows. Register as a group; target perceptual equivalence without omitting the group.

Each registry item should contain:

```json
{
  "element_id": "s01-title",
  "type": "text",
  "priority": "P0",
  "component_id": "header",
  "bbox_px": [72, 46, 1320, 86],
  "tolerance_px": 2,
  "rebuild_as": "native_text",
  "native_feasibility": "exact_native",
  "renderer_proof_path": "work/proofs/title-font.png"
}
```

Allowed `native_feasibility` values are `exact_native`, `native_renderer_risk`, `minimum_raster`, and `contract_conflict`. Do not freeze a package while any P0/P1 element remains `contract_conflict` or while a `native_renderer_risk` lacks a proof from the authoritative renderer.

## Reconstruction authority

Use sources in this order:

1. content lock for exact wording, data, units, sources, and required components;
2. approved blueprint for layout, geometry, hierarchy, wrapping intent, color, and visual language;
3. locked visual-system record for repeated styles and cross-slide consistency;
4. user feedback issued after approval, but only after versioning and refreezing when it changes design.

Never copy misspelled or distorted generated text into the PPTX. Never use ambiguity in the blueprint to delete content present in the content lock.

## Raster admission

The approved blueprint is not a permitted final slide image. A local raster asset is allowed only when it is a photograph, portrait, product render, detailed illustration, texture, or visually complex asset that cannot reasonably be reproduced natively.

For every allowed raster asset, record:

- source or crop region;
- reason native reconstruction is unsuitable;
- destination bounding box;
- matte/transparency treatment;
- editable information lost by rasterization.

Also record a unique asset ID, source pixel bounding box, target slide bounding box, SHA-256, semantic owner, alpha/matte mode, and underlay fill. Reconcile this manifest with `ppt/media/` after export.

If an image region contains important text, numbers, labels, chart values, table values, or borders, rebuild those items natively above or instead of the image.

## Drift response

If reconstruction reveals a practical PowerPoint limitation, first seek a visually equivalent native construction. Do not silently redesign. If the limitation would materially change the approved appearance or editability contract, stop and explain the exact conflict to the user.

If a blueprint file hash changes after approval, invalidate the package and refreeze only after renewed user approval.

## Final QA mapping

During visual QA, map each mismatch back to its registry element. Fix in this order:

1. content-lock violations;
2. missing P0/P1 elements;
3. P0 geometry and typography;
4. component structure and native editability;
5. background/matte continuity;
6. P1 alignment and styling;
7. P2 decorative fidelity.

Record unresolved deviations rather than silently accepting them.
