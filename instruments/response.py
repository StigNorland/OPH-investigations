"""Electromagnetic branch and protected source, recovered Nov 11–14 records."""

from math import pi

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm

from .geometry import L, xyz


def em(out, c):
    def entropy(p):
        return -p * np.log2(p) - (1 - p) * np.log2(1 - p)

    out["information_bits"] = bits = entropy(1 / 240) - entropy(1 / 120) / 2
    c["E033b link readout arithmetic"] = abs(bits - 0.004179) < 0.00000051
    x = np.array([[0.0, 1], [1.0, 0]])
    qubit = np.array([1, np.exp(0.7j)]) / np.sqrt(2)
    start = np.kron([1, 0], qubit)
    rows = []
    for gamma in [-1, 0, 1]:
        speed = np.exp(-0.1 * (1 + gamma))
        h = np.kron(speed * x, np.eye(2))
        end = (expm(-0.5j * pi * h) @ start)[2:]
        prob = np.linalg.norm(end) ** 2
        rows.append(
            [speed, prob, abs(qubit.conj() @ end) ** 2 / prob, pi / (2 * speed)]
        )
    out["speed_probability_fidelity_adjusted_time"] = rows
    c["E034 transfer"] = np.allclose(
        np.array(rows)[:, 1], [1, 0.977821, 0.921092], rtol=0, atol=5.1e-7
    ) and np.allclose(np.array(rows)[:, 2], 1)
    s = 0.1
    out["arrival_difference"] = dp = 0.25 - 0.25 / (1 + s) ** 4
    c["E035 choice of coupling"] = abs(dp - 4641 / 58564) < 1e-15
    rows = []
    for p in [1, 2]:
        # One curl eigenmode, normalized frequency 1 in an undeformed background.
        def ode(t, y):
            u, v, a, b = y
            k = (1 + u) ** (-2 * p)
            return [v, 0.1 - u + p * k * a * a / (1 + u), b, -k * a]

        sol = solve_ivp(
            ode, (0, 1), [0.1, 0, 1.1**p, 0], rtol=2e-12, atol=2e-14, method="DOP853"
        )
        u, v, a, b = sol.y
        light = (b * b + a * a * (1 + u) ** (-2 * p)) / 2
        energy = light + ((u - 0.1) ** 2 + v * v) / 2
        rows.append([u[-1], light[-1], max(abs(energy - 0.5))])
    out["screen_light_energy_error"] = rows
    c["E036 reciprocal coupling"] = (
        np.allclose(
            np.array(rows)[:, :2],
            [[0.419153, 0.351015], [0.624889, 0.160451]],
            rtol=0,
            atol=5.1e-7,
        )
        and max(np.array(rows)[:, 2]) < 1e-10
    )
    g = np.arange(-1, 2)
    N, S = np.exp(-0.1), np.exp(0.1 * g)
    eps, beta = 1.7 * S / N, 1.7 * N / S
    c["E037 assumed metric"] = np.allclose(
        np.sqrt(beta / eps),
        np.array(out["speed_probability_fidelity_adjusted_time"])[:, 0],
    )
    # Free radiation stress tensor for two transverse fields.
    E, B = np.array([2.0, 0, 0]), np.array([0, 1.0, 0])
    rho = (E @ E + B @ B) / 2
    T = rho * np.eye(3) - np.outer(E, E) - np.outer(B, B)
    c["E038 radiation trace and flux"] = (
        np.trace(T) == rho and np.linalg.norm(np.cross(E, B)) <= rho
    )
    T = np.eye(12) - L / 60
    x, y, _ = xyz.T
    q = np.column_stack((x * x - y * y, 2 * x * y))
    c["E039 quadrupoles"] = (
        np.linalg.norm(np.linalg.matrix_power(T, 20) @ q - 0.9**20 * q) < 1e-13
    )
    K = 2 * np.eye(3) - np.eye(3, k=1) - np.eye(3, k=-1)
    rows = []
    for gamma in (-1, 0, 1):
        # Positive relative penalty, pinned endpoints.
        H = np.kron([[1 + gamma**2, -gamma], [-gamma, 1]], K)
        for j in [0.1, 0.12]:
            u, v = np.linalg.solve(H, [0, j, 0, 0, 0, 0]).reshape(2, 3)
            rows.append([*u, *v])
    out["five_site_interior_uv"] = rows
    c["E040 coupled equilibria"] = all(
        np.allclose(r[:3], np.array([0.5, 1, 0.5]) * j)
        and np.allclose(r[3:], gamma * np.array(r[:3]))
        for r, (gamma, j) in zip(
            rows, [(g, j) for g in [-1, 0, 1] for j in [0.1, 0.12]]
        )
    )
    Lplus = np.linalg.pinv(L)
    j = np.array([1] + [1 / 11] * 11) - 1 / 6
    phi = Lplus @ j
    out["anchored_phi"] = phi
    c["E041 anchored port"] = (
        abs(phi[0] - 35 / 198) < 1e-13 and np.linalg.norm(L @ phi - j) < 1e-13
    )
    c["E041 mobile decay"] = (
        np.linalg.norm(np.linalg.matrix_power(T, 500) @ phi) < 1e-10
    )


