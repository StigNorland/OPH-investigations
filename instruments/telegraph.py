"""E071. Exact crossing-time moments conditional on independent telegraph patches."""

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq


def patch(rate, delta):
    # Generator in distance, not time. Start a patch in either state with probability 1/2.
    v = np.sqrt(1 + delta * np.array([-1.0, 1.0]))
    R = np.diag(1 / v)
    L = rate * R @ np.array([[-1.0, 1.0], [1.0, -1.0]])
    # Differentiate exp[(L+zR)x]1 four times, all at z=0, using one block exponential.
    generator = np.kron(np.eye(5), L) + np.kron(np.diag(np.arange(1.0, 5), -1), R)
    raw = (expm(generator) @ np.r_[1.0, 1.0, np.zeros(8)]).reshape(5, 2).mean(axis=1)
    m = raw[1]
    variance = raw[2] - m * m
    mu4 = raw[4] - 4 * m * raw[3] + 6 * m * m * raw[2] - 3 * m**4
    block_var = 32 * variance
    block_fourth = 32 * mu4 + 3 * 32 * 31 * variance**2

    def coherence(omega):
        # For 32 independent patches, centering changes only phase.
        char = np.sum(expm(L + 1j * omega * R)) / 2
        return abs(char) ** 64

    return dict(
        mean_time=m,
        speed_limit=1 / m,
        mean_time_se=np.sqrt(variance / 512),
        block_sd=np.sqrt(block_var),
        variance_se=np.sqrt((block_fourth - (157 / 159) * block_var**2) / 160),
        coherence=[coherence(w) for w in [0.5, 1.0, 2.0, 4.0]],
    )


def halftrace(h, delta=0.6):
    a, b = np.sqrt([1 + delta, 1 - delta])
    return np.cos(a * h) * np.cos(b * h) - 0.5 * (a / b + b / a) * np.sin(
        a * h
    ) * np.sin(b * h)


def run():
    c = {}
    out = dict(
        checks=c,
        scope="Independent temporal telegraph patches with unbiased starting sign. Historical seed unknown.",
    )
    rows = []
    for rate, sv, st, sd in [
        (0, 0.9651, 0.8433, 2.2004),
        (0.25, 0.9766, 0.8634, None),
        (2, 0.9839, 0.9120, 1.1908),
        (10, 0.9842, 0.9493, 0.5549),
    ]:
        vector = patch(rate, 0.3)
        tensor = patch(rate, 0.6)
        z = [
            (1 / speed - data["mean_time"]) / data["mean_time_se"]
            for speed, data in [(sv, vector), (st, tensor)]
        ]
        if sd is not None:
            # Report dispersion relative to the standard error of unbiased sample variance.
            z.append((sd**2 - tensor["block_sd"] ** 2) / tensor["variance_se"])
        rows.append(
            dict(
                rate=rate,
                vector=vector,
                tensor=tensor,
                historical=[sv, st, sd],
                standardized_differences=z,
            )
        )
    out["crossings"] = rows
    v = np.sqrt(np.array([0.4, 1.6]))
    c["E071A static harmonic speed"] = (
        abs(rows[0]["tensor"]["speed_limit"] - 1 / np.mean(1 / v)) < 1e-13
    )
    c["E071B static block variance"] = (
        abs(rows[0]["tensor"]["block_sd"] - np.sqrt(32) * np.std(1 / v)) < 1e-12
    )
    c["E071B static coherence"] = (
        abs(rows[0]["tensor"]["coherence"][1] - abs(np.exp(1j / v).mean()) ** 64)
        < 1e-13
    )
    c["E071B narrowing"] = np.all(
        np.diff([row["tensor"]["block_sd"] for row in rows]) < 0
    )
    c["E071A fast switch limit"] = (
        abs(patch(10000, 0.6)["speed_limit"] - v.mean()) < 2e-5
    )
    # First parametric resonance near mean phase pi over one period.
    h = np.pi / v.sum()
    lo = brentq(lambda t: halftrace(t) + 1, 1.0, h)
    hi = brentq(lambda t: halftrace(t) + 1, h, 2.5)
    a, b = [expm(h * np.array([[0, 1], [-s * s, 0]])) for s in v]
    M = b @ a
    eig = np.linalg.eigvals(M)
    out["resonance"] = dict(
        lower=lo,
        upper=hi,
        test_half_period=h,
        multipliers=eig,
        determinant=np.linalg.det(M),
    )
    c["E071C unstable band"] = (
        np.isclose(np.linalg.det(M), 1)
        and abs(halftrace(h) - np.trace(M) / 2) < 1e-13
        and max(abs(eig)) > 1
        and min(abs(eig)) < 1
    )
    c["E071C stable reference points"] = all(
        abs(halftrace(x)) < 1 for x in [0.05, 0.25, 0.5, 1]
    )
    return out
