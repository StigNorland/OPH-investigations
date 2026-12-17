"""Small native carrier controls and conditional geometry. Lengths in model units."""

import itertools as it
from math import log, pi

import numpy as np
from scipy.linalg import expm
from scipy.spatial import ConvexHull

# Standard vertex ordering reproduces the upstream oriented base incidence.
phi = (1 + np.sqrt(5)) / 2
xyz = np.array(
    [
        [-1, phi, 0],
        [1, phi, 0],
        [-1, -phi, 0],
        [1, -phi, 0],
        [0, -1, phi],
        [0, 1, phi],
        [0, -1, -phi],
        [0, 1, -phi],
        [phi, 0, -1],
        [phi, 0, 1],
        [-phi, 0, -1],
        [-phi, 0, 1],
    ]
) / np.sqrt(1 + phi**2)
edges = [(i, j) for i, j in it.combinations(range(12), 2) if xyz[i] @ xyz[j] > 0]
D = np.array([np.eye(12)[j] - np.eye(12)[i] for i, j in edges])
L = D.T @ D
C = []
for f in ConvexHull(xyz).simplices:
    if np.linalg.det(xyz[f]) < 0:
        f = f[::-1]
    row = np.zeros(30)
    for i, j in zip(f, np.roll(f, -1)):
        row[edges.index(tuple(sorted((i, j))))] = np.sign(j - i)
    C.append(row)
C = np.array(C)


def seam(j):
    v = D[edges.index((0, j))]
    return np.outer(v, v)


def shape(theta):
    coords = np.linalg.eigh(L + theta * (seam(1) - seam(5)))[1][:, 1:4]
    poly = ConvexHull(coords / np.linalg.norm(coords, axis=1)[:, None])
    return poly.area, poly.volume


def area(theta):
    surface, volume = shape(theta)
    return surface * (shape(0)[1] / volume) ** (2 / 3)


def metric(density):
    return np.sqrt(-np.linalg.det(density)) * np.linalg.inv(density)


