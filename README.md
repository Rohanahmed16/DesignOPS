# DesignOps

DesignOps is a modular Qoder skill for product-aware website and web application design, frontend engineering, browser inspection, responsive testing, and continuous refinement. It helps coding agents build new interfaces or improve existing ones without defaulting to generic templates or decorative UI patterns.

The skill includes 30 dedicated UI style guides, focused references for design systems and accessibility, build and refinement workflows, and lightweight Python utilities for project inspection, asset verification, and frontend exposure scanning.

## Features

- Product discovery and intentional design direction.
- Build and refinement workflows for real frontend work.
- Thirty independently documented UI styles.
- Design system, layout, dashboard, accessibility, responsive, and security guidance.
- Rendered-page inspection and continuous refinement rules.
- Standard-library Python utilities with tests.
- Clear reporting requirements for implemented, tested, inspected, and verified work.

## Installation

Copy the visible `designops` directory into a project-level Qoder skills folder:

```bash
mkdir -p .qoder/skills
cp -R designops .qoder/skills/designops
```

For a user-level installation:

```bash
mkdir -p "$HOME/.qoder/skills"
cp -R designops "$HOME/.qoder/skills/designops"
```

Restart the session or run `/skills reload`, then invoke the skill:

```text
/designops build a responsive analytics dashboard
/designops refine the checkout flow and test mobile behavior
```

## Repository Structure

```text
designops/
├── SKILL.md
├── references/
│   ├── browser-inspection.md
│   ├── continuous-refinement.md
│   ├── dashboard-design.md
│   ├── design-system.md
│   ├── frontend-engineering.md
│   ├── icons-brand-assets.md
│   ├── layout-and-composition.md
│   ├── product-and-design-intelligence.md
│   ├── reporting.md
│   ├── responsive-design.md
│   ├── security.md
│   ├── styles.md
│   ├── visual-quality.md
│   └── styles/
│       ├── 01-photorealistic-ui.md
│       ├── ...
│       └── 30-motion-driven-ui.md
└── scripts/
    ├── inspect_project.py
    ├── verify_assets.py
    ├── frontend_exposure_scan.py
    └── test_utilities.py
```

The root `.qoder/` directory is ignored because it contains the local project-level runtime copy. The `designops/` directory is the version-controlled source.

## Python Utilities

Run these commands from the `designops` directory:

```bash
python scripts/inspect_project.py /path/to/project --json
python scripts/verify_assets.py /path/to/project --json
python scripts/frontend_exposure_scan.py /path/to/project --json
```

Add `--check-remote` to `verify_assets.py` only when remote URL verification is needed. The exposure scanner reports locations and rule names without printing matched secret values. Findings require manual review and are not proof of a real exposed credential.

## Validation

```bash
python -m unittest discover -s scripts -p 'test_*.py' -v
python -m py_compile scripts/inspect_project.py scripts/verify_assets.py scripts/frontend_exposure_scan.py
```

## Requirements

- Qoder Desktop or Qoder CLI for skill activation.
- Python 3.9 or newer for the bundled utilities.
- Browser automation and project tooling when rendered-page inspection is required.

## Verification Status

The repository structure, metadata, internal links, 30 style documents, project runtime copy, utility tests, CLI help output, and invalid-path handling have been validated. Visual inspection of a website built with this skill is task-dependent and is not claimed by this repository.

## License

No license is currently specified. Add an appropriate license before public distribution.
