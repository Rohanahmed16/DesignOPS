# Sizing and Density

## Purpose

Give every element a deliberate, defensible size derived from shared scales, so the interface reads as one system instead of a collection of arbitrary pixel values.

## Rule

No element receives a size that is not on a scale, derived from a token, or forced by a hard constraint such as a touch target or a container limit.

## Establish Scales First

Define these before sizing individual elements, and export them as tokens:

- **Type scale** — the exact set of font sizes used anywhere in the product: display, page title, section title, body, small, and label. Record line height with each step.
- **Space scale** — one progression for padding, gaps, margins, and section rhythm. A 4px or 8px base multiplied consistently covers most products.
- **Radius scale** — a short set such as none, small, medium, large, and full. Never a unique radius per component.
- **Shadow scale** — resting, raised, and overlay, with one consistent light source and blur logic.
- **Control sizes** — the heights buttons, inputs, selects, and tabs actually come in, for example 32px, 40px, and 48px.
- **Icon sizes** — the icon dimensions used, each paired with the text step it sits beside.

Every literal size in the codebase should trace back to one of these scales.

## Sizing an Element

Decide size in this order:

1. **Content** — what must actually fit: longest label, largest number, wrapped text, real data. Size to content, not to a placeholder.
2. **Role** — primary actions are larger than secondary ones; a headline metric is larger than its caption.
3. **Container** — use the available space with flex, grid, `min-width: 0`, `max-width`, and percentage widths instead of fixed pixel widths.
4. **Scale** — snap the result to the nearest token step. Do not introduce a one-off value.
5. **Constraint** — apply minimums last. Touch targets, line length, and truncation limits override the snapped value.

## Density

Let density follow the task:

- Reading and marketing surfaces need generous line height, a comfortable measure, and more section rhythm.
- Operational tools, tables, and dashboards need tighter rows, smaller gaps, and grouped controls.
- Never apply one global density to a product that contains both kinds of surface.

Change density as an explicit design decision, not as a side effect of a breakpoint.

## Responsive Sizing

- Adjust at breakpoints; do not scale everything linearly with viewport width.
- Use `clamp()` for fluid type only within a bounded range that stays readable.
- Re-evaluate role sizing at each breakpoint: a secondary action does not become primary merely because space appeared.
- Reduce padding and gaps before reducing font size. Shrink type last.
- Preserve touch target size on small screens even when controls become visually smaller.

## Minimums and Limits

- Interactive targets: at least 44x44 CSS px for primary touch controls, and never below 24x24.
- Mobile inputs: keep text at 16px or larger to prevent automatic zoom on focus.
- Reading text: roughly 45 to 75 characters per line.
- Content that cannot fit: truncate with an ellipsis plus a title or expanded view. Never let text overlap or clip silently.
- Tables and dense grids: set column widths and handle overflow explicitly rather than letting cells push the layout.

## Failure Signs

- Pixel values that appear exactly once.
- A component with a radius or shadow that is not in the scales.
- Text that clips, overlaps, or causes horizontal scrolling.
- Controls too small to tap reliably.
- Two elements of the same role sized differently on the same page.

## Verification

Check rendered pages at every supported viewport. Confirm no overlap, clipping, unintended wrapping, or horizontal scroll. Test at 200% browser zoom and with long real content. Confirm touch targets and focus indicators remain usable.
