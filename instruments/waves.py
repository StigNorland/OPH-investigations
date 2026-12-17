"""Separate finite witnesses for the conditional claims in E044–071.
They are not an implementation of Interval Echo or a derivation of GR.
"""

from math import pi

import numpy as np
from scipy.linalg import expm, null_space

from .geometry import C, D, L, xyz


def gauge(out, c):
    # Maxwell-like cell evolution on oriented edges and faces.
    M = np.block([[np.zeros((30, 30)), C.T], [-C, np.zeros((20, 20))]])
    init = M[:, 32] / np.linalg.norm(M[:, 32])
    Y = np.array([expm(t * M) @ init for t in (0.25, 0.5, 1, 3)])
    eig = np.linalg.eigvalsh(C @ C.T)[1:]
    out["nonzero_face_modes"] = eig
    c["E044 conservative waves"] = (
        max(abs(np.linalg.norm(Y, axis=1) - 1)) < 1e-12
        and np.linalg.norm(Y[0] - Y[-1]) > 0.1
    )
    c["E047 one-form constraints"] = (
        np.linalg.norm(C @ D) == 0
        and np.linalg.matrix_rank(D) == 11
        and len(eig) == 19
        and np.linalg.norm(Y[:, :30] @ D) < 1e-12
    )
    # A separate integer example, not claimed to be the archived gauge vector.
    xi = np.arange(12)
    out["pure_gauge_norm_squared"] = np.linalg.norm(D @ xi) ** 2
    c["E047 rechart"] = np.linalg.norm(C @ (D @ xi)) == 0
    J = np.eye(4)
    J[2, 1] = -0.5
    mink = np.diag([-1.0, 1, 1, 1])
    g = J.T @ mink @ J
    # One compatible pair, start x=1. Use the exact finite coordinate map.
    delta = np.array([0.05, 0.2, -0.01, 0])
    transformed = delta.copy()
    transformed[2] += 0.25 * ((1 + delta[1]) ** 2 - 1)
    recovered = transformed.copy()
    recovered[2] -= 0.25 * ((1 + transformed[1]) ** 2 - 1)
    out["intervals"] = [v @ mink @ v for v in (delta, recovered, transformed)]
    c["E048 chart"] = (
        np.allclose(out["intervals"], [0.0376, 0.0376, 0.0475])
        and g[1, 1] == 1.25
        and g[1, 2] == -0.5
    )
    # Spatial symmetric tensors at wavevector along z. Constraints on h and its time derivative.
    basis = np.array(
        [
            np.outer(a, b) + np.outer(b, a)
            for i, a in enumerate(np.eye(3))
            for b in np.eye(3)[i:]
        ]
    )
    div = basis[:, :, 2].T
    tr = np.trace(basis, axis1=1, axis2=2)
    curvature = tr - basis[:, 2, 2]
    tt = null_space(np.vstack([div, tr]))
    c["E057 transverse scalar"] = null_space(div).shape[1] == 3 and tt.shape[1] == 2
    c["E058 conditional vacuum"] = (
        np.linalg.matrix_rank(np.vstack([div, curvature])) == 4
    )
    H = tt @ np.array([1.0, 2.0])
    P = tt @ np.array([0.1, -0.2])
    states = [np.cos(t) * H + np.sin(t) * P for t in (0.1, 1, 2, 4)]
    c["E045 TT evolution"] = all(
        np.linalg.norm(div @ x) + abs(tr @ x) < 1e-12 for x in states
    )
    # Symmetric two-derivative operator built from five covariant terms.
    # Test gauge inputs and divergence for a spanning family of symmetric tensors.
    rows = []
    for k in (np.array([1.0, 2, 3, 4]), np.array([2.0, -1, 0, 1])):
        q = mink @ k

        def terms(h):
            v = h @ q
            t = np.trace(mink @ h)
            return np.array(
                [
                    (q @ k) * h,
                    np.outer(k, v) + np.outer(v, k),
                    np.outer(k, k) * t,
                    mink * (q @ v),
                    mink * (q @ k) * t,
                ]
            )

        for v in np.eye(4):
            rows.extend(terms(np.outer(k, v) + np.outer(v, k)).reshape(5, -1).T)
            for w in np.eye(4):
                rows.extend((terms(np.outer(v, w) + np.outer(w, v)) @ q).T)
    mat = np.array(rows)
    c["E046 E060 restricted Einstein combination"] = (
        np.linalg.matrix_rank(mat) == 4 and np.linalg.norm(mat @ [1, -1, 1, 1, -1]) == 0
    )
    out["gauge_divergence_singular_values"] = np.linalg.svd(mat, compute_uv=False)


