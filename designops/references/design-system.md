# Design System

## Purpose

Create enough consistency for the product to feel coherent without imposing unnecessary complexity on a small interface.

## Color

Define roles before values:

- Primary action and emphasis.
- Secondary or supporting accent.
- Page background, surface, raised surface, and selected surface.
- Primary, secondary, muted, disabled, and inverse text.
- Subtle, strong, and focus borders.
- Success, warning, danger, and information semantic colors.
- Hover, active, pressed, selected, disabled, and focus states.
- Light and dark variants only when the product requires them.

Verify text and meaningful UI contrast in actual states. Do not encode status by color alone.

## Typography

Define a small, reliable hierarchy:

- Font families and robust fallbacks.
- Weights that are actually available.
- Page title, section title, body, supporting text, label, and numeric styles.
- Line height, measure, letter spacing, and responsive sizing.
- Tabular numerals for data where alignment matters.

Avoid excessive font sizes, weights, and families. Keep long-form reading comfortable.

## Spacing and Layout

Use a consistent spacing scale for component padding, gaps, section rhythm, and page gutters. Define content widths, grid columns, breakpoints, and container behavior. Let density follow the task: reading surfaces need air; operational tools need efficient grouping.

## Components

Specify only components the product needs. Common candidates include buttons, inputs, navigation, cards, dialogs, dropdowns, tables, tabs, tooltips, notifications, and forms.

For each component define:

- Structure and content rules.
- Sizes, spacing, alignment, and responsive behavior.
- Default, hover, focus, active, disabled, loading, error, empty, and selected states where relevant.
- Keyboard behavior and accessible name.
- Motion and reduced-motion behavior.
- Composition rules that prevent nested-container excess.

## Tokens and Implementation

Prefer semantic tokens such as `surface`, `text-muted`, `action-primary`, `border-subtle`, and `focus-ring` over scattered literal values. Reuse existing project tokens when they are coherent. Do not migrate an unrelated design system during a focused refinement.

## Quality Gate

Check that repeated patterns use the same roles, states remain distinguishable, type hierarchy is consistent, spacing rhythm is visible, and responsive behavior preserves meaning.
