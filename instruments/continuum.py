"""Threshold integrals and continuum diagnostics, E023–033. No interval claims."""

from itertools import product
from math import pi

import numpy as np
from scipy.integrate import quad
from scipy.linalg import solve
from scipy.special import eval_legendre, i0e, roots_legendre


def grid(endpoints, n):
    x, w = roots_legendre(n)
    ends = np.unique(endpoints)
    left = ends[:-1, None]
    scale = np.diff(ends)[:, None] / 2
    return (left + scale * (1 + x)).ravel(), (scale * w).ravel()


def project(p, weight, lam, ell):
    """Symmetric radial Nystrom matrix with azimuth integrated."""
    A = lam + p[:, None] ** 2 + p**2
    P = p[:, None] * p
    if ell == 0:
        T = np.arctanh(P / A) / (2 * pi * pi * P)
    else:
        x, w = roots_legendre(48)
        T = sum(
            -2 * z * z * P * b / (A * A - (P * z) ** 2) for z, b in zip(x[24:], w[24:])
        ) / (4 * pi * pi)
    s = lam - 1 + 0.75 * p * p
    d = s / (pi * (np.sqrt(1 + s) + 1))
    scale = np.sqrt(weight * p * p / d)
    return np.eye(len(p)) + scale[:, None] * T * scale, scale


def ratios(cut, n):
    p, w = grid([x for x in (0, 1, 4, 16, 64, 256) if x < cut] + [cut], n)
    result = []
    for ell in (0, 1):
        K, a = project(p, w, 1.5, ell)
        u = a * p**ell * np.exp(-p * p / 2)
        result.append(u @ solve(K, u, assume_a="pos") / (u @ u))
    return result


def response(cut, n, gap=None):
    ends = [0, 1, 4, 16, 64, 256, cut]
    if gap is None:
        gap = 0.5
    else:
        k = np.sqrt(gap / 0.75)
        ends.extend([0.001, 0.01, 0.1, k, 4 * k])
    p, w = grid([x for x in ends if x <= cut], n)
    lam = 1 + gap
    K, a = project(p, w, lam, 0)
    f = np.exp(-p * p / 2)
    Lr = 1.5 + 0.75 * p * p
    m = 1 / (8 * pi * np.sqrt(Lr))
    norm = (p * p * w) @ (m * f * f)
    src = a * f / (4 * pi * (np.sqrt(lam + 0.75 * p * p) + np.sqrt(Lr)))
    y = solve(K, src, assume_a="pos")
    b = 1 / (4 * pi * (np.sqrt(lam) + np.sqrt(1.5))) - (a * y) @ (
        1 / (2 * pi * pi * (lam + p * p))
    )
    coeff = b * b * pi * pi / (0.75**1.5 * norm)
    free = (w * p * p) @ (m * f * f / (4 * Lr)) / norm
    return [src @ y / norm, free, b, coeff]