def elasticity(out, c):
    # Same frequency at zero strain, independent slopes. Compare two momentum directions.
    p = np.eye(3)[:2]
    de = lambda v, e: np.linalg.norm(v * np.array([np.exp(-e), 1.0, 1.0]))
    slopes = [(de(v, 1e-5) - de(v, -1e-5)) / 2e-5 for v in p]
    c["E053 equal energy distinct stress"] = np.allclose(slopes, [-1, 0])
    c["E054 deformation response"] = de(p[0], 0) == de(p[1], 0) and de(p[0], 0.1) != de(
        p[1], 0.1
    )
    t = np.array([0.25, 0.5, 1.0, 4.0])
    roots = np.array([np.roots([1.0, 1 / x, 4 * np.sin(pi / 6) ** 2]) for x in t])
    out["relaxation_roots"] = roots
    c["E055 damping regimes"] = np.allclose(
        abs(roots[:, 0].imag), [0, 0, np.sqrt(0.75), np.sqrt(63) / 8], atol=1e-7
    )
    # Fixed cycle misfit cannot be represented by a gradient.
    n = 32
    d = np.roll(np.eye(n), 1, axis=1) - np.eye(n)
    target = np.ones(n)
    residual = target - d @ np.linalg.lstsq(d, target, rcond=None)[0]
    c["E055 twist"] = abs(residual @ residual / n - 1) < 1e-12
    # Conservative bending chain with second-difference potential.
    k = np.array([0.01, 0.005, 0.0025])
    omega = 4 * np.sin(k / 2) ** 2
    c["E056 quadratic branch"] = abs(omega[0] / omega[1] - 4) < 1e-4
    # First-order constraints and delayed feedback s + exp(-s*tau) = 0.
    from scipy.special import lambertw

    generator = -1j * np.array([[0, 2], [0.5, 0]])
    c["E059 constraint waves"] = np.allclose(
        np.sort(np.linalg.eigvals(generator).imag), [-1, 1]
    )
    out["delayed_growth"] = [(lambertw(-t) / t).real for t in (1.0, 2.0)]
    c["E059 delayed instability"] = (
        out["delayed_growth"][0] < 0 < out["delayed_growth"][1]
    )

    # Periodic scalar field with local quartic energy, centered lattice momentum.
    def dp(n):
        x = np.arange(n) * 2 * pi / n
        f = np.sin(x) + 0.4 * np.cos(3 * x + 0.1)
        return (f**3) @ (np.roll(f, -1) - np.roll(f, 1)) / 2

    out["momentum_drift"] = drift = [dp(n) for n in (16, 32, 64)]
    c["E061 spatial discretization"] = (
        abs(drift[0]) > 1e-5 and abs(drift[2]) < abs(drift[0]) / 12
    )
    g = 0.25
    M = lambda q: np.diag([q * q, 0.25 * q * q]) + g * np.array([[1, -1], [-1, 1]])
    ev = np.linalg.eigvalsh(M(0.001))
    c["E062 locking"] = abs(ev[0] / 1e-6 - 0.625) < 1e-6 and ev[1] > 2 * g
    # Pure gradient mixing preserves independent shifts.
    speeds = np.sqrt(np.linalg.eigvalsh([[1, 0.1], [0.1, 0.25]]))
    c["E063 unequal speeds"] = speeds[0] < 0.5 and speeds[1] > 1
    # Local, second-order reversible time step. Symmetric and antisymmetric branches.
    om = lambda q: np.arccos(1 - 0.1 * np.linalg.eigvalsh(M(2 * np.sin(q / 2))))
    c["E064 local massive mode"] = om(0)[0] == 0 and om(0)[1] > 0.1 and om(0.1)[0] > 0
    v = np.array([0.6, 0, 0])
    e = 1e-5
    momentum = lambda x: x / np.sqrt(1 - x @ x)
    jac = np.array(
        [(momentum(v + e * r) - momentum(v - e * r)) / (2 * e) for r in np.eye(3)]
    )
    c["E065 inertia"] = np.allclose(
        jac, np.diag([1.25**3, 1.25, 1.25]), atol=1e-8, rtol=0
    )


