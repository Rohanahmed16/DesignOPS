# Windows Fluent Design

## Philosophy and Visual Characteristics

Use light, depth, motion, material, and scale to create interfaces that feel native to Windows while remaining accessible on the web. Fluent is a design language, not merely acrylic blur.

## Composition and Layout

Use clear navigation views, command surfaces, content regions, and responsive panes. Support mouse, touch, keyboard, and pen where relevant. Preserve familiar Windows interaction patterns when building desktop-oriented products.

## Color and Typography

Use Segoe UI Variable or a compatible system stack, with Windows-aware light, dark, and high-contrast themes. Define accent and semantic colors carefully. Avoid assuming every user has the same theme.

## Spacing, Components, and Surfaces

Apply consistent spacing, elevation, corner geometry, and acrylic or mica-like surfaces where appropriate. Provide opaque fallbacks. Controls should follow Fluent states and remain recognizable across themes.

## Interaction, Motion, and Assets

Use connected animations, reveal effects, and subtle depth to clarify transitions. Keep motion brief and optional. Use Segoe Fluent icons or compatible professional assets, preserving their visual weight.

## Responsive and Accessibility

Support high contrast, forced colors, keyboard navigation, focus indicators, and large text. Acrylic must never reduce readability. Adapt panes and navigation for smaller windows rather than clipping content.

## Appropriate and Inappropriate Uses

Appropriate for Windows apps, productivity tools, developer utilities, and enterprise software. Inappropriate for brand-led marketing sites or non-Windows contexts where native cues add little value.

## Common Mistakes and Implementation

Avoid blur everywhere, inconsistent corner radii, fake Windows controls, and ignoring high-contrast themes. Implement with system-aware CSS, semantic components, and documented fallbacks.

## Quality Checklist and References

Check theme adaptation, contrast, navigation, keyboard behavior, responsive panes, and motion preferences. The official Fluent Design guidance and Windows settings or productivity apps are useful references.
