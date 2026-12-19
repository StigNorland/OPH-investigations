"""Navigation, per-experiment provenance and standalone execution."""

import os
import re
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from experiments import runner

ROOT = runner.ROOT


class Layout(unittest.TestCase):
    def test_navigation(self):
        for base, dirs, files in os.walk(ROOT):
            dirs[:] = [
                name
                for name in dirs
                if not name.startswith(".") and name != "__pycache__"
            ]
            folder = Path(base)
            index = folder / "README.md"
            self.assertTrue(index.is_file(), index)
            for doc in folder.glob("*.md"):
                if doc != index and ROOT / "archive" in doc.parents:
                    continue  # Historical documents preserve their original paths.
                targets = set()
                for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
                    url = urlsplit(link)
                    if not url.scheme and url.path:
                        target = (folder / unquote(url.path)).resolve()
                        self.assertTrue(target.exists(), (doc, link))
                        targets.add(target)
                if doc == index:
                    for child in dirs + files:
                        if child != index.name and not child.endswith(".pyc"):
                            self.assertIn(folder / child, targets, index)

    def test_selections(self):
        reports = runner.archive_reports()
        selected = set()
        reviews = {}
        seen = set()
        for folder in (ROOT / "experiments").glob("*/E*"):
            config = runpy.run_path(str(folder / "run.py"))
            identifier = config["IDENTIFIER"]
            self.assertEqual(identifier, folder.name)
            self.assertNotIn(identifier, seen)
            seen.add(identifier)
            sources = config["SOURCES"]
            saved = runner.read(folder / "results.json")
            self.assertEqual(
                saved, runner.saved(identifier, sources, reports), identifier
            )
            if saved["failed"]:
                reviews[identifier] = len(saved["failed"])
            for name, recipe in sources.items():
                selected.update((name, key) for key in recipe["checks"])
                model = "replay" if name in runner.replay.CASES else name
                self.assertTrue((ROOT / "instruments" / (model + ".py")).is_file())
        self.assertEqual(reviews, {"E101": 1, "E112": 2})
        expected = {
            (name, key)
            for name, path in reports.items()
            for key in runner.read(path)["checks"]
        }
        self.assertEqual(
            expected - selected,
            {("dm", "control_results.json"), ("dm", "archived DM thresholds")},
        )

    def test_shared_suite_isolation(self):
        for identifier, code in [("E101", 1), ("E102", 0)]:
            folder = ROOT / "experiments/Bridge" / identifier
            with tempfile.TemporaryDirectory() as tmp:
                out = Path(tmp) / "fresh"
                result = subprocess.run(
                    [sys.executable, "run.py", "--out", str(out)],
                    cwd=folder,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)
                actual = runner.read(out / "results.json")
                self.assertEqual(
                    actual["failed"], runner.read(folder / "results.json")["failed"]
                )
                self.assertEqual(actual["id"], identifier)