def angular(out, c):
    def features(n):
        x, y, z = n.T
        return np.array(
            [
                x * x - y * y,
                2 * x * y,
                2 * x * z,
                2 * y * z,
                (3 * z * z - 1) / np.sqrt(3),
            ]
        ).T

    def speeds(n, w):
        F = features(n)
        return np.linalg.eigvalsh(
            np.linalg.solve(
                F.T @ (w[:, None] * F), F.T @ ((w * n[:, 2] ** 2)[:, None] * F)
            )
        )

    discrete = speeds(xyz, np.ones(12) / 12)
    out["single_cell"] = discrete
    c["E066 scalar vector tensor"] = (
        np.linalg.matrix_rank(np.column_stack([np.ones(12), xyz, features(xyz)])) == 9
        and np.ptp(discrete) > 0.1
    )
    z, b = np.polynomial.legendre.leggauss(7)
    angle = np.arange(28) * 2 * pi / 28
    z = np.repeat(z, 28)
    a = np.tile(angle, 7)
    w = np.repeat(b, 28) / 56
    sphere = np.column_stack(
        [np.sqrt(1 - z * z) * np.cos(a), np.sqrt(1 - z * z) * np.sin(a), z]
    )
    out["averaged"] = s = speeds(sphere, w)
    c["E067 angular moments"] = (
        np.allclose(s, [1 / 7, 1 / 7, 3 / 7, 3 / 7, 11 / 21], atol=1e-13, rtol=0)
        and abs(w @ z**2 - 1 / 3) < 1e-12
        and abs(3 * w @ (sphere[:, 0] * z) ** 2 - 1 / 5) < 1e-12
    )
    axes = xyz[[i for i, v in enumerate(xyz) if v[np.flatnonzero(v)[0]] > 0]]
    gram = np.array([np.outer(x, x).ravel() for x in axes])
    c["E069 six independent dyadics"] = np.linalg.matrix_rank(gram) == 6
    # Different access on opposite ports sums to the identity on every axis.
    rng = np.random.default_rng(68)
    v = rng.normal(size=(6, 3))
    v /= np.linalg.norm(v, axis=1)[:, None]
    plus = np.einsum("ni,nj->nij", v, v)
    minus = np.eye(3) - plus
    c["E068 balanced access"] = np.allclose(
        gram.T @ (plus + minus).reshape(6, 9),
        2 * np.outer(np.eye(3).ravel(), np.eye(3).ravel()),
    )
    # One uniformly chosen seam swap versus continuous-time Laplacian relaxation.
    values = np.arange(12.0) ** 2
    mean = np.mean([values - d * (d @ values) for d in D], axis=0)
    c["E070 swap ensemble"] = (
        np.allclose(mean, values - L @ values / 30)
        and np.ptp(expm(-15 * L) @ values) < 1e-11
    )


