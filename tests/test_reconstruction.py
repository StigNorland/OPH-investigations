"""Fast checks that do not require recompiling or running the long simulations."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

from instruments import cube, geometry, replay
from verify import ROOT, verify


class Archive(unittest.TestCase):
    def test_intact(self):
        original = (ROOT / "docs/ARCHIVE-ORIGINAL.sha256").read_text().splitlines()
        self.assertEqual(len(original), 313)
        for line in original:
            digest, name = line.split("  ", 1)
            path = ROOT / name
            if path.name == "README.md":
                path = path.with_name("ORIGINAL.md")
            self.assertEqual(
                hashlib.sha256(path.read_bytes()).hexdigest(), digest, name
            )
        self.assertEqual(
            verify(), 313 + len(list((ROOT / "archive").rglob("README.md")))
        )

    def test_changed_missing_extra_and_duplicate(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            p = root / "archive/a"
            p.parent.mkdir()
            line = hashlib.sha256(b"a").hexdigest() + "  archive/a\n"
            manifest = root / "SHA256SUMS"
            manifest.write_text(line)
            for mode in ("missing", "modified", "correct", "extra", "duplicate"):
                with self.subTest(mode=mode):
                    if mode == "modified":
                        p.write_bytes(b"b")
                    if mode == "correct":
                        p.write_bytes(b"a")
                        self.assertEqual(verify(root), 1)
                        continue
                    if mode == "extra":
                        (root / "archive/b").touch()
                    if mode == "duplicate":
                        (root / "archive/b").unlink()
                        manifest.write_text(line * 2)
                    with self.assertRaises(ValueError):
                        verify(root)

    def test_compare(self):
        self.assertFalse(replay.compare([1], [1, 2]))
        self.assertFalse(replay.compare({"x": 1}, {"y": 1}))
        self.assertTrue(replay.compare([["unit", "2.1"]], [["unit", "2.1000001"]]))
        self.assertFalse(replay.compare(-0.08821885676538899, -0.08821391570688508))


class Controls(unittest.TestCase):
    def test_closure(self):
        np.testing.assert_array_equal(geometry.C @ geometry.D, 0)
        np.testing.assert_allclose(np.linalg.eigvalsh(geometry.L)[4:9], 6, atol=1e-12)

    def test_fermion_frame(self):
        np.testing.assert_array_equal(cube.A @ cube.A, 3 * np.eye(8))
        for spin in [0, 1]:
            p = cube.Probe(spin)
            z, _ = p.frame(0.0)
            np.testing.assert_allclose(z.conj().T @ z, np.eye(8), atol=1e-13)
            np.testing.assert_allclose(z.conj().T @ p.normal(0.0), 0, atol=1e-13)

    def test_fresh_results_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "trial"
            cmd = [sys.executable, str(ROOT / "run.py"), "geometry", "--out", str(out)]
            first = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            original = (out / "geometry.json").read_bytes()
            self.assertTrue(all(json.loads(original)["checks"].values()))
            repeat = subprocess.run(cmd, capture_output=True)
            self.assertNotEqual(repeat.returncode, 0)
            self.assertEqual(original, (out / "geometry.json").read_bytes())


class SavedResults(unittest.TestCase):
    def test_reference_record(self):
        # Check exactly which comparisons failed at capture. No rerun result is overridden.
        expected = {
            ("bridge12", "results.json"),
            ("bridge12", "trace_frozen.csv"),
            ("bridge", "E101 restoring coefficient at stated k"),
        }
        found = set()
        seen = set()
        saved = ROOT / "results"
        listed = subprocess.check_output(
            [sys.executable, str(ROOT / "run.py"), "--list"], text=True
        )
        suites = {line.split()[0] for line in listed.splitlines()}
        for path in saved.glob("*/environment.json"):
            env = json.loads(path.read_text())
            for name, sha in env["sha256"].items():
                self.assertEqual(
                    hashlib.sha256(
                        (
                            ROOT
                            / (
                                "docs/ARCHIVE-ORIGINAL.sha256"
                                if name == "SHA256SUMS"
                                else name
                            )
                        ).read_bytes()
                    ).hexdigest(),
                    sha,
                    name,
                )
            for key in env["suites"]:
                self.assertNotIn(key, seen)
                seen.add(key)
                report = json.loads((path.parent / (key + ".json")).read_text())
                self.assertNotIn("error", report)
                self.assertTrue(report["checks"])
                for k, v in report["checks"].items():
                    self.assertIs(type(v), bool)
                    if not v:
                        found.add((key, k))
        self.assertEqual(seen, suites)
        self.assertEqual(found, expected)


if __name__ == "__main__":
    unittest.main()
