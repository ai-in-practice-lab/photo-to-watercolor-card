# Prompt patterns

## Complete one-pass card cover

```text
Use case: identity-preserve style transfer.
Image 1: primary photo and identity/anatomy reference.
In one unified generation, create the complete final-style A6 portrait watercolor greeting-card cover. Do not generate an intermediate portrait for later background or typography edits.
Preserve every person's recognizable face, gaze, expression, hair, skin tone, clothing, accessories, pose, hands, anatomy, spatial relationships, and real dominant colors.
Compose people, a restrained source-derived background, atmosphere, negative space, and the exact typography together in the same painting.
Background: warm paper, generous clean negative space, and only a few broad pale washes, airy ribbons, natural particles, architectural fragments, foliage, sky, light, or seasonal marks derived from the photograph. Keep secondary people and detail subordinate.
Watercolor: use a small number of large connected value groups, transparent glazing, wet-on-wet blooms, natural pigment edges, tide marks, pooling, restrained dry brush, and a few organic dark structure lines. Same-luminance regions must read as continuous washes.
Text verbatim: "[EXACT TITLE OR NO TEXT]". Preserve spelling, case, color, placement, spacing, line connections, heart, and flourish geometry exactly.
Avoid mosaic, tessellation, honeycomb, polygon facets, patchwork, tiled texture, repeated stamps, tiny overlapping blocks, white contour scratches, generic faces, malformed hands, plastic flowers, busy scenery, extra text, logos, borders, mockups, and watermarks.
```

## Local anatomical repair

```text
Image 1 is the only edit target. Image 2 is the original-photo anatomy reference.
Edit only [screen-relative target]. Correct [defect] to match [physical truth].
Preserve [gesture, scale, silhouette, watercolor handling].
Do not edit [explicit neighboring and global invariants].
Avoid extra digits, duplicate nails, fused geometry, white artifacts, or global repainting.
```

## Remove mosaic rendering

```text
Use only when the defect is isolated. Repaint only [small region] while preserving exact identity, geometry, anatomy, pose, clothing design, colors, background, typography, crop, and dimensions.
Replace repeated uniform mosaic/faceted texture with broad continuous transparent washes, wet-on-wet blooms, natural tide marks, pigment pooling, selective dry brush, and a few restrained dark organic lines.
Same-luminance areas must read as unified washes.
Strictly prohibit tessellation, honeycomb, polygon facets, crystalline cells, tiled texture, repeated stamps, and tiny overlapping color blocks.
```

## Typography edit

```text
Keep all artwork unchanged. Add or modify only the title.
Text verbatim: "[TEXT]".
Preserve required case, spelling, spacing, connections, flourish geometry, color, size, and position.
Do not alter faces, hands, clothing, bouquet, background, crop, or dimensions.
```

Prefer including typography in the complete one-pass prompt. Use this repair pattern only for a small spelling, case, connection, or placement defect in an otherwise approved cover.
