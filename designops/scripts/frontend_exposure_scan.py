#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDED_DIRS = {".git", "node_modules", "dist", "build", ".next", "coverage", ".venv", "venv", "__pycache__"}
SCAN_EXTENSIONS = {
    ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".html", ".css", ".json",
    ".env", ".yaml", ".yml", ".toml", ".py", ".map",
}
PATTERNS = (
    ("private-key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,255}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("stripe-secret", re.compile(r"\bsk_(?:live|test)_[0-9A-Za-z]{16,}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    (
        "assigned-secret",
        re.compile(
            r"(?i)\b(?:api[_-]?key|secret|token|password|passwd|private[_-]?key|access[_-]?key)\b"
            r"\s*[:=]\s*[\"']([^\"'\r\n]{8,})[\"']"
        ),
    ),
)
PLACEHOLDERS = {"example", "changeme", "placeholder", "your_token", "your_api_key", "xxxxxxxx", "test-token"}


def iter_scan_files(root, include_hidden=True):
    root = Path(root)
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if not include_hidden and any(part.startswith(".") for part in relative.parts):
            continue
        name = path.name.lower()
        if path.suffix.lower() in SCAN_EXTENSIONS or name == ".env" or name.startswith(".env."):
            yield path


def is_placeholder(value):
    normalized = value.strip().lower()
    if normalized in PLACEHOLDERS:
        return True
    if len(set(normalized)) <= 2:
        return True
    return normalized.startswith(("your_", "your-", "replace_", "replace-", "<", "${", "process.env"))


def scan_file(path):
    findings = []
    try:
        if path.stat().st_size > 2_000_000:
            return findings
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return findings
    for rule, pattern in PATTERNS:
        for match in pattern.finditer(text):
            if rule == "assigned-secret" and is_placeholder(match.group(1)):
                continue
            line = text.count("\n", 0, match.start()) + 1
            findings.append({"path": str(path), "line": line, "rule": rule})
    for match in re.finditer(r"sourceMappingURL\s*=\s*([^\s*]+\.map)", text):
        line = text.count("\n", 0, match.start()) + 1
        findings.append({"path": str(path), "line": line, "rule": "source-map-reference"})
    return findings


def scan_frontend(root, include_hidden=True):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Project path is not a directory: {root}")
    findings = []
    unreadable = []
    scanned = 0
    for path in iter_scan_files(root, include_hidden):
        scanned += 1
        try:
            if path.stat().st_size > 2_000_000:
                unreadable.append({"path": str(path), "reason": "file-too-large"})
                continue
            path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            unreadable.append({"path": str(path), "reason": "unreadable"})
            continue
        findings.extend(scan_file(path))
    return {
        "path": str(root),
        "summary": {
            "files_scanned": scanned,
            "findings": len(findings),
            "unreadable_or_skipped": len(unreadable),
            "rules": sorted({item["rule"] for item in findings}),
        },
        "findings": findings,
        "unreadable_or_skipped": unreadable,
        "notes": [
            "Matched secret values are never included in output.",
            "Findings require manual review and are not proof of a real exposed credential.",
            "Source-map references indicate a file to review, not automatic disclosure.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan frontend files for likely secret exposure without printing values.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--exclude-hidden", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = scan_frontend(args.path, not args.exclude_hidden)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["summary"]["findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
