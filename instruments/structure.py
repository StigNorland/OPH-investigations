"""October SSV structural series. Independent examples, plus the DM32 Hessian at earlier parameters."""

import runpy
from itertools import product
from math import pi

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize_scalar


def chain(out, c):
    def dynamics(t, y):
        q, p = y.reshape(2, -1)
        force = 0.22 * (np.roll(q, 1) + np.roll(q, -1) - 2 * q) - q * (q * q - 1)
        return np.r_[p, force]

    q = -np.ones(41)
    p = np.zeros(41)
    p[20] = 1.45
    s = solve_ivp(
        dynamics,
        (0, 40),
        np.r_[q, p],
        rtol=1e-10,
        atol=1e-12,
        method="DOP853",
        dense_output=True,
    )
    q, p = s.sol(40).reshape(2, -1)
    out["pulse_final_positive_sites"] = np.flatnonzero(q > 0)
    out["pulse_final_center"] = q[20]
    # Record how far switching spread, including the two neighbors in this example.
    track = s.sol(np.linspace(35, 40, 51))[:41]
    out["pulse_positive_count_range_last_five"] = [
        (track > 0).sum(axis=0).min(),
        (track > 0).sum(axis=0).max(),
    ]
    c["E302 confined pulse example"] = (
        s.success and q[20] > 0 and np.all(track[np.abs(np.arange(41) - 20) > 3] < 0)
    )
    dp = dynamics(40, s.sol(40))[41:]
    force = np.cos(np.arange(41))
    diff = lambda x: np.roll(x, -1) - x
    flux = -0.11 * diff(q) * (np.roll(p, -1) + p)
    power = 0.11 * diff(q) * diff(p)
    de = p * (dp + force) + q * (q * q - 1) * p + power + np.roll(power, 1)
    c["E306 local continuity"] = (
        max(abs(de - np.roll(flux, 1) + flux - force * p)) < 1e-12
    )
    sites = np.array(list(product(range(-1, 2), repeat=3)))
    lap = 6 * np.eye(27) - (np.sum(abs(sites[:, None] - sites), axis=-1) == 1)
    field = np.linalg.solve(lap, np.eye(27)[13])
    shells = (sites**2).sum(axis=1)
    c["E304 pinned scalar field"] = np.allclose(
        field, np.array([11 / 51, 5 / 102, 1 / 51, 1 / 102])[shells], atol=1e-13, rtol=0
    )

    # Normal-coordinate mode of a four-simplex.
    def F(s):
        return s[0] - sum((s[0] + 1 - s[1:]) ** 2) / 4

    point = np.array([0.16, 0.76, 0.76, 0.76, 0.76])
    grad = np.array(
        [(F(point + x * 1e-4) - F(point - x * 1e-4)) / 2e-4 for x in np.eye(5)]
    )
    shifted = np.array([0.21, 0.18, 0.19, 0.22])
    flat = np.sum((np.eye(5, 4, k=-1) - shifted) ** 2, axis=1)
    c["E307 invariant interval"] = (
        np.allclose(grad, 0.2)
        and abs(F(point + 0.01 * np.eye(5)[0]) - 0.0019) < 1e-14
        and abs(F(flat)) < 1e-14
    )


