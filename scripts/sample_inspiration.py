#!/usr/bin/env python3
import argparse
import json
import random
import sys
from pathlib import Path
from urllib.parse import urlsplit

DEFAULT_MANIFEST = Path(__file__).resolve().parent.parent / "assets" / "inspiration-sites.json"
REQUIRED_FIELDS = {"name", "url", "category", "styles", "learn"}


def normalized_url(url):
    parsed = urlsplit(url)
    return parsed.netloc.lower().removeprefix("www.") + parsed.path.rstrip("/")


def load_manifest(path=DEFAULT_MANIFEST):
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not read inspiration manifest: {exc}") from None
    entries = data.get("entries") if isinstance(data, dict) else None
    if not isinstance(entries, list) or not entries:
        raise ValueError("Inspiration manifest must contain a non-empty entries array")
    seen = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict) or not REQUIRED_FIELDS.issubset(entry):
            raise ValueError(f"Entry {index + 1} is missing required fields")
        if not isinstance(entry["styles"], list) or not entry["styles"]:
            raise ValueError(f"Entry {index + 1} must contain at least one style")
        parsed = urlsplit(entry["url"])
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"Entry {index + 1} has an invalid URL")
        key = normalized_url(entry["url"])
        if key in seen:
            raise ValueError(f"Duplicate inspiration URL: {entry['url']}")
        seen.add(key)
    return entries


def filter_entries(entries, categories=None, styles=None):
    category_set = {value.lower() for value in categories or []}
    style_set = {value.lower() for value in styles or []}
    return [
        entry for entry in entries
        if (not category_set or entry["category"].lower() in category_set)
        and (not style_set or any(style.lower() in style_set for style in entry["styles"]))
    ]


def sample_entries(entries, count=5, categories=None, styles=None, seed=None):
    if count < 1:
        raise ValueError("Count must be at least 1")
    pool = filter_entries(entries, categories, styles)
    if count > len(pool):
        raise ValueError(f"Requested {count} entries but only {len(pool)} match the filters")
    ordered = sorted(pool, key=lambda entry: normalized_url(entry["url"]))
    generator = random.Random(seed) if seed is not None else random.SystemRandom()
    return generator.sample(ordered, count), len(pool)


def build_report(entries, pool_size, count, categories=None, styles=None, seed=None, manifest_path=DEFAULT_MANIFEST):
    return {
        "manifest": str(manifest_path),
        "seed": seed,
        "filters": {"categories": categories or [], "styles": styles or []},
        "pool_size": pool_size,
        "sampled": count,
        "entries": entries,
        "next_step": "Inspect the URLs in a browser, extract transferable principles, and synthesize a product-specific direction. Do not clone layouts, copy, colors, or assets.",
    }


def markdown_report(report):
    lines = [
        "# Inspiration Sample",
        "",
        f"Pool: {report['pool_size']} matching sites. Sampled: {report['sampled']}.",
        "",
        "| Site | Category | Styles | Principle to inspect |",
        "| --- | --- | --- | --- |",
    ]
    for entry in report["entries"]:
        lines.append(
            f"| [{entry['name']}]({entry['url']}) | {entry['category']} | "
            f"{', '.join(entry['styles'])} | {entry['learn']} |"
        )
    lines.extend(["", report["next_step"], ""])
    return "\n".join(lines)


def split_values(values):
    result = []
    for value in values or []:
        result.extend(part.strip() for part in value.split(",") if part.strip())
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description="Sample curated UI references for principle extraction.")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--count", type=int, default=5)
    parser.add_argument("--category", action="append", help="Category filter; repeat or comma-separate values.")
    parser.add_argument("--style", action="append", help="Style filter; repeat or comma-separate values.")
    parser.add_argument("--seed", type=int, help="Seed for reproducible sampling.")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")
    parser.add_argument("--list-categories", action="store_true")
    parser.add_argument("--list-styles", action="store_true")
    args = parser.parse_args(argv)
    try:
        entries = load_manifest(args.manifest)
        if args.list_categories:
            print(json.dumps(sorted({entry["category"] for entry in entries}), indent=2))
            return 0
        if args.list_styles:
            print(json.dumps(sorted({style for entry in entries for style in entry["styles"]}), indent=2))
            return 0
        categories = split_values(args.category)
        styles = split_values(args.style)
        sampled, pool_size = sample_entries(entries, args.count, categories, styles, args.seed)
        report = build_report(sampled, pool_size, len(sampled), categories, styles, args.seed, args.manifest)
    except (ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(markdown_report(report) if args.format == "markdown" else json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
