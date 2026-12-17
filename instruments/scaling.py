"""DM analytical controls and finite examples. Constants default to model units."""

from math import pi

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import i0e

from .geometry import D, L


def signed(y, velocities):
    """DM03 vacuum expression at (0,y,0) for two point sources at (+/-1,0,0)."""
    g, gt = np.zeros(3), np.zeros(3)
    dt = dtt = 0.0
    for x, v in zip([-1, 1], velocities):
        r = np.array([-x, y, 0.0])
        l = np.linalg.norm(r)
        grad = r / l**3
        h = np.eye(3) / l**3 - 3 * np.outer(r, r) / l**5
        u = np.array([v, 0, 0])
        g += grad
        gt -= h @ u
        dt -= grad @ u
        dtt += u @ h @ u
    # Two equal gradient terms from product differentiation. Delta Phi = 0.
    return g @ g * dtt + 4 * dt * (g @ gt)


def exterior(out, c):
    u, w = np.polynomial.legendre.leggauss(20)
    speed = 600 / 299792.458
    rows = []
    for R in [1, 3, 7]:
        I = quad(lambda r: r**-2, R, np.inf)[0]
        rows.append(
            [
                R,
                I,
                quad(
                    lambda r: speed**2 * (w @ (u * u)) / 2 / r**2,
                    R,
                    np.inf,
                    epsabs=1e-18,
                )[0]
                / I,
            ]
        )
    out["radius_static_ratio"] = rows
    c["E202 angular integral"] = all(abs(p - speed**2 / 3) < 1e-15 for _, _, p in rows)
    # The distance and unit here were selected to illustrate non-identifiability.
    # Common and opposite numerators scale as y²-2 and y²-14.
    y = np.sqrt(5.5)
    unit = 2 * y**2 / (1 + y * y) ** 5.5
    out["signed_example"] = s = [signed(y, v) / unit for v in [(0, 0), (1, 1), (1, -1)]]
    out["signed_another_geometry"] = [signed(1, v) for v in [(0, 0), (1, 1), (1, -1)]]
    c["E203 compatible geometry only"] = (
        np.allclose(s, [0, 14, -34]) and signed(1, [1, 1]) < 0
    )
    r = np.geomspace(2, 1e5, 100)
    g = r**-2
    mu = 1 / r
    excess = speed**2 * g**2
    c["E204 radial requirement"] = np.ptp(g * r / mu) < 1e-12 and np.isclose(
        excess[-1] / excess[-2], (r[-2] / r[-1]) ** 4
    )
    mass = np.array(
        [quad(lambda x: x * x * x**-4, 1, R)[0] for R in (10.0, 100.0, 1000.0, 10000.0)]
    )
    out["shell_masses"] = mass
    c["E205 finite exterior"] = (
        np.allclose(mass, 1 - 10.0 ** -np.arange(1, 5)) and mass[-1] < 1
    )
    rows = []
    for M in [1, 4, 16]:
        f = lambda a: M**2 / (2 * a) + 4 * pi * a**3 / 3
        opt = minimize_scalar(
            f, bounds=(0.01, 8), method="bounded", options={"xatol": 1e-12}
        )
        rows.append([M, opt.x, opt.x / np.sqrt(M)])
    out["domain_scales"] = rows
    c["E208 spherical minimum"] = (
        np.ptp(np.array(rows)[:, 2]) < 1e-7
        and abs(rows[0][1] ** 4 - 1 / (8 * pi)) < 1e-8
    )


