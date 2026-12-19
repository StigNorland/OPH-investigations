"""Independent arithmetic for docs/OPH-AUDIT.md. Optional upstream JSON readout."""

import json
import math
import sys
import unittest
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path


@cache
def coefficient(n, load, single_weight):
    """Coefficient of z^load in (1 + single_weight*z + z^2)^n."""
    if load < 0 or load > 2 * n:
        return 0
    if not n:
        return 1
    return sum(
        weight * coefficient(n - 1, load - j, single_weight)
        for j, weight in enumerate((1, single_weight, 1))
    )


def opening(total=None):
    # The completion count d uses unit weights. The actual outside probability
    # uses weights 1,5,1, also after conditioning on a total load.
    records = {}
    for x in product(range(3), repeat=4):
        if total is None:
            d, weight, norm = 3**16, 7**16, 7**20
        else:
            d = coefficient(16, total - sum(x), 1)
            weight = coefficient(16, total - sum(x), 5)
            norm = coefficient(20, total, 5)
        records[x] = (Fraction(weight * 5 ** x.count(1), norm), d)
    return records


class FiniteScreen(unittest.TestCase):
    def test_product(self):
        r = opening()
        self.assertEqual(sum(p for p, d in r.values()), 1)
        # exp of the derivative in the direction e_i - e_j.
        for i, (pi, di) in r.items():
            for j, (pj, dj) in r.items():
                self.assertEqual(
                    pj * di / (pi * dj), Fraction(5) ** (j.count(1) - i.count(1))
                )

    def test_conserved_total(self):
        r = opening(20)
        self.assertEqual(sum(p for p, d in r.values()), 1)
        # Test every setting of the other two homes for an internal 02 or 20 versus 11.
        for tail in product(range(3), repeat=2):
            for pair in [(0, 2), (2, 0)]:
                pi, di = r[pair + tail]
                pj, dj = r[(1, 1) + tail]
                self.assertEqual(di, dj)
                self.assertEqual(pj / pi, 25)
        # Reweighting even totals cannot change the odd-spare gate frequency.
        a, b = (0, 2, 1, 1), (1, 1, 1, 1)

        def odd(p):
            return sum(v for x, v in p.items() if (x[0] + x[1]) % 2)

        p = {x: v for x, (v, d) in r.items()}
        before = odd(p)
        for sign in (-1, 1):
            q = p.copy()
            delta = sign * p[a] / 2
            q[a] += delta
            q[b] -= delta
            self.assertEqual(odd(q), before)
            self.assertEqual(sum(q.values()), 1)
            self.assertGreater(min(q.values()), 0)

    def test_fixed_counts(self):
        # Equal global weights, five-home marginal. Compute p by drawing
        # without replacement, d independently by counting completions.
        counts = (3, 14, 3)
        z = math.comb(20, 3) * math.comb(17, 3)
        self.assertEqual(z, 775200)
        size = 0
        for x in product(range(3), repeat=5):
            left = list(counts)
            p = Fraction(1)
            for k, j in enumerate(x):
                p *= Fraction(left[j], 20 - k)
                left[j] -= 1
            if min(left) < 0:
                self.assertEqual(p, 0)
                continue
            d = math.factorial(15) // math.prod(math.factorial(i) for i in left)
            size += d
            self.assertEqual(p, Fraction(d, z))
        self.assertEqual(size, z)


def check_registration(folder):
    """Use published separate decisions. Never impute a missing lag from a joint word."""

    def read(file):
        return json.loads((folder / file).read_text())

    repeat = read("repeat.json")
    samples = [
        (
            read("prefix.json")["spindle"]["cases"],
            read("period.json")["spindle"]["cases"],
        ),
        (repeat["decisions"], repeat["cases"]),
    ]
    for cases, meters in samples:
        assert cases.keys() == meters.keys()
        ratios = []
        flips = []
        incomplete = []
        changes = []
        for name, row in cases.items():
            start, end, _ = row["launch"]
            shifts = []
            for reader in ("calibrated", "direction"):
                near, far = (row["decisions"][g][reader][:2] for g in ("near", "far"))
                if None in near + far:
                    assert reader == "direction"
                    incomplete.append(name)
                    continue
                assert all(
                    [r[1] for r in pair] == row["truth"][:2] for pair in (near, far)
                )
                n, f = (end - start + pair[1][0] - pair[0][0] for pair in (near, far))
                shifts.append(f - n)
                if reader == "calibrated":
                    assert all(far[k][0] > near[k][0] for k in (0, 1))
                    assert (n, f) == tuple(
                        meters[name][g]["labels"] for g in ("near", "far")
                    )
                    ratios.append(f / n)
                    changes.append(f - n)
            if len(shifts) == 2 and shifts[0] * shifts[1] < 0:
                flips.append((name, *shifts))

        def mean(xs):
            return math.exp(math.fsum(math.log(x) for x in xs) / len(xs))

        loo = [mean(ratios[:j] + ratios[j + 1 :]) for j in range(len(ratios))]
        print(
            len(cases),
            "shorter/equal/longer",
            *[sum((x > 0) - (x < 0) == s for x in changes) for s in (-1, 0, 1)],
        )
        print("geometric ratio", mean(ratios), "leave one out", min(loo), max(loo))
        print("opposite signs", flips, "incomplete", incomplete)
    scores = read("receiver.json")
    cutoff = math.sqrt(math.log(10000) / 2)
    assert math.isclose(cutoff, scores["threshold"])
    cutoff += 1e-6  # The stored threshold excludes the decision margin in receiver.py.
    for law in ("spindle", "loom"):
        for model, entry in scores[law].items():
            assert (entry["score"] > cutoff) == entry["rejected"]
            if model == "apparatus":
                print(
                    law,
                    "RMS lower bound",
                    (entry["score"] - cutoff) / math.sqrt(scores["signs"]),
                )


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--registration":
        if not __debug__:
            raise SystemExit("Run without -O to enable checks.")
        check_registration(Path(sys.argv[2]))
    else:
        unittest.main()
