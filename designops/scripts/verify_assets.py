#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

SOURCE_EXTENSIONS = {".html", ".css", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte"}
ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".svg", ".ico",
    ".css", ".js", ".mjs", ".woff", ".woff2", ".ttf", ".otf", ".mp4",
    ".webm", ".mp3", ".wav", ".ogg", ".pdf", ".json", ".xml", ".txt",
}
EXCLUDED_DIRS = {".git", "node_modules", "dist", "build", ".next", "coverage", ".venv", "venv"}
IGNORED_SCHEMES = {"data", "mailto", "tel", "javascript", "blob", "#"}


def iter_source_files(root):
    root = Path(root)
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SOURCE_EXTENSIONS:
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def extract_references(path, text):
    references = []
    suffix = path.suffix.lower()
    if suffix == ".html":
        for match in re.finditer(r"\b(?:src|poster)\s*=\s*[\"']([^\"']+)[\"']", text, re.I):
            references.append((match.group(1), "attribute"))
        for match in re.finditer(r"\bsrcset\s*=\s*[\"']([^\"']+)[\"']", text, re.I):
            for candidate in match.group(1).split(","):
                value = candidate.strip().split()
                if value:
                    references.append((value[0], "srcset"))
        for match in re.finditer(r"\bhref\s*=\s*[\"']([^\"']+)[\"']", text, re.I):
            value = match.group(1)
            if Path(urlsplit(value).path).suffix.lower() in ASSET_EXTENSIONS:
                references.append((value, "href"))
    if suffix == ".css":
        references.extend((match.group(1), "url") for match in re.finditer(r"url\(\s*[\"']?([^\"')\s]+)", text, re.I))
    if suffix in {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue", ".svelte"}:
        patterns = (
            r"\bfrom\s+[\"']([^\"']+)[\"']",
            r"\bimport\s*\(\s*[\"']([^\"']+)[\"']\s*\)",
            r"\bnew\s+URL\s*\(\s*[\"']([^\"']+)[\"']",
        )
        for pattern in patterns:
            references.extend((match.group(1), "import") for match in re.finditer(pattern, text))
    return references


def classify_reference(root, source, reference):
    value = reference.strip()
    if not value:
        return "skipped", "empty", None
    parsed = urlsplit(value)
    if parsed.scheme in {"http", "https"}:
        return "remote", None, value
    if parsed.scheme and parsed.scheme not in IGNORED_SCHEMES:
        return "skipped", "unsupported-scheme", None
    if value.startswith(("#", "//")):
        return "skipped", "non-file-reference", None
    if any(marker in value for marker in ("${", "{{", "<%", "@", "~")):
        return "skipped", "dynamic-or-alias", None
    local_value = parsed.path
    if not Path(local_value).suffix and not local_value.startswith(("/", ".")):
        return "skipped", "bare-module", None
    if local_value.startswith("/"):
        target = root / local_value.lstrip("/")
    else:
        target = source.parent / local_value
    return "local", None, target.resolve()


def check_remote(url, timeout):
    request = Request(url, method="HEAD", headers={"User-Agent": "DesignOps-Asset-Verifier/1.0"})
    try:
        with urlopen(request, timeout=timeout) as response:
            return {"url": url, "status": response.status, "ok": 200 <= response.status < 400}
    except HTTPError as exc:
        if exc.code in {405, 501}:
            try:
                with urlopen(Request(url, headers={"User-Agent": "DesignOps-Asset-Verifier/1.0"}), timeout=timeout) as response:
                    return {"url": url, "status": response.status, "ok": 200 <= response.status < 400}
            except (HTTPError, URLError, OSError) as fallback:
                return {"url": url, "status": getattr(fallback, "code", None), "ok": False, "error": type(fallback).__name__}
        return {"url": url, "status": exc.code, "ok": False, "error": "HTTPError"}
    except (URLError, OSError) as exc:
        return {"url": url, "status": None, "ok": False, "error": type(exc).__name__}


def verify_assets(root, check_remote_urls=False, timeout=5, remote_limit=50):
    root = Path(root).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Project path is not a directory: {root}")
    checked = []
    missing = []
    skipped = []
    remote = []
    seen = set()
    for source in iter_source_files(root):
        try:
            text = source.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            skipped.append({"source": str(source), "reason": "unreadable"})
            continue
        for reference, kind in extract_references(source, text):
            key = (str(source), reference)
            if key in seen:
                continue
            seen.add(key)
            category, reason, target = classify_reference(root, source, reference)
            if category == "skipped":
                skipped.append({"source": str(source), "reference": reference, "reason": reason})
            elif category == "local":
                exists = target.is_file()
                record = {"source": str(source), "reference": reference, "kind": kind, "resolved": str(target), "exists": exists}
                checked.append(record)
                if not exists:
                    missing.append(record)
            elif category == "remote":
                remote.append(reference)
    remote_results = []
    if check_remote_urls:
        for url in sorted(set(remote))[:remote_limit]:
            remote_results.append(check_remote(url, timeout))
    return {
        "path": str(root),
        "summary": {
            "references_seen": len(seen),
            "local_checked": len(checked),
            "local_missing": len(missing),
            "remote_found": len(set(remote)),
            "remote_checked": len(remote_results),
            "remote_failed": sum(not item["ok"] for item in remote_results),
            "skipped": len(skipped),
        },
        "checked": checked,
        "missing": missing,
        "remote": remote_results,
        "skipped": skipped,
        "notes": [
            "Remote URLs are not requested unless --check-remote is supplied.",
            "Aliases, dynamic paths, and bare module imports are reported as skipped.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify local and optionally remote asset references.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--check-remote", action="store_true")
    parser.add_argument("--timeout", type=float, default=5)
    parser.add_argument("--remote-limit", type=int, default=50)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = verify_assets(args.path, args.check_remote, args.timeout, args.remote_limit)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if result["summary"]["local_missing"] or result["summary"]["remote_failed"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
