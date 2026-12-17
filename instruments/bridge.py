"""SSV/OPH time series. Independent implementations in dimensionless model units."""

from math import pi

import numpy as np
from scipy.integrate import quad, simpson, solve_bvp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar

from .geometry import L


def mass(alpha, beta, strain):
    # Local strain about the uniform background. Solve for the decaying part only.
    def ode(x, y):
        u, slope = y
        w = strain + slope
        stiffness = 1 + 2 * alpha * w + 3 * beta * w * w
        drive = np.exp(-0.5 * (x / 0.8) ** 2) / (0.8 * np.sqrt(2 * pi))
        return np.array([slope, (u - drive) / stiffness])

    x = np.linspace(-32, 32, 501)
    sol = solve_bvp(
        ode,
        lambda a, b: [a[0], b[0]],
        x,
        np.zeros((2, len(x))),
        tol=2e-9,
        max_nodes=20000,
    )
    if not sol.success:
        raise ArithmeticError(sol.message)
    x = np.linspace(-32, 32, 4097)
    return simpson(sol.sol(x)[1] ** 2, x=x)


def strain(out, c):
    m = mass(0, 0, 0)
    energy = quad(lambda k: -0.5 * np.exp(-0.64 * k * k) / (1 + k * k) / pi, 0, np.inf)[
        0
    ]
    # The reported .1885 may be rounded. Show the sensitivity to a commensurate wave number.
    k = np.array([0.1885, 6 * pi / 100])
    restore = 0.5 * k**2 * np.exp(-((0.8 * k) ** 2) / 2)
    out["gaussian_mass_energy_restoring"] = [m, energy, restore]
    c["E101 static field"] = abs(m - 0.05311) < 5e-6 and abs(energy + 0.1223) < 5e-5
    c["E101 restoring coefficient at stated k"] = abs(restore[0] - 0.01756) < 5e-6
    c["E101 restoring coefficient within rounding of k"] = (
        min(abs(restore - 0.01756)) < 5e-6
    )
    for a, b, expected, expected_speed in [
        (-0.45, 0.2, 1.358, 0.822),
        (0, 1, 0.517, 1.442),
    ]:
        strains = np.arange(5) / 5
        speeds = np.sqrt(1 + 2 * a * strains + 3 * b * strains**2)
        masses = np.array([mass(a, b, s) for s in strains])
        ratios = masses / masses[0]
        out[f"strain_speed_relative_mass_alpha_{a}"] = np.column_stack(
            [strains, speeds, ratios]
        )
        c[f"E102 strain speed {a}"] = abs(speeds[3] - expected_speed) < 0.00051
        c[f"E102 nonlinear inertia {a}"] = abs(ratios[3] - expected) < 0.00051
    K = 1 - 0.9 * 0.6 + 0.6 * 0.6**2
    periods = 2 * pi / np.sqrt(2 * np.array([1.0, K]))
    out["linear_periods"] = periods
    c["E103 oscillator within 0.01 percent of numerical periods"] = np.allclose(
        periods, [4.44290, 5.40348], atol=0, rtol=0.0001
    )
    B = 0.2 + 1.5 * np.array([0.3, 0.6]) ** 2
    out["clock_B_ratios"] = ratios = np.sqrt((K + B) / 1.2)
    c["E104 nonuniversal"] = np.allclose(
        ratios, [0.918, 1.086], atol=0.00051, rtol=0
    ) and ratios[1] > 1 > np.sqrt(K)
    # Compare static lapse and radial light speed in isotropic radius, c=1.
    u = np.array([1e-4, 0.1, 1.0])
    gr = (1 - u / 2) / (1 + u / 2)
    out["assumed_lapse_light_gr_lapse_light"] = np.column_stack(
        [u, np.exp(-u), np.exp(-2 * u), gr, gr / (1 + u / 2) ** 2]
    )
    c["E105 weak agreement, finite difference"] = (
        abs(np.exp(-u[0]) - gr[0]) < 1e-11 and abs(np.exp(-1) - gr[-1]) > 0.03
    )
    # Identical stiffness, two evolution rules.
    e, V = np.linalg.eigh(L)
    q = V[:, 1]
    c["E106 decay and oscillation"] = (
        np.linalg.norm(expm(-L) @ q) < 0.1
        and np.linalg.norm(
            expm(pi / np.sqrt(e[1]) * np.block([[0 * L, np.eye(12)], [-L, 0 * L]]))[
                :12, :12
            ]
            @ q
            + q
        )
        < 1e-12
    )


