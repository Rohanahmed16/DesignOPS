#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDED_DIRS = {".git", ".qoder", "node_modules", "dist", "build", ".next", "coverage", ".venv", "venv", "__pycache__"}
SOURCE_EXTENSIONS = {".html", ".css", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte"}
RULES = (
    (
        "purple-gradient",
        "high",
        re.compile(r"(?:linear|radial|conic)-gradient\([^;\n]*(?:#(?:6d28d9|7c3aed|8b5cf6|9333ea|a855f7|c026d3)|\b(?:purple|violet|indigo)\b)", re.I),
    ),
    ("gradient-text", "medium", re.compile(r"background-clip\s*:\s*text|text-fill-color\s*:\s*transparent", re.I)),
    ("glass-surface", "medium", re.compile(r"backdrop-filter\s*:\s*blur", re.I)),
    ("radial-orb-signal", "medium", re.compile(r"radial-gradient\([^;\n]*(?:circle|closest-side|farthest-side)", re.I)),
    ("oversized-radius", "medium", re.compile(r"border-radius\s*:[^;\n]*\b(?:[3-9]\d|[1-9]\d{2,})px", re.I)),
    ("heavy-shadow", "low", re.compile(r"box-shadow\s*:[^;\n]{100,}", re.I)),
    (
        "generic-copy",
        "medium",
        re.compile(r"\b(?:supercharge|revolutionize|seamlessly|unlock|elevate|empower|cutting-edge|game-changing)\b", re.I),
    ),
    ("inflated-metric", "medium", re.compile(r"\b(?:10x|100\+|99\.9%)\b", re.I)),
)
CTA_PAIR = re.compile(r"\b(?:get\s+started|start\s+now)\b", re.I)
SECONDARY_CTA = re.compile(r"\b(?:learn\s+more|discover\s+more|explore\s+more)\b", re.I)

# Implementation talk that leaks into visible copy. The interface describes the
# product, not the tooling that produced it.
STACK_TALK = re.compile(
    r"\b(?:"
    r"no\s+(?:framework|build\s+step|dependencies|libraries|backend|server)\b"
    r"|built\s+(?:with|in|on)\s+(?:react|vue|svelte|angular|next\.?js|nuxt|astro|jquery|tailwind|bootstrap|html|css|javascript)\b"
    r"|powered\s+by\s+(?:react|vue|next|node|openai|gpt)\b"
    r"|made\s+(?:with|in)\s+(?:react|vue|svelte|angular|html|css|javascript|love)\b"
    r"|vanilla\s+(?:js|javascript|html|css)\b"
    r"|static\s+(?:site|page|html)\b"
    r")",
    re.I,
)

JS_LIKE = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte"}


def strip_comments(text, suffix):
    """Blank out comments, preserving newlines so reported line numbers stay accurate.

    Notes about the implementation belong in source, not in the interface, so a
    comment mentioning the stack must not be reported as visible copy.
    """
    def blank(match):
        return "\n" * match.group(0).count("\n")

    out = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    out = re.sub(r"/\*.*?\*/", blank, out, flags=re.S)
    if suffix.lower() in JS_LIKE:
        out = re.sub(r"^\s*//.*$", blank, out, flags=re.M)
    return out


def iter_source_files(root):
    root = Path(root)
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SOURCE_EXTENSIONS:
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def scan_file(path):
    findings = []
    try:
        if path.stat().st_size > 2_000_000:
            return findings, "file-too-large"
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return findings, "unreadable"
    for rule, severity, pattern in RULES:
        for match in pattern.finditer(text):
            findings.append({
                "path": str(path),
                "line": text.count("\n", 0, match.start()) + 1,
                "rule": rule,
                "severity": severity,
            })
    visible = strip_comments(text, path.suffix)
    for match in STACK_TALK.finditer(visible):
        findings.append({
            "path": str(path),
            "line": visible.count("\n", 0, match.start()) + 1,
            "rule": "stack-talk-in-copy",
            "severity": "medium",
        })
    if CTA_PAIR.search(text) and SECONDARY_CTA.search(text):
        findings.append({"path": str(path), "line": 1, "rule": "paired-generic-ctas", "severity": "medium"})
    return findings, None


def scan_slop_patterns(root):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Project path is not a directory: {root}")
    findings = []
    skipped = []
    scanned = 0
    for path in iter_source_files(root):
        scanned += 1
        file_findings, reason = scan_file(path)
        findings.extend(file_findings)
        if reason:
            skipped.append({"path": str(path), "reason": reason})
    severity_counts = {level: sum(item["severity"] == level for item in findings) for level in ("high", "medium", "low")}
    return {
        "path": str(root),
        "summary": {
            "files_scanned": scanned,
            "signals": len(findings),
            "high": severity_counts["high"],
            "medium": severity_counts["medium"],
            "low": severity_counts["low"],
            "rules": sorted({item["rule"] for item in findings}),
            "skipped": len(skipped),
        },
        "findings": findings,
        "skipped": skipped,
        "notes": [
            "Signals are review prompts, not proof that a design is bad.",
            "Explicit user direction or a documented brand reason may justify a signal.",
            "Use the Anti-Slop Quality Gate and rendered screenshots for final judgment.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan source files for common generic-AI design signals.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--strict", action="store_true", help="Exit with status 1 when signals are found.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = scan_slop_patterns(args.path)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if args.strict and result["summary"]["signals"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
