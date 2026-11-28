# Browser Inspection

## Purpose

Evaluate the actual rendered application, not just its source or build output.

## Setup

1. Identify and run the project's documented development or preview command.
2. Open the relevant pages with available browser automation.
3. Capture screenshots in an application-data or temporary location outside the project unless the user requests project artifacts.
4. Record browser, viewport, route, and interaction state for each inspection.

## Inspect

- Layout, alignment, hierarchy, whitespace, and grid behavior.
- Typography, color, contrast, icons, logos, images, and dimensions.
- Hover, focus, active, disabled, loading, empty, and error states.
- Navigation, forms, filters, sorting, dialogs, menus, and primary journeys.
- Console errors and warnings.
- Failed network requests and missing assets.
- Responsive behavior across the relevant viewport matrix.
- Keyboard operation, focus management, and reduced-motion behavior.

## Compare

Compare against the user's requirements and references. Preserve requested changes rather than blindly copying a reference. Identify concrete defects, correct their causes, capture updated evidence, and recheck affected behavior.

## Honest Limits

Do not claim access to hidden browser state, backend logs, operating-system processes, or network traffic without the required integration and permission. If screenshots or interactions cannot be inspected, report that visual verification was not performed.
