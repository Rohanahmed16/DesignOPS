import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))

from frontend_exposure_scan import scan_frontend
from inspect_project import inspect_project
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


if __name__ == "__main__":
    unittest.main()