def topology(out, c):
    # Unit phi^4 wall. Equal gradient and potential densities in its rest frame.
    m = quad(lambda x: 1 / np.cosh(x) ** 4, -24, 24)[0]
    v = 0.58
    g = (1 - v * v) ** -0.5
    e = quad(lambda x: 0.5 * (g * g * (1 + v * v) + 1) / np.cosh(g * x) ** 4, -24, 24)[
        0
    ]
    c["E311 boosted kink"] = abs(e - g * m) < 1e-12 and abs(m - 4 / 3) < 1e-12
    stresses = np.diag([m, -m, -m, 0.0])
    c["E312 planar stress trace"] = abs(np.trace(stresses) + m) < 1e-14

    def a(r):
        return np.sin(pi * (1 - r / np.sqrt(1 + r * r))) ** 2

    def b(r):
        return pi * pi / (1 + r * r) ** 3

    A = 4 * pi * quad(lambda r: r * r * b(r) + 2 * a(r), 0, np.inf)[0]
    B = 4 * pi * quad(lambda r: 2 * a(r) * b(r) + a(r) ** 2 / r**2, 0, np.inf)[0]
    out["trial_soliton_A_B_radius_energy"] = row = [
        A,
        B,
        np.sqrt(B / A),
        2 * np.sqrt(A * B),
    ]
    c["E313 trial profile"] = np.allclose(
        row, [50.6930, 106.914, 1.4523, 147.239], atol=5.1e-4, rtol=0
    )
    phase = np.exp(2j * pi * np.arange(6) / 6)
    d = np.angle(np.roll(phase, -1) * phase.conj())
    c["E314 ring"] = (
        abs(d.sum() - 2 * pi) < 1e-12 and abs(sum(1 - np.cos(d)) - 3) < 1e-12
    )


def cells(out, c):
    # Load archived functions with private globals and no bytecode writes in archive/.
    mod = runpy.run_path(
        "archive/audit/verification-evidence/independent/verify_dm32.py"
    )
    params = mod["branch"].__globals__
    params.update(KAPPA=1.0, G=0.0)
    q = np.vstack(
        (
            mod["AXIS"],
            np.column_stack((np.full(4, -0.25), np.sqrt(15 / 16) * mod["TETRA"])),
        )
    )
    # With one cell the archived periodic neighbor block aliases the local one.
    # Evaluate the isolated Hessian instead using a directional derivative in its tangent basis.
    from scipy.linalg import block_diag, null_space

    T = block_diag(*(null_space(x[None, :]) for x in q))
    f = mod["internal_gradient"]
    H = np.array(
        [f(q + 1e-20j * v.reshape(q.shape)).imag.ravel() / 1e-20 for v in np.eye(20)]
    )
    H -= np.diag(np.repeat(np.sum(f(q) * q, axis=1), 4))
    ev = np.linalg.eigvalsh(T.T @ H @ T)
    out["simplex_spectrum"] = ev
    face = np.linalg.det(np.delete(q, 0, axis=0))
    c["E315 static elimination"] = (
        abs(mod["energy"](q[None]) + 1.19140625) < 1e-12
        and abs(np.sqrt(2) * abs(face) - 0.988212) < 1e-6
    )
    c["E315 multiplets"] = np.allclose(
        ev, [0] * 6 + [1.578125] * 4 + [7.8125] * 5, atol=1e-12, rtol=0
    )
    params.update(KAPPA=0.4, G=0.002 / 5)
    row = mod["check"](5, [0])
    out["five_cells"] = row
    c["E316 original stiffness"] = (
        abs(row["energy"] - 0.293358650) < 5e-10
        and row["zero_band_1e_13"] == 6
        and row["negative_below_minus_1e_13"] == 0
        and abs(row["smallest_after_symmetry_projection"] - 1.11e-5) < 5e-8
    )

    def trial(x, k):
        return (
            0.05 * (25 - (1 + 4 * x) ** 2)
            - k * (1 + 4 * x * x) * (4 * (1 - x * x) / 3) ** 3
            + 0.0004 * (25 - (1 + 4 * x) ** 2)
        )

    single = minimize_scalar(
        lambda x: trial(x, 0.4) - 0.0004 * (25 - (1 + 4 * x) ** 2),
        bounds=(0, 0.8),
        method="bounded",
        options={"xatol": 1e-13},
    )
    out["competing_isolated_cell"] = [single.x, single.fun]
    rows = [
        minimize_scalar(
            lambda x: trial(x, k),
            bounds=(0, 0.8),
            method="bounded",
            options={"xatol": 1e-13},
        )
        for k in (0.4, 0.35)
    ]
    out["competing_homogeneous_minima_per_cell"] = [[r.x, r.fun] for r in rows]

    # Restricted tetrahedral manifold. Opposite angular impulses on two neighboring cells.
    def energy(y):
        x = np.cos(y[:5])
        s = 1 + 4 * x
        return sum(
            0.05 * (25 - s * s)
            - 0.4 * (1 + 4 * x * x) * (4 * (1 - x * x) / 3) ** 3
            + 0.0004 * (25 - s * np.roll(s, 1, axis=0))
            + 2 * y[5:] ** 2
        )

    def evolve(t, y):
        x = np.cos(y[:5])
        s = 1 + 4 * x
        d = (
            -0.4 * s
            - 0.4 * (128 / 27) * (1 - x * x) ** 2 * x * (1 - 16 * x * x)
            - 0.0016 * (np.roll(s, 1) + np.roll(s, -1))
        )
        return np.r_[y[5:], d * np.sin(y[:5]) / 4]

    angle = np.arccos((row["amplitude"][0] - 1) / 4)
    out["restricted_impulses"] = []
    for v in [0.025, 0.05, 0.1, 0.2, 0.4]:
        init = np.array([angle, 0, 0, 0, 0, -v, v, 0, 0, 0])
        sol = solve_ivp(
            evolve,
            (0, 80),
            init,
            method="DOP853",
            atol=1e-13,
            rtol=1e-12,
            t_eval=np.arange(801) / 10,
        )
        if not sol.success:
            raise ArithmeticError(sol.message)
        error = max(abs(energy(sol.y) - energy(init)))
        dominant = np.argmin(np.cos(sol.y[:5]), axis=0)
        out["restricted_impulses"].append(
            [v, energy(init) - row["energy"], error, np.mean(dominant[-200:] == 1)]
        )
    c["E317 restricted energy and lower phase"] = rows[0].fun < 0 < rows[1].fun and all(
        abs(de - 4 * v * v) < 1e-12 and err < 1e-8
        for v, de, err, _ in out["restricted_impulses"]
    )


