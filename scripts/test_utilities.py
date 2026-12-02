import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

from frontend_exposure_scan import scan_frontend
from inspect_project import inspect_project
from scan_slop_patterns import scan_slop_patterns
from sample_inspiration import load_manifest, sample_entries
from verify_assets import verify_assets


class ProjectInspectionTests(unittest.TestCase):
    def test_detects_stack_and_ignores_dependencies(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "package.json").write_text(
                json.dumps({"dependencies": {"react": "19.0.0"}, "scripts": {"dev": "vite"}}),
                encoding="utf-8",
            )
            (root / "src" / "app").mkdir(parents=True)
            (root / "src" / "app" / "page.tsx").write_text("export default function Page() {}", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignored.js").write_text("", encoding="utf-8")

            result = inspect_project(root)

            self.assertIn("react", result["frameworks"])
            self.assertIn("src/app", result["route_directories"])
            self.assertEqual(result["file_count"], 2)
            self.assertEqual(result["package_scripts"]["dev"], "vite")


class AssetVerificationTests(unittest.TestCase):
    def test_reports_missing_local_assets_without_network_access(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "assets").mkdir()
            (root / "assets" / "logo.svg").write_text("<svg></svg>", encoding="utf-8")
            (root / "index.html").write_text(
                '<img src="/assets/logo.svg"><img src="/assets/missing.png">'
                '<link href="https://example.com/styles.css" rel="stylesheet">',
                encoding="utf-8",
            )

            result = verify_assets(root)

            self.assertEqual(result["summary"]["local_checked"], 2)
            self.assertEqual(result["summary"]["local_missing"], 1)
            self.assertEqual(result["summary"]["remote_checked"], 0)
            self.assertEqual(result["missing"][0]["reference"], "/assets/missing.png")


class FrontendExposureTests(unittest.TestCase):
    def test_redacts_secret_values_and_reports_source_map(self):
        secret = "sk_live_1234567890abcdef12345678"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "app.js").write_text(
                f'const key = "{secret}";\n//# sourceMappingURL=app.js.map\n',
                encoding="utf-8",
            )

            result = scan_frontend(root)
            output = json.dumps(result)

            self.assertEqual(result["summary"]["findings"], 2)
            self.assertIn("stripe-secret", result["summary"]["rules"])
            self.assertIn("source-map-reference", result["summary"]["rules"])
            self.assertNotIn(secret, output)

    def test_ignores_obvious_placeholders(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "config.js").write_text('const password = "changeme";', encoding="utf-8")

            result = scan_frontend(root)

            self.assertEqual(result["summary"]["findings"], 0)


class SlopPatternTests(unittest.TestCase):
    def test_detects_common_generic_design_signals(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "styles.css").write_text(
                ".hero { background: linear-gradient(135deg, #8b5cf6, #3b82f6); "
                "border-radius: 48px; backdrop-filter: blur(20px); }\n"
                ".title { background-clip: text; }\n",
                encoding="utf-8",
            )
            (root / "index.html").write_text(
                "<h1>Supercharge your workflow</h1><a>Get started</a><a>Learn more</a>",
                encoding="utf-8",
            )

            result = scan_slop_patterns(root)

            self.assertIn("purple-gradient", result["summary"]["rules"])
            self.assertIn("gradient-text", result["summary"]["rules"])
            self.assertIn("glass-surface", result["summary"]["rules"])
            self.assertIn("oversized-radius", result["summary"]["rules"])
            self.assertIn("generic-copy", result["summary"]["rules"])
            self.assertIn("paired-generic-ctas", result["summary"]["rules"])
            self.assertGreaterEqual(result["summary"]["high"], 1)

    def test_does_not_flag_restrained_styles(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "styles.css").write_text(
                ":root { --paper: #f3efe5; --ink: #181816; --accent: #d9502b; }\n"
                ".card { border-radius: 8px; border: 1px solid var(--ink); }",
                encoding="utf-8",
            )

            result = scan_slop_patterns(root)

            self.assertEqual(result["summary"]["signals"], 0)

    def test_flags_stack_talk_in_visible_copy_but_not_in_comments(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text(
                "<footer>Built as a static page. No framework, no build step.</footer>",
                encoding="utf-8",
            )
            (root / "app.js").write_text(
                "/* rewrites every link: no framework, no build step, no network */\n"
                "// built with react stays in a comment\n"
                "export const ready = true;\n",
                encoding="utf-8",
            )

            result = scan_slop_patterns(root)

            self.assertIn("stack-talk-in-copy", result["summary"]["rules"])
            flagged = [f for f in result["findings"] if f["rule"] == "stack-talk-in-copy"]
            self.assertTrue(all(f["path"].endswith("index.html") for f in flagged))
            self.assertTrue(all(f["line"] == 1 for f in flagged))

    def test_does_not_flag_unrelated_prose_as_stack_talk(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_text(
                "<p>We built this for you. Static analysis is harder than it looks.</p>",
                encoding="utf-8",
            )

            result = scan_slop_patterns(root)

            self.assertEqual(result["summary"]["signals"], 0)

class InspirationSamplerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entries = load_manifest(SCRIPTS.parent / "assets" / "inspiration-sites.json")

    def test_manifest_has_100_unique_sites(self):
        self.assertEqual(len(self.entries), 100)
        self.assertEqual(len({entry["url"] for entry in self.entries}), 100)

    def test_same_seed_is_reproducible(self):
        first, _ = sample_entries(self.entries, count=5, seed=42)
        second, _ = sample_entries(self.entries, count=5, seed=42)
        self.assertEqual([entry["url"] for entry in first], [entry["url"] for entry in second])

    def test_filters_are_respected(self):
        sampled, pool_size = sample_entries(self.entries, count=3, categories=["dashboard"], styles=["dark"], seed=7)
        self.assertGreaterEqual(pool_size, 3)
        self.assertTrue(all(entry["category"] == "dashboard" for entry in sampled))
        self.assertTrue(all("dark" in entry["styles"] for entry in sampled))

    def test_impossible_count_is_rejected(self):
        with self.assertRaises(ValueError):
            sample_entries(self.entries, count=101, seed=1)


if __name__ == "__main__":
    unittest.main()
