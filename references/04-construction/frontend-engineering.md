# Frontend Engineering

## Purpose

Produce maintainable, functional frontend code that preserves the project's framework, tooling, and working behavior.

## Architecture

- Inspect the existing project before choosing boundaries or dependencies.
- Preserve the framework unless replacement is explicitly authorized.
- Separate pages, components, state, services, utilities, and styles according to actual complexity.
- Reuse components when it removes meaningful duplication.
- Avoid oversized components, but also avoid meaningless micro-files and premature abstractions.
- Keep frontend and backend responsibilities clear.

## Code Quality

- Use meaningful names and readable control flow.
- Validate input at system boundaries and handle external failures appropriately.
- Do not add fallbacks for impossible internal states.
- Keep loading, empty, error, and success states explicit where users need them.
- Remove unfinished placeholders before reporting completion.
- Avoid unnecessary dependencies and duplicated logic.

## Functional Coverage

Test every visible interaction that applies:

- Buttons and links.
- Navigation and routing.
- Forms and validation.
- Search, filters, sorting, and pagination.
- Dropdowns, tabs, dialogs, and menus.
- Authentication and permission-dependent UI.
- Loading, error, empty, and offline states.

Do not create controls that only look functional.

## Accessibility

- Use semantic elements and accessible names.
- Support keyboard operation and visible focus.
- Manage focus in dialogs and menus.
- Preserve readable contrast and non-color status cues.
- Respect reduced-motion preferences.
- Ensure touch targets and form labels work on small screens.

## Verification

Run available type checks, lint, tests, and builds. Then inspect the rendered application and exercise changed behavior; static checks do not prove visual or interaction correctness.
