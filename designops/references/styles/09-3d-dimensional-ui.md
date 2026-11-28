# 3D / Dimensional UI

## Philosophy and Visual Characteristics

Use perspective, depth, volume, lighting, or spatial arrangement to make relationships tangible. Dimensionality should improve orientation, product understanding, or delight without obstructing use.

## Composition and Layout

Use hero objects, layered scenes, isometric diagrams, or spatial dashboards with a clear focal plane. Keep secondary content in stable, readable layers. Avoid random floating cards with no spatial logic.

## Color and Typography

Use lighting-consistent palettes and material-aware surfaces. Typography may remain flat and highly legible to anchor the scene. Avoid embedding essential text into complex 3D surfaces.

## Spacing, Components, and Surfaces

Apply coherent perspective, scale, shadow, occlusion, and depth ordering. Controls should retain predictable hit areas. Use transforms and CSS 3D sparingly; heavy WebGL scenes need performance budgets and fallbacks.

## Interaction, Motion, and Assets

Support rotate, zoom, orbit, or layer transitions when they reveal useful information. Provide static fallbacks and reduced-motion alternatives. Use optimized models, textures, compressed images, and accessible descriptions.

## Responsive and Accessibility

Adapt camera distance, object scale, and layout for small screens. Preserve keyboard controls, focus order, contrast, and touch targets. Do not require precise dragging or motion to access essential content.

## Appropriate and Inappropriate Uses

Appropriate for configurators, data visualization, education, product showcases, and spatial storytelling. Inappropriate for routine forms, dense tables, or performance-constrained contexts where depth adds no value.

## Common Mistakes and Implementation

Avoid disorienting motion, inconsistent lighting, enormous assets, inaccessible canvas-only controls, and decorative floating objects. Implement with semantic HTML controls, progressive enhancement, and measured rendering performance.

## Quality Checklist and References

Verify scene loading, fallback content, keyboard interaction, mobile controls, legibility, motion preferences, and frame performance. Product configurators and architectural visualizations provide practical references.