def run():
    c = {}
    out = {"checks": c}
    cuts = [
        sum((a in region) != (b in region) for a, b in edges)
        for region in [(0, 1, 5, 7), (0, 1, 4, 6)]
    ]
    c["E001 seam counts"] = cuts == [10, 18]
    out["cuts"] = cuts
    # Spectral density entropy is supplied separately, not inferred from area.
    z = 0.001
    g = lambda x: np.diag(np.exp([4 * x / 3, -2 * x / 3, -2 * x / 3]))
    area_yz = lambda x: np.sqrt(np.linalg.det(g(x)[1:, 1:]))
    c["E001 volume and area"] = (
        abs(np.linalg.det(g(z)) - 1) < 1e-12
        and abs((area_yz(z) - area_yz(-z)) / (2 * z) + 2 / 3) < 1e-7
    )
    configs = list(it.combinations(range(12), 2))
    swap = np.array(
        [
            configs.index(tuple(sorted({0: 1, 1: 0}.get(i, i) for i in row)))
            for row in configs
        ]
    )
    T = (np.eye(66) + np.eye(66)[swap]) / 2
    movement = 1 - np.trace(T) / 66
    c["E002 uniform resampling"] = (
        np.allclose(T.sum(axis=0), 1) and abs(movement - 5 / 33) < 1e-14
    )
    out["move_probability"] = movement
    p = np.array([2 / 5, 5 / 9, 2 / 45])
    q = p * [1, 2, 1]
    q /= q.sum()
    c["E003 sector shift"] = (
        np.allclose(q, [9 / 35, 5 / 7, 1 / 35])
        and abs(np.diff(-np.log(q / p))[0] + log(2)) < 1e-13
    )
    state = np.sqrt(p)
    H = -np.log(p)
    out["coherence_control"] = {
        "relative_entropy": p @ H,
        "energy_difference": (state**2 - p) @ H,
    }
    c["E003 illustrative coherence"] = p @ H > 0 and abs((state**2 - p) @ H) < 1e-13
    X = np.array([[0, 1], [1, 0]])
    P = (np.eye(2) - X) / 2
    c["E004 clocks"] = all(
        np.linalg.norm(expm(-1j * n * pi * P) - X) < 1e-12 for n in (1, 3)
    )
    c["E005 charges"] = np.array_equal(
        np.diag(P), np.diag(np.eye(2) - P)
    ) and np.allclose(
        [log(t / (1 - t)) for t in [0.25, 0.5, 0.75]], [-log(3), 0, log(3)]
    )
    # Restriction to the two states linked by the up-up z bond. Origin is singly occupied.
    H = np.array([[0, 0.5j], [-0.5j, 0]])
    pair = np.array([[1, 1], [-1j, 1j]]) / np.sqrt(2)
    c["E005 energy gap"] = abs(
        np.ptp(np.diag(pair.conj().T @ H @ pair).real) - 1
    ) < 1e-12 and np.allclose(abs(pair[:, 0]), abs(pair[:, 1]))
    surf, vol = shape(0.0)
    out["area_volume"] = [surf, vol]
    curv = [(area(e) + area(-e) - 2 * surf) / e**2 for e in [0.004, 0.002, 0.001]]
    out["second_derivatives"] = curv
    c["E007 hull"] = np.allclose(
        [surf, vol, curv[-1]], [9.57454138, 2.53615071, 0.12235712], atol=2e-6, rtol=0
    )
    inferred = []
    for x in (0.25, 1 / 3, 0.4):
        theta = 0.12 * (1 - 2 * x)
        S = lambda t: log(2) - t * log(t) - (1 - t) * log(1 - t)
        e = 1e-5
        ds = (S(x + e) - S(x - e)) / (2 * e)
        da = (area(theta - 0.24 * e) - area(theta + 0.24 * e)) / (2 * e)
        inferred.append([x, ds, da, -da / (4 * ds)])
    out["q_entropy_slope_area_slope_G"] = inferred
    c["E006 entropy slopes"] = all(
        abs(ds - log((1 - x) / x)) < 1e-8 for x, ds, _, _ in inferred
    )
    c["E007 variable G"] = np.allclose(
        np.array(inferred)[:, 3],
        [0.00040136, 0.00042385, 0.00043462],
        atol=1e-8,
        rtol=0,
    )
    w = np.sqrt(np.linalg.eigvalsh(L)[1] / np.array([1, 4]))
    c["E008 clock normalization"] = np.allclose(
        w, np.sqrt(5 - np.sqrt(5)) * np.array([1, 0.5])
    )
    for epsilon in (0.2, 0.7):
        C0 = np.diag([-1.0, 1, np.exp(epsilon), np.exp(-epsilon)])
        gm = metric(C0)
        c[f"E009 determinant {epsilon}"] = (
            abs(np.linalg.det(gm[2:, 2:]) - 1) + abs(np.linalg.det(gm[1:, 1:]) - 1)
            < 1e-13
        )
    # Explicit single-site Hubbard spectral mixture, same density matrix both clocks.
    U = 1.0
    r = np.linspace(1 / 8, 7 / 8, 101)
    c["E011 variance on assumed density interval"] = (
        np.min(r * U**2 - (r * U) ** 2) >= 7 / 64
    )
    momentum = np.array([0.2, -0.6, 0.7])
    x, y, z = momentum
    h = np.array([[z, x - 1j * y], [x + 1j * y, -z]])
    omega = 1.3
    c["E011 free cone"] = (
        abs(np.linalg.det(omega * np.eye(2) - h) - (omega**2 - momentum @ momentum))
        < 1e-13
    )
    site = np.diag([0.0, 0.0, 0.0, U])
    N = np.diag([0.0, 1.0, 1.0, 2.0])
    a = np.zeros((4, 4))
    a[0, 1] = a[2, 3] = 1

    def operator(H, t):
        V = expm(-1j * t * H)
        return V.conj().T @ a @ V

    def measure(H):
        energies = np.diag(H)
        occ = np.array([0.0, 0.5, 0.5, 0.0])
        lines = energies[None, :] - energies[:, None]
        weights = abs(a) ** 2 * (occ[None, :] + occ[:, None])
        return [np.sum(weights * lines**n) for n in range(3)]

    out["same_state_moments"] = [measure(H) for H in (site, site - N / 2)]
    c["E012 two-pole moments"] = np.allclose(
        out["same_state_moments"], [[1, 0.5, 0.5], [1, 0, 0.25]]
    )
    c["E012 same-state identity"] = all(
        np.linalg.norm(operator(site - N / 2, t) - np.exp(0.5j * t) * operator(site, t))
        < 1e-13
        for t in (0.4, 2, 4)
    )
    return out
