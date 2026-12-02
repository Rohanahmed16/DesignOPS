# Glassmorphism

## Philosophy and Visual Characteristics

Use translucent surfaces, background blur, borders, and layered light to create depth. The effect should organize content, not hide it behind decorative fog.

## Composition and Layout

Use glass panels for navigation, overlays, media controls, or grouped content over meaningful backgrounds. Maintain clear hierarchy and avoid stacking many transparent layers. Ensure the interface still works over plain backgrounds.

## Color and Typography

Derive translucency from the background and brand palette. Use strong text contrast and avoid pure white text on variable imagery without protection. Typography should remain simple and stable across backgrounds.

## Spacing, Components, and Surfaces

Combine backdrop blur, subtle borders, restrained highlights, and soft shadows. Use consistent blur and opacity tokens. Avoid excessive rounded corners and nested glass cards.

## Interaction, Motion, and Assets

Use motion to clarify layering, opening, or focus. Backgrounds should be compressed and art-directed. Provide solid or opaque fallbacks when backdrop-filter is unsupported or performance is poor.

## Responsive and Accessibility

Test text contrast across every background state. Blur must not reduce readability or obscure focus. Use visible focus rings, adequate touch targets, and solid surfaces in forced-colors or reduced-transparency modes.

## Appropriate and Inappropriate Uses

Appropriate for media-rich heroes, overlays, immersive dashboards, and branded experiences with controlled backgrounds. Inappropriate for dense forms, long reading, low-powered devices, or unpredictable image backgrounds.

## Common Mistakes and Implementation

Avoid generic purple gradients, glowing orbs, excessive transparency, unreadable text, and performance-heavy full-page blur. Implement with feature detection, fallback surfaces, consistent tokens, and restrained layering.

## Quality Checklist and References

Check contrast, fallback behavior, blur performance, layer hierarchy, mobile legibility, and keyboard focus. macOS and Windows translucent surfaces are useful references when adapted carefully to the web.
