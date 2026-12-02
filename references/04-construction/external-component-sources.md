# External Component Sources

## Purpose

Let a build borrow high-quality components and effects from curated public sources instead of hand-building everything, without ending up with mismatched third-party styling dropped into the product.

## Permission Is Required

Never pull from an external source silently. Before using one:

1. Name the source and the exact elements, effects, or blocks you intend to take.
2. State why they fit the locked direction and what you will change to integrate them.
3. State the license and attribution implications.
4. Ask for permission and proceed only on an explicit yes.

If permission is refused, build the element yourself using the project's own system and record the decision in the final report.

## Stack Requirements

Each source only applies when the project's stack can actually consume it. Never introduce a new runtime just to use a source.

| Source | Requires | Usable in vanilla HTML/CSS/JS | Usable in Node.js |
| --- | --- | --- | --- |
| Watermelon UI | Node.js, React, Tailwind | No | Yes |
| React Bits | Node.js, React | No | Yes |
| Uiverse | Nothing — copy and paste | Yes | Yes |

- **Watermelon UI** — install or copy React components. It needs Node.js and a React build. Do not use it in a plain HTML/CSS/JS project.
- **React Bits** — every component is React. Do not use it outside a React project, and do not port it to vanilla JS by hand.
- **Uiverse** — elements are plain HTML and CSS, so they work in vanilla projects with no build step and no Node.js. React, Tailwind, and Figma variants are also offered.

If the project has no Node.js toolchain, Uiverse is the only one of the three that applies.

## Approved Sources

### Watermelon UI — `ui.watermelon.sh` — Node.js + React only

Open-source React registry of components, animated interactions, blocks, dashboards, and page templates, built with Tailwind CSS and Motion, with a shadcn-compatible registry and structured catalog access for agents.

Use when the product needs full sections, dashboard layouts, or templates to move from structure to a working page quickly, **and the project is a Node.js/React build**.

### React Bits — `reactbits.dev` — React only

Animated React components and backgrounds delivered as source you own, in JavaScript or TypeScript with plain CSS or Tailwind.

Use when the product needs text animations, backgrounds, micro-interactions, or other motion effects that would be expensive to build from scratch, **and the project is React**. Not for vanilla HTML/CSS/JS.

### Uiverse — `uiverse.io` — any stack, including vanilla

Community library of UI elements, copyable as plain HTML/CSS, Tailwind, React, and Figma.

Use when a vanilla HTML/CSS/JS project needs a distinctive button, toggle, loader, card, tooltip, or input treatment as a starting point. Paste the HTML/CSS directly and adapt it to the project's tokens.

## Order of Preference

1. The component library and tokens already in the project.
2. Hand-built elements using the project's design system.
3. An external source, only with permission, and only one the project's stack can consume.

An external element is a starting point, never a finished design decision.

## Integration Rules

- Map every borrowed value onto the project's tokens: color roles, type scale, spacing scale, radius scale, and shadow scale. A pasted element must not keep its own palette.
- Match the locked direction. If an element fights the direction, do not use it.
- Keep the dependency footprint small. Prefer copy-paste source over adding a package; if a package is required, confirm it is maintained and tree-shakeable.
- Re-check states the source did not provide: loading, error, disabled, empty, keyboard focus, and dark theme.
- Preserve accessibility: semantic markup, accessible names, focus order, contrast, and reduced-motion behavior.
- Test the element in the real layout at every supported viewport, not only in the source's preview.
- Confirm the license and attribution requirements of the specific element at the time of use, and satisfy them.

## Quality Gate

Borrowed elements are scored with everything else. An unadapted third-party element that clashes with the surrounding interface fails the gate regardless of how good it looks on its own.

## Report

List every external source used, the elements taken, the changes made to integrate them, the license and attribution applied, and anything that was rejected for permission or fit.
