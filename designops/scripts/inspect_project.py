#!/usr/bin/env python3
import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path

EXCLUDED_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "dist", "build",
    ".next", ".nuxt", ".output", "coverage", ".venv", "venv", "__pycache__",
    ".cache", ".turbo", ".parcel-cache",
}

FRAMEWORK_HINTS = {
    "react": ("react", "react-dom"),
    "next.js": ("next",),
    "vue": ("vue",),
    "nuxt": ("nuxt",),
    "svelte": ("svelte",),
    "sveltekit": ("@sveltejs/kit",),
    "angular": ("@angular/core",),
    "vite": ("vite",),
    "astro": ("astro",),
    "express": ("express",),
    "fastify": ("fastify",),
    "nestjs": ("@nestjs/core",),
    "django": ("django",),
    "flask": ("flask",),
    "fastapi": ("fastapi",),
}

CONFIG_FILES = {
    "package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock",
    "vite.config.ts", "vite.config.js", "next.config.js", "next.config.mjs",
    "tsconfig.json", "tailwind.config.js", "tailwind.config.ts",
    "requirements.txt", "pyproject.toml", "Pipfile", "manage.py",
    "Cargo.toml", "go.mod", "Dockerfile", "docker-compose.yml",
}


def iter_project_files(root, max_depth=4, include_hidden=False):
    root = Path(root)
    for current, dirs, files in os.walk(root):
        current_path = Path(current)
        depth = len(current_path.relative_to(root).parts)
        dirs[:] = [
            name for name in dirs
            if name not in EXCLUDED_DIRS
            and (include_hidden or not name.startswith("."))
        ]
        if depth >= max_depth:
            dirs[:] = []
        for name in sorted(files):
            if include_hidden or not name.startswith("."):
                yield current_path / name


def read_json(path):
    try:
        with path.open("r", encoding="utf-8") as handle:
            value = json.load(handle)
        return value if isinstance(value, dict) else {}
    except (OSError, UnicodeError, json.JSONDecodeError):
        return {}


def dependency_names(package):
    names = set()
    for field in ("dependencies", "devDependencies", "peerDependencies"):
        value = package.get(field, {})
        if isinstance(value, dict):
            names.update(value)
    return names


def detect_stack(root, files):
    root = Path(root)
    file_names = {path.name for path in files}
    package_path = next((path for path in files if path.name == "package.json"), None)
    package = read_json(package_path) if package_path else {}
    deps = dependency_names(package)
    frameworks = sorted(
        label for label, hints in FRAMEWORK_HINTS.items()
        if any(hint in deps for hint in hints)
    )

    if "pyproject.toml" in file_names or "requirements.txt" in file_names:
        frameworks.append("python")
        if "manage.py" in file_names:
            frameworks.append("django")
    if "Cargo.toml" in file_names:
        frameworks.append("rust")
    if "go.mod" in file_names:
        frameworks.append("go")

    languages = Counter()
    for path in files:
        suffix = path.suffix.lower()
        if suffix:
            languages[suffix.lstrip(".")] += 1

    configs = sorted(name for name in CONFIG_FILES if name in file_names)
    route_dirs = sorted({
        path.parent.relative_to(root).as_posix()
        for path in files
        if path.parent.name in {"app", "pages", "routes"}
        and any(part in {"src", "app", "pages", "routes"} for part in path.parts)
    })

    scripts = package.get("scripts", {})
    script_commands = {
        key: scripts[key] for key in ("dev", "start", "build", "test", "lint", "preview")
        if key in scripts and isinstance(scripts[key], str)
    }
    entrypoints = []
    for key in ("main", "module"):
        if isinstance(package.get(key), str):
            entrypoints.append(package[key])
    for key in ("dev", "start", "preview"):
        if key in script_commands:
            entrypoints.append(f"npm run {key}")

    return {
        "frameworks": sorted(set(frameworks)),
        "languages": dict(sorted(languages.items())),
        "configs": configs,
        "route_directories": route_dirs,
        "entrypoint_candidates": entrypoints,
        "package_scripts": script_commands,
    }


def inspect_project(root, max_depth=4, include_hidden=False):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Project path is not a directory: {root}")

    files = list(iter_project_files(root, max_depth, include_hidden))
    stack = detect_stack(root, files)
    top_level = sorted(
        path.name + ("/" if path.is_dir() else "")
        for path in root.iterdir()
        if include_hidden or not path.name.startswith(".")
    )
    return {
        "path": str(root),
        "max_depth": max_depth,
        "file_count": len(files),
        "top_level": top_level,
        **stack,
        "notes": [
            "Detection is heuristic and limited to the scanned depth.",
            "Excluded dependency, build, cache, and version-control directories.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Inspect a frontend project without modifying it.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--max-depth", type=int, default=4)
    parser.add_argument("--include-hidden", action="store_true")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args(argv)
    try:
        result = inspect_project(args.path, args.max_depth, args.include_hidden)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
