"""Fast invariant and provenance checks for the independent follow-up runs."""

import hashlib
import json
import unittest
from pathlib import Path

import numpy as np

from instruments import equilibrium, remnants, telegraph

BASE = Path(__file__).resolve().parents[1]
RECORD = BASE / "results" / "followup" / "diagnostics"


class Followup(unittest.TestCase):
    def test_restoring_precision(self):
        result = equilibrium.restoring()
        self.assertAlmostEqual(result["convolution"], result["analytic"], places=14)
        self.assertFalse(result["nominal_rounding_match"])
        lo, hi = result["common_interval"]
        self.assertLess(lo, 6 * np.pi / 100)
        self.assertLess(6 * np.pi / 100, hi)
        self.assertLess(hi, result["stated_k"])

    def test_frozen_patch_limit(self):
        result = telegraph.patch(0, 0.6)
        self.assertAlmostEqual(result["block_sd"], np.sqrt(5), places=12)
        self.assertLess(abs(telegraph.halftrace(1.0)), 1)
        self.assertGreater(abs(telegraph.halftrace(1.65)), 1)

    def test_signed_window_observations(self):
        dx = 0.1
        x = (np.arange(3000) - 1499.5) * dx
        y = np.exp(-0.1 * (abs(x) - 50) ** 2) + np.exp(-0.1 * (abs(x) - 100) ** 2)
        v = 1j * np.sign(x) * np.sign(abs(x) - 75) * y
        row = remnants.measure(400.0, x, y, v, dx)
        self.assertAlmostEqual(row["Q"], 0, places=12)
        for key, target in [("positive", -50), ("negative", -100)]:
            self.assertAlmostEqual(row[key]["x"], target)
            self.assertLess(row[key]["r6"]["mirror_error"], 1e-12)

    def test_stored_records(self):
        environment = json.loads((RECORD / "environment.json").read_text())
        expected = {"equilibrium", "conventions", "telegraph", "remnants"}
        self.assertEqual(set(environment["suites"]), expected)
        for name, digest in environment["sha256"].items():
            self.assertEqual(
                hashlib.sha256(
                    (
                        BASE
                        / (
                            "docs/ARCHIVE-ORIGINAL.sha256"
                            if name == "SHA256SUMS"
                            else name
                        )
                    ).read_bytes()
                ).hexdigest(),
                digest,
                name,
            )
        for name in expected:
            report = json.loads((RECORD / (name + ".json")).read_text())
            self.assertTrue(report["checks"])
            self.assertTrue(all(x is True for x in report["checks"].values()))
        saved = json.loads((RECORD / "remnants.json").read_text())
        self.assertEqual(
            saved["cpp_sha256"],
            hashlib.sha256(
                (BASE / "instruments" / "charge_line.cpp").read_bytes()
            ).hexdigest(),
        )
        self.assertEqual([r["dx"] for r in saved["levels"]], [0.2, 0.1, 0.05, 0.025])
        self.assertEqual(saved["half_step"]["steps"], 2 * saved["levels"][-1]["steps"])


if __name__ == "__main__":
    unittest.main()
