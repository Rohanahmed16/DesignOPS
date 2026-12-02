# Anti-Slop Quality Gate

## Purpose

Prevent generic AI-looking interfaces from passing as finished work. Apply this gate to every build and every visual refinement, even when another style guide is selected.

## Gate 1: Direction Lock

Before implementation, write a short direction lock:

- **Product thesis:** one sentence describing the product's specific personality and primary user outcome.
- **Primary direction:** selected style or recipe, with a product-specific reason.
- **Three distinctive decisions:** concrete choices for layout, typography, color, navigation, imagery, or interaction.
- **Three rejected defaults:** generic patterns intentionally removed, such as purple gradients, glowing orbs, centered hero plus two CTAs, uniform bento cards, or decorative charts.
- **Content evidence:** real copy, product UI, data, imagery, or examples that will make the page feel specific.

If the direction could describe any SaaS product, revise it before coding.

## Gate 2: Structural Audit

Before visual polish, verify:

- The layout follows content and user journey rather than a landing-page template.
- The page has one clear primary action or reading path.
- Sections differ because their content or purpose differs.
- Cards group related information; they do not fill empty space.
- Color roles, type hierarchy, spacing, and component geometry are consistent.
- Every visible control has real behavior and every metric or chart has meaningful data.
- At least one memorable, product-specific design decision is present.
- Visible copy describes the product and what the user gets. No framework, library, language, build tool, or other implementation detail appears anywhere in the interface.

## Critical Slop Triggers

Treat these as revision triggers unless the user explicitly requested them or a documented brand reason justifies them:

- Purple, violet, or generic blue gradient used as the main visual identity.
- Glowing background orbs, random glass panels, or gradient text.
- Centered oversized heading, generic subtitle, and two interchangeable CTAs.
- Uniform bento grids with decorative icons and no informational distinction.
- Excessive rounding, nested cards, shadows, borders, or floating elements.
- Fake statistics, decorative charts, invented testimonials, or meaningless dashboard widgets.
- Generic copy such as “supercharge,” “revolutionize,” “seamlessly,” “unlock,” or “elevate.”
- Visible copy that names the implementation — frameworks, libraries, languages, build tools, or claims such as “no framework, no build step.” The interface is not the place to describe how it was built.
- Stock imagery, icon rows, or animation that could belong to any product.
- Controls that look functional but do nothing.

## Gate 3: Rendered Critique

Inspect actual screenshots at desktop and mobile widths. Score each dimension from 0 to 2:

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Product specificity | Generic template | Some brand cues | Clearly could only belong to this product |
| Hierarchy and composition | Confusing or arbitrary | Readable but conventional | Strong, intentional flow and emphasis |
| Color and material | Default gradient or effects | Coherent but safe | Restrained, distinctive, semantically clear |
| Typography | Inconsistent or generic | Consistent hierarchy | Expressive hierarchy with excellent readability |
| Content and evidence | Fake or filler | Real but underused | Real content drives the visual system |
| Interaction and responsiveness | Broken or desktop-only | Works with rough edges | Purposeful states and adapted mobile composition |

Pass only when the total is at least 10 of 12, no dimension scores 0, and no unexplained critical trigger remains. Otherwise identify the weakest dimension and revise that area before adding more decoration.

## Unslop Moves

Use moves that fit the product:

- Replace a generic hero with real product UI, an editorial statement, a useful tool, or evidence.
- Introduce one strong layout idea: asymmetry, strict grid, split narrative, typographic sequence, or data-led composition.
- Choose a restrained palette with one decisive accent instead of a gradient identity.
- Let typography create personality through scale, rhythm, contrast, and pairing.
- Use texture, borders, or depth only when they reinforce the selected material or brand.
- Make navigation, empty states, errors, and loading states part of the design rather than afterthoughts.
- Remove elements until the remaining page has a clear reason for every section.

## Report Requirement

Include an **Anti-Slop Audit** in the final report:

- Selected direction and distinctive decisions.
- Critical triggers found before refinement.
- Changes made to resolve them.
- Six-dimension score before and after, when visual inspection occurred.
- Remaining triggers and reasons they were retained.
- Explicitly state when rendered critique was not performed.

Never claim a page is “unslop” based only on source scanning or personal taste. Use rendered evidence and product requirements.