def spin(out, c):
    # Cube vertices in binary order. Spin interactions exchange antiparallel bits.
    n = np.arange(256)
    H = np.zeros((256, 256))
    for i in range(8):
        H[n ^ 2**i, n] -= (-1) ** i.bit_count() / 8
        for j in (i ^ 1, i ^ 2, i ^ 4):
            if j > i:
                q = n[((n >> i) ^ (n >> j)) & 1 == 1]
                H[q, q] -= 0.5
                H[q ^ (2**i) ^ (2**j), q] += 0.5
    E, V = np.linalg.eigh(H)
    g = V[:, 0]
    e = (-1) ** (n % 2) * g
    delta = e @ H @ e - E[0]
    contrast = (g @ g[n ^ 1] - e @ e[n ^ 1]) / 2
    out["ground_delta_local"] = [E[0], delta, contrast]
    c["E042 protected source"] = (
        abs(E[0] + 8.239912399882) < 1e-12
        and abs(delta - 1.825861195061) < 1e-12
        and abs(contrast - 0.67095014) < 5.1e-9
    )

    # Exact trace distance for one spin in the two pure states.
    def local(psi, i):
        a = n[(n >> i) & 1 == 0]
        w = np.array([psi[a], psi[a ^ 2**i]])
        return w @ w.conj().T

    g_t, e_t = (V @ (np.exp(-1j * E / 64) * (V.T @ psi)) for psi in (g, e))
    out["one_spin_distances"] = dist = [
        np.linalg.norm(local(e_t, i) - local(g_t, i), ord=2) for i in range(8)
    ]
    c["E042 actual contrast vs bounds"] = dist[0] > 0.5653 and dist[7] < 0.0685
    # Project into equal-energy blocks. Dropping within-block coherence changes the answer.
    a = V.T @ e
    gap = E[:, None] - E
    r = np.outer(a, a)
    dephased = r * (abs(gap) < 1e-10)
    ground = np.zeros_like(r)
    ground[0, 0] = 1

    def X(i):
        return V.T @ V[n ^ 2**i]

    def chi(rho, x, y, t):
        xt = x * np.exp(1j * t * gap)
        return 2 * np.sum(xt * (y @ rho).T).imag

    x, y = X(1), X(0)
    out["drive_1_read_0"] = d = [
        chi(r - ground, y, x, t) for t in (0.05, 0.2, 0.5, 1.0)
    ]
    out["drive_0_read_1"] = [chi(r - ground, x, y, t) for t in (0.05, 0.2, 0.5, 1.0)]
    out["stationary_profile"] = p = [np.sum(dephased * X(i)) for i in (0, 1, 3, 7)]
    out["stationary_11"] = s = [
        chi(o, x, x, 0.5) for o in (ground, dephased, dephased - ground)
    ]
    c["E043 transient table with reversed indices"] = np.allclose(
        d, [-0.041726, -0.165050, -0.388302, -0.621905], atol=5.1e-7, rtol=0
    )
    c["E043 stationary"] = np.linalg.norm(dephased * gap) < 1e-12 and np.allclose(
        p, [-0.124622, -0.596993, 0.370534, -0.537902], atol=5.1e-7, rtol=0
    )
    c["E043 exterior"] = np.allclose(
        s, [-0.942920, -0.757947, 0.184973], atol=5.1e-7, rtol=0
    )


def run():
    c = {}
    out = {"checks": c}
    em(out, c)
    spin(out, c)
    return out