def run():
    c = {}
    result = {"checks": c}
    # E024: at K=pi*m the sine vector is reflected in |m| axes.
    # Permutation symmetry replaces the normalized dot by 1-2|m|/3.
    # Same-helicity pair averages give W0/2, opposite pair gives 1/6.
    W0 = quad(lambda t: i0e(t / 2) ** 3, 0, np.inf, epsabs=1e-11, epsrel=1e-11)[0]
    valley = np.array(
        [sum(m) / 3 * (W0 / 2 - 1 / 6) for m in product(range(2), repeat=3)]
    )
    result["threshold_detuning"] = valley
    result["W0"] = W0
    c["E023 threshold table"] = np.allclose(
        np.unique(valley),
        [0, 0.112931784350, 0.225863568700, 0.338795353051],
        atol=1e-11,
        rtol=0,
    )
    # E027 Pauli exclusion removes the pair containing the spectator.
    # Sum singlet probabilities over distinct unordered partners.
    a = 1 / 16384
    spectator = 1
    weights = []
    for i in range(8):
        j = 7 ^ spectator ^ i
        if i < j and spectator not in (i, j):
            dot = 1 - 2 * (i ^ j).bit_count() / 3
            weights.append((1 - dot) / 2)
    result["m1_contact_weight"] = sum(weights) / 4**3
    result["finite_box_upper"] = a * a * (W0 / 2 - a / pi) - sum(weights) / (64 * 1.5)
    c["E027 witness normalization"] = (
        abs(result["m1_contact_weight"] - 1 / 32) < 1e-14
        and result["finite_box_upper"] < 0
    )
    coupling = 1 / (np.sqrt(3) * (W0 / 2 - a / pi))
    result["coupling"] = coupling
    c["E028 W0 and critical contact"] = W0 > 5 / 6 and abs(coupling - 1.14226676) < 5e-9
    # Threshold gap from detuning tends to infinity in fixed physical units.
    sizes = np.array([1 / 64, 1 / 256, 1 / 1024, a])
    gaps = valley[:, None] / sizes
    c["E024 seven detuned channels"] = np.count_nonzero(
        gaps[:, 0]
    ) == 7 and np.allclose(gaps[:, -1], 256 * gaps[:, 0])
    diag = valley[1] / sizes - 1 / pi
    result["detuned_inverse"] = 1 / diag
    c["E026 diagonal scaling only"] = (
        np.all(np.diff(1 / diag) < 0)
        and abs(1 / (diag[-1] * a) - 1 / valley[1]) < 0.002
    )
    # Finite boxes whose discrete grid contains every valley. A single zero
    # kinetic-energy mode gives a lower bound at positive regulator eta.
    box = np.array([8, 16, 32, 64])
    result["E027 pole term at eta=1e-6"] = 8 / (box**3 * 1e-6)
    c["E027 fixed box obstruction control"] = 8 / (box[-1] ** 3 * 1e-6) > W0
    mult = [
        quad(
            lambda t: (
                -eval_legendre(l, t)
                * np.arccos(t / 2)
                / (pi * np.sqrt(3 * (4 - t * t)))
            ),
            -1,
            1,
        )[0]
        for l in range(6)
    ]
    result["log_radial_multipliers"] = mult
    c["E029 angular integral"] = (
        abs(mult[0] + pi / (6 * np.sqrt(3))) < 1e-13
        and abs(max(mult) - (2 / (pi * np.sqrt(3)) - 1 / 3)) < 1e-13
    )
    r = [ratios(*args) for args in [(32, 37), (128, 31), (128, 45), (512, 39)]]
    result["contact_ratios"] = r
    c["E031 four radial pairs"] = np.allclose(
        r,
        [
            [0.887214015, 1.016331594],
            [0.887227607, 1.016331609],
            [0.887227607, 1.016331609],
            [0.887228106, 1.016331609],
        ],
        rtol=0,
        atol=1e-9,
    )
    c["E025 Gaussian ratios at cutoff 128"] = np.allclose(
        r[2], [0.887228, 1.016332], atol=5e-7, rtol=0
    )
    configs = {tuple(sorted((i, j, 7 ^ i ^ j))) for i, j in product(range(8), repeat=2)}
    result["interacting_rows"] = sorted(t for t in configs if 0 in t)
    c["E032 counts"] = len(configs) == 15 and len(result["interacting_rows"]) == 4
    diag = [response(*args)[:2] for args in [(32, 36), (128, 36), (128, 52), (512, 44)]]
    result["cross_and_free"] = diag
    c["E032 packet table"] = np.allclose(
        diag,
        np.column_stack(
            ([0.162978790, 0.162980741, 0.162980741, 0.162980812], [0.109203044] * 4)
        ),
        atol=1e-9,
        rtol=0,
    )
    gaps = [0.5, 0.1, 0.01, 0.001, 0.0001, 1e-6, 1e-8, 0]
    vals = [response(2048, 44, x)[0] for x in gaps]
    result["fixed_packet"] = dict(zip(map(str, gaps), vals))
    c["E033 edge table"] = np.allclose(
        vals,
        [
            0.162980815,
            0.306500897,
            0.449399165,
            0.509208427,
            0.529874930,
            0.538738307,
            0.539633224,
            0.539732756,
        ],
        rtol=0,
        atol=1e-9,
    )
    result["limit_M_b_C"] = edges = [
        np.array(response(k, n, 0))[[0, 2, 3]]
        for k, n in [(128, 24), (512, 32), (2048, 44)]
    ]
    c["E033 endpoint refinements"] = np.allclose(
        edges,
        [
            [0.539732463, 0.027201572, 0.995416002],
            [0.539732746, 0.027201580, 0.995416568],
            [0.539732756, 0.027201580, 0.995416590],
        ],
        atol=1e-9,
        rtol=0,
    )
    return result