def fluctuations(out, c):
    # Independent temporal telegraph process per unit cell. Rate is flips/unit time.
    rng = np.random.default_rng(71)
    rows = []
    for rate in (0, 0.25, 2, 10, np.inf):
        signs = rng.choice([-1, 1], size=(160, 32))
        speeds = np.sqrt(1 + np.array([0.0, 0.3, 0.6])[:, None, None] * signs)
        if np.isinf(rate):
            time = 1 / (
                (
                    np.sqrt(1 + np.array([0, 0.3, 0.6]))
                    + np.sqrt(1 - np.array([0, 0.3, 0.6]))
                )
                / 2
            )
            time = np.broadcast_to(time[:, None, None], speeds.shape)
        elif rate:
            # Common switches for the three channels. Stop separately at unit distance.
            left = np.ones_like(speeds)
            time = np.zeros_like(speeds)
            while left.max() > 0:
                duration = rng.exponential(1 / rate, size=signs.shape)
                dt = np.minimum(duration, left / speeds)
                time += dt
                left = np.maximum(0, left - dt * speeds - 1e-15)
                signs *= -1
                speeds = np.sqrt(1 + np.array([0.0, 0.3, 0.6])[:, None, None] * signs)
        else:
            time = 1 / speeds
        blocks = time[2].sum(axis=1)
        rows.append(
            [
                str(rate),
                *list(1 / time.reshape(3, -1)[:, :512].mean(axis=1)),
                blocks.std(),
                abs(np.exp(1j * blocks).mean()) ** 2,
            ]
        )
    out["telegraph_rate_s_v_t_sd_coherence"] = rows
    c["E071A speed limits"] = abs(rows[-1][3] - 0.9487) < 0.00005 and all(
        abs(r[1] - 1) < 1e-12 for r in rows
    )
    c["E071B narrowing in alternative realization"] = (
        rows[0][4] > rows[2][4] > rows[3][4]
    )

    def coeff(delta, h):
        trans = lambda s: expm(h * np.array([[0, 1], [-1 - delta * s, 0]]))
        return np.arccos(np.trace(trans(1) @ trans(-1)) / 2) / (2 * h)

    out["floquet"] = floquet = [
        [coeff(d, h) for d in (0.3, 0.6)] for h in (1, 0.5, 0.25, 0.05)
    ]
    c["E071C exact monodromy"] = np.allclose(
        floquet,
        [
            [1.006288, 1.025364],
            [1.001041, 1.004161],
            [1.000240, 1.000961],
            [1.000009, 1.000038],
        ],
        rtol=0,
        atol=5.2e-7,
    )


def tensor(out, c):
    # Orthonormal basis for a symmetric traceless tensor at each vertex.
    from itertools import combinations

    from .geometry import edges

    basis = [np.diag([1.0, -1, 0]), np.diag([1.0, 1, -2])]
    basis += [np.outer(x, y) + np.outer(y, x) for x, y in combinations(np.eye(3), 2)]
    basis = np.array([v / np.linalg.norm(v) for v in basis])
    div = np.zeros((12, 3, 12, 5))
    for i, j in edges:
        for a, b in ((i, j), (j, i)):
            d = xyz[b] - xyz[a]
            block = (basis @ (d / np.linalg.norm(d))).T
            div[a, :, b] += block
            div[a, :, a] -= block
    div = div.reshape(36, 60)
    M = np.kron(L, np.eye(5))
    allowed = null_space(div)
    P = allowed @ allowed.T
    modes = {}
    for e in [0, 5 - np.sqrt(5), 6, 5 + np.sqrt(5)]:
        span = null_space(np.vstack([div, M - e * np.eye(60)]))
        modes[str(e)] = span.shape[1]
    leakage = np.linalg.norm(div @ M @ allowed, 2)
    projected = np.linalg.norm(div @ P @ M @ P, 2)
    out["tensor"] = dict(
        kernel=allowed.shape[1],
        invariant_modes=modes,
        leakage=leakage,
        projected_leakage=projected,
    )
    c["E045 native divergence"] = allowed.shape[1] == 24 and list(modes.values()) == [
        5,
        0,
        7,
        0,
    ]
    c["E045 generic failure and projected control"] = (
        leakage > 0.1 and projected < 1e-12
    )


def run():
    c = {}
    out = {"checks": c, "scope": "conditional examples and recovered numerical targets"}
    for test in (gauge, tensor, elasticity, angular, fluctuations):
        test(out, c)
    return out
