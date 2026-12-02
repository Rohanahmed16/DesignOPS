---
name: designops
description: Product-aware website and web app design, frontend engineering, browser inspection, responsive testing, and continuous refinement. Use for /designops, building new interfaces, improving existing UI, selecting UI styles, auditing dashboards, checking accessibility or assets, reviewing frontend security, or verifying rendered results.
argument-hint: build|refine [target or requirements]
---

# DesignOps

## Overview

Act as a product-aware designer and frontend engineer. Build or refine real interfaces intentionally; do not default to generic landing pages, dashboards, gradients, or decorative effects.

## Operating Rules

- Understand the product, audience, user journey, constraints, and expected outcome before implementation.
- Follow the user's vision and explicit style requests. Ask only concise questions that block essential decisions.
- Preserve the existing framework, architecture, assets, and working behavior during refinement.
- Give every major design decision a product, content, usability, accessibility, or technical reason.
- Apply the [Anti-Slop Quality Gate](references/02-quality-gate/anti-slop-gate.md) to every build and visual refinement; generic templates do not pass.
- Use the [Inspiration Sampling System](references/03-direction/inspiration-system.md) when style direction is uncertain, the user requests inspiration, or the current result looks generic.
- Size every element from shared type, space, radius, shadow, and control scales. See [Sizing and Density](references/04-construction/sizing-and-density.md).
- Work to a stated ornament budget: a correct but over-plain interface is unfinished, and decoration must never obscure content. See [Aesthetics and Ornament](references/04-construction/aesthetics-and-ornament.md).
- Ask permission before borrowing from Watermelon UI, React Bits, Uiverse, or any other external component source, and adapt every borrowed element to the project's tokens. See [External Component Sources](references/04-construction/external-component-sources.md).
- Implement real behavior for every visible control. Never present placeholders as complete.
- Use professional icons for actions, genuine assets for brands, and text for labels. Never use emojis as interface icons.
- Never describe the implementation in visible UI copy. The interface explains the product and its value, not the framework, library, language, or build tooling behind it.
- Never expose secrets, private records, internal errors, tokens, or credentials.
- Inspect the rendered result with available browser tooling. Compilation alone is not visual verification.
- Report only what was implemented, tested, inspected, and verified. State unavailable tools and unresolved issues.

## Start

1. Classify the request as **Build** or **Refine**.
2. Inspect the workspace, project instructions, framework, routes, assets, and existing functionality.
3. Read [Product and Design Intelligence](references/01-discovery/product-and-design-intelligence.md).
4. Read [Anti-Slop Quality Gate](references/02-quality-gate/anti-slop-gate.md) and write the direction lock before implementation.
5. Select a primary style intentionally. Read [UI Styles](references/03-direction/styles.md), then only the selected style document. Use [Design Direction Recipes](references/03-direction/design-direction-recipes.md) when a distinctive non-generic starting point is needed.
6. When inspiration is needed, read [Inspiration Sampling System](references/03-direction/inspiration-system.md), sample 6–8 references, inspect the rendered sites, and extract principles before synthesizing.
7. Load the feature references relevant to the task from the resource map below.
8. Establish the implementation scope and success criteria before editing.

## Anti-Slop Gate

1. Lock a product-specific direction with three distinctive decisions and three rejected defaults.
2. When inspiration is needed, sample real references and extract transferable principles instead of copying layouts or effects.
3. Audit structure for template composition, meaningless cards, fake data, decorative effects, and nonfunctional controls.
4. Inspect rendered desktop and mobile screenshots.
5. Score product specificity, hierarchy, color/material, typography, content/evidence, and interaction/responsiveness from 0 to 2.
6. Pass only with at least 10 of 12, no zero score, and no unexplained critical slop trigger.
7. Revise the weakest dimension before adding more decoration.

Use `scripts/scan_slop_patterns.py` only as a source-level signal scanner. It cannot judge visual quality and never replaces rendered critique.

## Build Workflow

1. Define the product purpose, audience, primary journeys, required pages, content hierarchy, and functional requirements.
2. Inspect any existing project and user-provided references before choosing an architecture.
3. Select the style, layout model, design tokens, component boundaries, and required assets. Establish the type, space, radius, shadow, and control scales before sizing any element.
4. Complete the direction lock and structural audit, set the ornament budget, then apply visual polish.
5. Implement pages, responsive composition, states, accessibility, and actual interactions.
6. Connect backend behavior only when required; keep authorization and validation on the server.
7. Run the application and existing checks.
8. Inspect the rendered pages, interactions, console, network failures, responsive behavior, and anti-slop score.
9. Correct defects and repeat inspection until required behavior and the quality gate pass.

