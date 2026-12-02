# Aesthetics and Ornament

## Purpose

Prevent the opposite failure of slop: a technically correct interface that is so plain it looks unfinished, default, and unconsidered. Add aesthetics deliberately so the product feels crafted, without decoration hiding content.

## The Failure This Prevents

An over-plain interface has correct hierarchy and still reads as a wireframe: raw browser defaults, no surface differentiation, no material logic, no motion feedback, unstyled empty states, and nothing that communicates the product's personality.

## Ornament Budget

Choose one level before building and record it in the direction lock:

- **Restrained** — operational tools, dense data, regulated products. Aesthetics come from precision: alignment, rhythm, tabular type, crisp borders, exact spacing.
- **Balanced** — most products. One material story, subtle elevation, considered empty states, quiet motion.
- **Expressive** — consumer, creative, and brand-led products. Stronger color, illustration, texture, and motion are expected.

The budget is a ceiling, not a target. Decorate until the product has a personality, then stop.

## Where Aesthetics Earn Their Place

Add craft where it improves recognition, feedback, or comprehension:

- **Surface and elevation** — distinguish background, surface, raised, and overlay through border, shadow, and tone instead of nesting cards inside cards.
- **Consistent material** — one logic for how surfaces behave: paper, glass, soft clay, metal, or ink. Keep radius, border, and shadow aligned to that logic across the product.
- **Hover, press, and focus feedback** — every interactive element responds. Transitions are short, purposeful, and consistent in duration and easing.
- **Motion** — entrances, layout changes, and state changes that explain what happened. Never motion that only delays content.
- **Typography as aesthetic** — deliberate scale contrast, weight pairing, tabular figures, and considered letter spacing on display text.
- **Color as aesthetic** — a product-derived palette, one accent used with intent, and tonal steps for surfaces rather than gray plus opacity.
- **Texture and depth** — grain, subtle gradient, border detail, or pattern applied to key surfaces only, never behind body text at a contrast that harms readability.
- **Empty, loading, and error states** — treated as designed surfaces with real copy, not blank space.
- **Domain motifs** — visual language drawn from what the product actually does: its data, objects, vocabulary, and audience.

## Restraint Rules

- Decoration must never obscure, reorder, or reduce the contrast of content.
- One accent color carries emphasis. Do not introduce a second competing accent for decoration.
- Use the shared radius and shadow scales. Do not invent a new value for a single element.
- Gradients belong to brand surfaces and key moments, not to every card and button.
- No decorative element may appear in more than one style without a reason.
- If removing a detail would change neither comprehension nor personality, remove it.

## Relationship to the Anti-Slop Gate

Aesthetics do not exempt a build from the gate. Ornament that substitutes for hierarchy, real content, or functional controls scores as slop, not craft. Score the six dimensions after adding aesthetics and confirm the score improved rather than declined.

## Verification

Inspect rendered desktop and mobile screenshots in light and dark themes where both exist. Confirm the interface no longer reads as a default template, that decoration has not reduced contrast or obscured content, and that hover, focus, and motion behavior are consistent and respect reduced-motion settings.