def agreement(out, c):
    w = np.linspace(0.5, 1.5, len(D))
    H = D.T @ (w[:, None] * D)
    v = np.sin(np.arange(12))

    def second(b):
        def f(t):
            z = t * D @ v - b
            return w @ z**2 / 2

        return f(1) + f(-1) - 2 * f(0)

    c["E209 offset independence"] = (
        max(abs(second(b) - v @ H @ v) for b in (0, np.cos(w))) < 1e-12
    )

    # Local resolvent of infinite hypercubic auxiliary graph via the heat kernel.
    def kernel(k, d):
        tail = quad(
            lambda s: np.exp(s - k * k * np.exp(s)) * i0e(2 * np.exp(s)) ** d,
            -40,
            10 - 2 * np.log(k),
            epsabs=1e-10,
        )[0]
        return k * k / (1 + tail)

    def exponent(k, d):
        return np.log(kernel(2 * k, d) / kernel(k, d)) / np.log(2)

    out["slopes_1d_2d_3d"] = p = [
        [exponent(k, d) for d in [1, 2, 3]] for k in (1e-2, 1e-4, 1e-7)
    ]
    c["E209 infrared exponents"] = (
        abs(p[-1][0] - 3) < 1e-5
        and 2 < p[-1][1] < p[1][1] < 2.12
        and abs(p[-1][2] - 2) < 1e-6
    )
    delta = 0.07
    z = D @ (12 * v)
    adaptive = delta + (1 - delta) / (1 + z * z) ** 1.5
    h = D.T @ (adaptive[:, None] * D)
    c["E210 bounded curvature"] = (
        min(np.linalg.eigvalsh(h - delta * L)) > -1e-12
        and min(np.linalg.eigvalsh(L - h)) > -1e-12
    )
    q = np.linspace(0, 1, 10001)
    rows = []
    for s in (1.0, 2.0, 2.1, 3.0, 6.0):
        e = s * s * (2 - q * q) / (4 - q * q) + q * q / 2 + q**4
        rows.append([s, q[np.argmin(e)], (e[1] - e[0]) / q[1] ** 2])
    out["capacity_drive_minimum_quadratic"] = rows
    c["E211 loss of stability"] = (
        rows[0][1] == 0
        and rows[-1][1] == 1
        and all(abs(y - (0.5 - s * s / 8)) < 1e-6 for s, _, y in rows)
    )
    n = 48
    a = 4 * np.sin(pi * np.arange(n) / n) ** 2
    spectrum = a[:, None] * (1 + a)
    c["E212 line of zero modes"] = (
        np.sum(spectrum == 0) == n and np.sum(spectrum + 0.01 * a == 0) == 1
    )
    # Frame acceleration cancels in the difference between two gradient fields.
    t = np.linspace(0, 1, 20)
    accel = np.array([0.25, -0.7])
    transformed = np.array([0.1, 0.2]) + accel
    x = -0.5 * t[:, None] ** 2 * transformed
    c["E214 joint shift"] = np.allclose(
        np.diff(x, 2, axis=0) * 19**2, -transformed
    ) and np.allclose(transformed - (np.array([0.3, 0.4]) + accel), [-0.2, -0.2])


def gravity(out, c):
    # Static and fixed-charge Derrick scaling for a Gaussian in three dimensions.
    n = pi**1.5
    grad = 0.75 * n
    potential = n * (0.5 - 0.5 / 2**1.5 + 1 / (6 * 3**1.5))
    s = np.geomspace(0.2, 4, 100)
    static = grad * s + potential * s**3
    charged = static + 1 / (2 * n * s**3)
    c["E218 competing charge"] = (
        min(np.diff(static)) > 0 and 0 < np.argmin(charged) < len(s) - 1
    )
    T = np.diag([3.0, 1.0, 1.0, 1.0])

    def coupling(gamma):
        dg = -2 * np.diag([1.0, gamma, gamma, gamma])
        return -0.5 * np.sum(T * dg)

    c["E222 prescribed stress vertex"] = (
        coupling(0) == 3 and coupling(1) == 6 and coupling(-1) == 0
    )
    x = np.geomspace(0.01, 1e3, 100)
    mu = np.array([0, 0.5, 1, 2])
    exchange = (x[:, None] / (x[:, None] + mu)).sum(axis=1)
    ratio = [quad(lambda u: u * np.exp(-u * t), 0, 1)[0] for t in x]
    c["E223 positive exchange"] = min(np.diff(exchange)) > 0 and max(np.diff(ratio)) < 0
    # Positive auxiliary penalty (u-A^-1 d)^T A (u-A^-1 d).
    k = 2 * pi * np.arange(64) / 64
    k2 = 4 * np.sin(k / 2) ** 2
    A = 1 + 9 * k2
    y = np.fft.ifft(1 / A).real
    out["yukawa_first_sites"] = y[:6]
    c["E225 screened response"] = (
        np.linalg.norm(19 * y - 9 * (np.roll(y, 1) + np.roll(y, -1)) - np.eye(64)[0])
        < 1e-12
        and min(y) > 0
    )
    c["E225 Schur control"] = np.allclose((k2 + 1 / A) - 1 / A, k2)


def run():
    c = {}
    out = {"checks": c, "scope": "restricted equations and new conditional examples"}
    exterior(out, c)
    agreement(out, c)
    gravity(out, c)
    return out
