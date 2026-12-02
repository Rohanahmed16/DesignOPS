# Visual Quality and Anti-Pattern Detection

## Purpose

Recognize generic or incoherent AI-generated patterns and replace them with intentional choices that serve the product.

## Avoid by Default

- Generic purple or blue gradients.
- Glowing background orbs and random glassmorphism.
- Excessive rounded corners, shadows, borders, and floating cards.
- Generic bento grids without an information reason.
- Oversized heroes, two-button patterns, and decorative imagery.
- Unnecessary motion, icons, textures, and background decorations.
- Inconsistent typography, alignment, spacing, and component dimensions.
- Repetitive landing-page or dashboard templates.

These treatments are not absolute bans. Use them when explicitly requested or when they genuinely support the chosen direction.

## Review Questions

- Does each element communicate content, hierarchy, state, action, or brand?
- Would removing it improve clarity or performance?
- Is the effect consistent across related components?
- Does the layout still work with real, long, empty, or error content?
- Are similar functions visually and behaviorally consistent?
- Is emphasis scarce and meaningful?
- Does the design feel specific to this product rather than a template?

## Defect Prioritization

Fix in this order unless user impact dictates otherwise:

1. Broken behavior, inaccessible controls, unreadable content, overflow, or missing assets.
2. Incorrect hierarchy, alignment, typography, spacing, or responsive composition.
3. Inconsistent states, iconography, surfaces, and motion.
4. Unnecessary decoration or effects that add no product value.

## Quality Gate

Apply the mandatory [Anti-Slop Quality Gate](anti-slop-gate.md). Use [Design Direction Recipes](../03-direction/design-direction-recipes.md) when the product needs a distinctive starting point instead of a generic SaaS aesthetic.

Compare the rendered result against requirements and references. Do not judge quality from source code alone, and do not keep changing a design after meaningful defects are resolved.