def pair(U, K, n=64, t=1 / 16):
    # Hubbard pair in a fixed center-of-mass momentum block. Contact is rank one.
    q = 2 * pi * np.arange(n) / n
    h = np.diag(-2 * t * (np.cos(q) + np.cos(K - q))) + U * np.ones((n, n)) / n
    e, V = np.linalg.eigh(h)
    return e[-1], V[:, -1].sum() ** 2 / n


def bands(out, c):
    # Reproduce the stated E107 arithmetic and separately evaluate E010's signed hopping.
    from .cube import A as signed

    ev = np.linalg.eigvalsh(signed)
    out["signed_bounds"] = 1 + 4 * (0.3633623064 + 0.0105943755 * ev) ** 2
    c["E107 signed cube has two eigenvalues"] = np.allclose(ev**2, 3)
    A = np.zeros((8, 8))
    for i in range(8):
        A[i, [i ^ j for j in (1, 2, 4)]] = 1
    z = 1 + 4 * (0.3633623064 + 0.0105943755 * np.linalg.eigvalsh(A)) ** 2
    out["lower_bounds"] = z
    c["E107 bound arithmetic"] = np.allclose(
        z[[0, 1, 4, 7]], [1.4398, 1.4978, 1.5594, 1.6246], rtol=0, atol=0.000051
    )
    v = []
    for b in (-1, 0, 1):

        def spectrum(k):
            s = np.sin(k)
            return np.linalg.eigh([[0.25 + s, 0.5], [0.5, 1 + b * s]])

        e, Q = spectrum(0)
        v.append(
            [1 / Q[0, 0] ** 2, (spectrum(1e-5)[0][0] - spectrum(-1e-5)[0][0]) / 2e-5]
        )
    out["temporal_and_speed"] = v
    c["E108 pole"] = np.allclose(
        v, [[1.25, 0.6], [1.25, 0.8], [1.25, 1]], atol=1e-9, rtol=0
    )
    t = 1 / 16

    def energy(U, k, f=1):
        return np.sqrt(U * U + 16 * (t * f * np.cos(k / 2)) ** 2)

    rows = [pair(1, pi / 2, n) for n in (8, 16, 32, 64)]
    out["finite_energy_residue"] = rows
    c["E109 finite lengths"] = np.allclose(
        np.array(rows)[:, 0], [1.015504807] + [1.015504801] * 3, rtol=0, atol=6e-10
    )
    grid = np.arange(5) * pi / 4
    out["pair_energy_residue"] = grid_rows = [pair(1, k) for k in grid]
    c["E109 dispersion and residue"] = np.allclose(
        grid_rows,
        np.column_stack([energy(1, grid), 1 / energy(1, grid)]),
        atol=2e-14,
        rtol=0,
    )
    rows = []
    for U in (0.8, 1.0, 1.2):
        opt = minimize_scalar(
            lambda k: -4 * t * t * np.sin(k) / energy(U, k),
            bounds=(0, pi),
            method="bounded",
        )
        rows.append([U, -opt.fun, U / (4 * t * t)])
    out["coupling_top_speed_mass"] = rows
    c["E110 maximum pair speed"] = np.allclose(
        np.array(rows)[:, 1], [0.01908, 0.01539, 0.01288], rtol=0, atol=0.0000051
    )
    c["E110 mass"] = np.allclose(np.array(rows)[:, 2], [51.2, 64, 76.8])
    # Fixed particle number. Add a common potential, then vary hopping.
    e = np.array(grid_rows)[:, 0]
    accel = [-2 * t, -2 / rows[1][2]]
    out["acceleration_per_gradient"] = accel
    out["clock_scale_single_pair"] = clocks = [
        [f, (energy(1, 0, f) - 1) / (energy(1, 0) - 1)] for f in (0.8, 1, 1.2)
    ]
    c["E111 scalar shift and differential acceleration"] = np.allclose(
        np.diff(e + 2 * 0.4), np.diff(e)
    ) and np.allclose(accel, [-1 / 8, -1 / 32])
    c["E111 hopping affects clocks differently"] = (
        clocks[0][1] < clocks[0][0] and clocks[2][1] > clocks[2][0]
    )


def run():
    c = {}
    out = {"checks": c}
    strain(out, c)
    bands(out, c)
    return out
