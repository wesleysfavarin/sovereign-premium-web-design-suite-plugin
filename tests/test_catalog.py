"""Offline checks for the distributed package. No network or third-party modules."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import json
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
SUITE = "premium-web-design-suite"


def plan(brief):
    with TemporaryDirectory() as tmp:
        f = Path(tmp) / "brief.md"
        f.write_text(brief, encoding="utf-8")
        run = subprocess.run([sys.executable, str(ROOT / "scripts/suite.py"), str(f)],
                             cwd=tmp, capture_output=True, check=True, text=True)
        return json.loads(run.stdout)


class CatalogTests(unittest.TestCase):
    def test_public_catalog(self):
        self.assertEqual(len(set(p["name"] for p in CATALOG["plugins"])), 6)
        for entry in CATALOG["plugins"]:
            folder = ROOT / entry["source"]["path"]
            name = entry["name"]
            manifest = json.loads((folder / "plugin.json").read_text())
            fallback = json.loads((folder / ".codex-plugin/plugin.json").read_text())
            self.assertEqual(name, manifest["name"])
            self.assertEqual(name, fallback["name"])
            self.assertEqual(manifest["version"], fallback["version"])
            self.assertIn("name: " + name, (folder / "skills" / name / "SKILL.md").read_text().splitlines())
            listed = set()
            for line in (folder / "SHA256SUMS").read_text().splitlines():
                digest, filename = line.split("  ", 1)
                file = folder / filename
                self.assertFalse(file.is_symlink())
                self.assertTrue(file.resolve().is_relative_to(folder.resolve()))
                self.assertEqual(hashlib.sha256(file.read_bytes()).hexdigest(), digest, filename)
                listed.add(filename)
            self.assertEqual(listed, {f.relative_to(folder).as_posix() for f in folder.rglob("*")
                                      if f.is_file() and f.name != "SHA256SUMS" and "__pycache__" not in f.parts})

    def test_demo(self):
        data = plan((ROOT / "demo/BRIEF.md").read_text())
        self.assertEqual(len(data["steps"]), 5)
        self.assertTrue(all(s["state"] == "verified" for s in data["steps"]))
        self.assertEqual(data["runs"], {})

    def test_quiet_dashboard(self):
        result = plan("Dashboard SaaS de estoque sem animações")
        self.assertEqual([s["name"] for s in result["steps"]], ["ui-ux-pro-max", "impeccable"])

    def test_unrelated(self):
        self.assertEqual(plan("Calcule a média dos valores")["steps"], [])

    def test_media(self):
        media = ROOT / "plugins" / SUITE / "skills" / SUITE / "scripts/media.py"
        self.assertEqual(subprocess.call([sys.executable, str(media), str(ROOT / "demo/site")]), 0)
        with TemporaryDirectory() as tmp:
            (Path(tmp) / "media.json").write_text("{}")
            (Path(tmp) / "unlisted.ttf").write_bytes(b"unlicensed")
            self.assertEqual(subprocess.run([sys.executable, str(media), tmp], capture_output=True).returncode, 1)


if __name__ == "__main__":
    unittest.main()