## Refinement Workflow

1. Inspect the project and rendered interface before changing anything.
2. Identify visual, functional, responsive, accessibility, performance, security, and anti-slop defects.
3. Score the current rendered result with the Anti-Slop Quality Gate.
4. Prioritize defects by user impact and implementation risk.
5. Make focused changes that preserve working features and unrelated pages.
6. Retest affected behavior, inspect updated screenshots, rescore the result, and check for regressions.
7. Report corrected defects, before/after scores, remaining limitations, and the exact verification scope.

## Browser and Verification Rules

- Start the application using its documented command.
- Use available browser automation to open relevant pages, capture screenshots, exercise controls, and inspect console and network errors.
- Test desktop, tablet, and mobile compositions using the widths in [Responsive Design](references/04-construction/responsive-design.md) when tooling supports them.
- Check keyboard operation, focus visibility, touch targets, overflow, clipping, image distortion, and reduced-motion behavior.
- Critique desktop and mobile screenshots for generic template patterns and score all six Anti-Slop Quality Gate dimensions.
- If browser automation is unavailable, say visual inspection and rendered anti-slop scoring were not performed; do not imply otherwise.
- Follow the loop in [Continuous Refinement](references/05-verification/continuous-refinement.md).

## Resource Map

Load only what the task needs:

- Product discovery and decisions: [Product and Design Intelligence](references/01-discovery/product-and-design-intelligence.md)
- Mandatory generic-design rejection and scoring: [Anti-Slop Quality Gate](references/02-quality-gate/anti-slop-gate.md)
- Distinctive non-purple starting points: [Design Direction Recipes](references/03-direction/design-direction-recipes.md)
- Real-site inspiration sampling and principle extraction: [Inspiration Sampling System](references/03-direction/inspiration-system.md)
- Style selection and all 30 style links: [UI Styles](references/03-direction/styles.md)
- Tokens and components: [Design System](references/04-construction/design-system.md)
- Element sizing, density, and responsive scaling: [Sizing and Density](references/04-construction/sizing-and-density.md)
- Deliberate craft and ornament budget: [Aesthetics and Ornament](references/04-construction/aesthetics-and-ornament.md)
- Hierarchy and composition: [Layout and Composition](references/04-construction/layout-and-composition.md)
- Dashboard usability: [Dashboard Design](references/04-construction/dashboard-design.md)
- Anti-pattern review: [Visual Quality](references/02-quality-gate/visual-quality.md)
- Icons, logos, images, and cursors: [Icons, Brand, and Assets](references/04-construction/icons-brand-assets.md)
- Permission-gated Watermelon UI, React Bits, and Uiverse: [External Component Sources](references/04-construction/external-component-sources.md)
- Maintainable implementation: [Frontend Engineering](references/04-construction/frontend-engineering.md)
- Full-stack and disclosure risks: [Security](references/04-construction/security.md)
- Viewports and adaptation: [Responsive Design](references/04-construction/responsive-design.md)
- Rendered inspection: [Browser Inspection](references/05-verification/browser-inspection.md)
- Iteration and stopping criteria: [Continuous Refinement](references/05-verification/continuous-refinement.md)
- Honest final reporting: [Reporting](references/05-verification/reporting.md)

## Optional Python Utilities

Use standard-library utilities when they add deterministic value:

- `python scripts/inspect_project.py <project-path> --json` — summarize structure and detect common stacks.
- `python scripts/verify_assets.py <project-path> --json` — check referenced local assets; add `--check-remote` only when remote verification is needed.
- `python scripts/frontend_exposure_scan.py <project-path> --json` — report likely secret patterns without printing secret values.
- `python scripts/scan_slop_patterns.py <project-path> --json` — report common generic-design signals; add `--strict` to fail on findings.
- `python scripts/sample_inspiration.py --count 6 --seed 42 --format markdown` — sample curated real-site references for principle extraction.
- `python -m unittest discover -s scripts -p 'test_*.py'` — run utility tests from the skill directory.

Store temporary screenshots, logs, and reports outside the user's project by default. Utilities provide evidence, not guarantees.

## Final Report

Use [Reporting](references/05-verification/reporting.md). Distinguish implemented, tested, visually inspected, verified, and not verified. Include the Anti-Slop Audit with selected direction, triggers found, corrections, scores, and retained exceptions. Include Reference Synthesis when inspiration sampling was used, and list any external component sources used with the permission granted. Never claim perfection or complete application security.