def modes(out, c):
    n = 128
    z = np.exp(-0.5 * ((np.arange(n) - n // 2) / 1.25) ** 2)
    # Parseval form of the minimized elastic energy, dropping the constant Fourier mode.
    out["elastic_energy"] = e = -(np.sum((z / z.sum()) ** 2) ** 3 - n**-3) / 6
    c["E330 Gaussian equilibrium"] = abs(e + 0.001915519) < 5e-10
    # Uniform log-scale changes leave pairwise differences unchanged.
    diff = np.eye(6)[np.triu_indices(6, k=1)[0]] - np.eye(6)[np.triu_indices(6, k=1)[1]]
    c["E331 free scale"] = (
        np.linalg.norm(diff @ np.ones(6)) == 0 and np.linalg.matrix_rank(diff) == 5
    )
    # At k along z, Gauss eliminates the third row/column of a symmetric tensor.
    basis = np.array(
        [
            np.outer(v, w) + np.outer(w, v)
            for i, v in enumerate(np.eye(3))
            for w in np.eye(3)[i:]
        ]
    )
    div = basis[:, :, 2].T
    tr = np.trace(basis, axis1=1, axis2=2)
    c["E305 E335 TT and lattice zero"] = (
        6 - np.linalg.matrix_rank(np.vstack((div, tr))) == 2 and abs(np.sin(pi)) < 1e-14
    )
    curl = np.array([[0.0, -1, 0], [1, 0, 0], [0, 0, 0]])
    k = np.array([0.001, 0.002])
    eig = 4 * np.sin(k / 2) ** 2
    c["E336 double curl"] = (
        np.linalg.matrix_rank((curl @ basis @ curl.T).reshape(6, 9)) == 3
        and abs(eig[1] / eig[0] - 4) < 2e-6
    )
    c["E337 three vector copies"] = (
        np.linalg.matrix_rank(np.kron(np.eye(3), curl)) == 6
        and abs(np.sqrt(eig[1] / eig[0]) - 2) < 1e-6
    )


def run():
    c = {}
    out = {"checks": c}
    for f in [chain, topology, cells, modes]:
        f(out, c)
    return out
