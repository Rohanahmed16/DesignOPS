# Dashboard Design

## Purpose

Help users understand operational state, find exceptions, and complete tasks efficiently. A dashboard is a working surface, not a promotional page.

## Information Hierarchy

- Put the current task, critical status, and primary actions before secondary metrics.
- Group related information by user question or workflow.
- Use meaningful statistics with units, time ranges, comparisons, and definitions.
- Make chart axes, legends, empty states, and loading states explicit.
- Keep tables readable with stable columns, alignment, sorting, filtering, and pagination where needed.

## Avoid

- Giant promotional headings and unnecessary banners.
- Random floating cards, decorative charts, fake KPIs, and meaningless widgets.
- Inconsistent card sizes without an informational reason.
- Excessive nested containers, sidebars, and topbars.
- Poor density, excessive empty space, and color-only status encoding.

## Data Honesty

Never fabricate business data and present it as real. Label sample or demonstration data. Distinguish live, cached, stale, unavailable, and not-applicable states.

## Interaction

Make filters, sorting, search, date ranges, row actions, export, and detail views functional. Preserve filter state in the URL when that improves sharing or navigation. Provide clear empty, loading, error, and no-results states.

## Responsive Behavior

Adapt density and navigation rather than merely shrinking columns. Prioritize critical status and actions on small screens. Use horizontal scrolling only for genuinely tabular data, with clear affordance and no page-level overflow.

## Quality Gate

Verify that users can answer: What needs attention? What changed? What can I do next? Is the data current? What does each metric mean?
