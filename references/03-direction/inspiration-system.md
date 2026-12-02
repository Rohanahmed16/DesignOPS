# Inspiration Sampling System

## Purpose

Use real-world interfaces as evidence for better decisions without cloning them. The library contains 100 curated sites across product tools, editorial and culture, commerce and hospitality, and creative and educational experiences.

## When to Use

Apply this system when:

- The user asks for inspiration, a distinctive style, or a redesign.
- The product category does not map cleanly to one of the 30 styles.
- The current result looks generic or template-driven.
- A cross-industry reference could improve hierarchy, navigation, typography, or interaction.

Do not sample references when the user supplied a precise design that should be preserved.

## Library

The manifest is `assets/inspiration-sites.json`. Each entry contains:

- `name` and verified direct `url`.
- `category` for product or industry context.
- `styles` for visual and interaction characteristics.
- `learn` for the specific transferable principle to inspect.

Use categories to find relevant operational patterns and adjacent categories to find fresh structural ideas. A banking product can learn information hierarchy from an editorial site; a portfolio can learn progressive disclosure from a developer tool.

## Sampling

Run from the skill directory:

```bash
python scripts/sample_inspiration.py --count 6 --seed 42 --format markdown
python scripts/sample_inspiration.py --count 5 --category saas,dashboard --style dark,data-dense --seed 7
python scripts/sample_inspiration.py --list-categories
python scripts/sample_inspiration.py --list-styles
```

Record the seed and filters so the sample can be reproduced. Use a new seed when the same references are repeatedly pulling the design toward the same template.

## Required Workflow

### 1. Define the Product Axes

Before sampling, state:

- Product purpose and primary user outcome.
- Content type and density.
- Trust, energy, and brand personality.
- Technical, accessibility, and performance constraints.
- Two or three categories that offer relevant patterns.
- One adjacent category that could provide a fresh perspective.

### 2. Sample Broadly

Select 6 to 8 candidates. Include at least two relevant categories and one adjacent category. Do not choose only famous sites or only one visual style.

### 3. Inspect Rendered References

Open the selected URLs with available browser tooling. Inspect desktop and mobile compositions, navigation, typography, spacing, content hierarchy, component states, imagery, motion, and accessibility. Store screenshots outside the user's project by default.

If a site is unavailable, region-blocked, or unsuitable, replace it with another sample. Do not claim inspection of a page that did not render.

### 4. Extract Principles

Create a short reference card for each inspected site:

- **Problem solved:** what user or content need the design addresses.
- **Structure:** how layout, navigation, and content order support that need.
- **Type and color:** how hierarchy and identity are created.
- **Components:** how controls, cards, tables, or media behave.
- **Motion:** what movement explains and what it does not do.
- **Responsive strategy:** what changes on smaller screens.
- **Transferable principle:** one sentence that can guide this product.
- **Do not copy:** brand-specific assets, exact layouts, copy, or effects that would not fit.

### 5. Synthesize, Do Not Average

Choose at most:

- One structural principle.
- One typographic principle.
- One color or material principle.
- One interaction principle.

Combine them only when they support the same product direction. Do not average multiple references into a generic mixture of cards, gradients, typefaces, and effects.

### 6. Write the Direction Lock

Update the Anti-Slop Quality Gate direction lock with:

- References inspected and their seeds or URLs.
- Principles selected.
- Product-specific decisions derived from them.
- Defaults rejected because they conflict with the product.
- Reasons the final direction is coherent rather than a clone.

### 7. Build and Re-Evaluate

Implement the synthesized direction, inspect the rendered result, and score it with the Anti-Slop Quality Gate. Compare the result to the extracted principles, not to the reference's pixels.

## Guardrails

- Never copy source code, proprietary assets, brand logos, testimonials, or product claims.
- Do not reproduce an exact page layout, color palette, or signature interaction.
- Do not use references as permission to ignore accessibility, performance, or real content.
- Do not let high-motion references force animation on a product that needs speed and calm.
- Do not present inspiration sites as user-approved references unless the user supplied or approved them.
- Keep the final design specific to the product, audience, and content.

## Reporting Requirement

Include a **Reference Synthesis** section in the final report:

- Sampling command, filters, and seed.
- References actually inspected.
- Principles extracted.
- How those principles were adapted to the product.
- References not inspected or unavailable.
- Confirmation that no proprietary assets or code were copied.

## Maintenance

Periodically verify URLs, replace dead or unsuitable sites, preserve exactly 100 unique entries, and keep categories and style tags useful. Never add a site only because it looks impressive; record the transferable principle it teaches.
