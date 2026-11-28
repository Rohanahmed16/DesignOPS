# Responsive Design

## Purpose

Preserve content, hierarchy, and functionality across desktop, tablet, and mobile rather than shrinking one desktop layout.

## Viewport Matrix

When browser tooling supports it, inspect:

- 1920px and 1440px desktop.
- 1280px and 1024px small desktop or tablet landscape.
- 768px tablet portrait.
- 430px, 390px, and 360px mobile.

Record the widths actually tested. Do not imply untested viewport coverage.

## Check at Each Width

- Horizontal overflow and page-level scrolling.
- Text clipping, truncation, wrapping, and readability.
- Navigation, menus, dropdowns, dialogs, and fixed overlays.
- Overlapping components and broken grids.
- Card dimensions, image distortion, and aspect ratios.
- Spacing rhythm and content hierarchy.
- Button, input, and table overflow.
- Touch target size and keyboard navigation.

## Adaptation

- Change composition, order, grouping, and navigation for smaller screens.
- Preserve primary actions and critical content.
- Avoid excessive sidebars, nested containers, and fixed elements that cover content.
- Use horizontal scrolling only for inherently tabular data, not for the whole page.
- Test long strings, localized text, zoom, and reduced-motion preferences where relevant.

## Quality Gate

Confirm that the mobile experience is intentionally composed, operable, and readable; it should not be a scaled-down replica of the desktop interface.
