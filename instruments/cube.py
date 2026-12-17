"""E009–017. Exact sectors of a pi-flux cube. See METHODS.md for conventions."""

from functools import lru_cache
from itertools import combinations, product

import numpy as np
from scipy import sparse as sp
from scipy.linalg import expm, null_space
from scipy.sparse.linalg import expm_multiply

I = np.eye(8)
A = np.zeros((8, 8))
for x, j in product(range(8), range(3)):
    A[x, x ^ (1 << j)] = (-1) ** ((x % (1 << j)).bit_count())
h = A / 16


@lru_cache(None)
def sector(n, m):
    def bits(offset, size):
        return [
            sum(1 << i for i in b)
            for b in combinations(range(offset, offset + 8), size)
        ]

    return {a + b: i for i, (a, b) in enumerate(product(bits(0, n), bits(8, m)))}


@lru_cache(None)
def hamiltonian(n, m, u):
    states = sector(n, m)
    rows, cols, vals = [], [], []
    for x, i in states.items():
        rows.append(i)
        cols.append(i)
        vals.append(u * (x & (x >> 8)).bit_count())
        for j in range(16):
            if not x >> j & 1:
                continue
            for b in range(3):
                k = j ^ (1 << b)
                if x >> k & 1:
                    continue
                mask = abs((1 << k) - (1 << j)) & ~(1 << min(k, j))
                vals.append(h[k % 8, j % 8] * (-1) ** ((x & mask).bit_count()))
                rows.append(states[x ^ (1 << k) ^ (1 << j)])
                cols.append(i)
    return sp.csr_matrix((vals, (rows, cols)), shape=(len(states),) * 2)


def initial():
    # Negative band filled with four up fermions, no down fermions.
    values, V = np.linalg.eigh(h)
    state = np.array(
        [
            np.linalg.det(V[[i for i in range(8) if x >> i & 1], :4])
            for x in sector(4, 0)
        ]
    )
    return state


def transitions(source, spin, create, u):
    target = list(source)
    target[spin] += 1 if create else -1
    basis = sector(*target)
    a, b, sign = [], [], []
    for mask, i in sector(*source).items():
        for site in range(8):
            j = site + 8 * spin
            if bool(mask >> j & 1) == create:
                continue
            a.append(basis[mask ^ (1 << j)] * 8 + site)
            b.append(i)
            sign.append((-1) ** ((mask & ((1 << j) - 1)).bit_count()))
    op = sp.csr_matrix((sign, (a, b)), shape=(8 * len(basis), len(sector(*source))))
    return hamiltonian(*target, u), op


def evolve(H, dt, y):
    return expm_multiply((-1j * dt) * H, y)


class Probe:
    """Columns of Z in addition ⊕ conjugate removal space."""

    def __init__(self, spin, localized=True, u=1.0):
        self.psi = initial()
        src = (4, int(localized))
        if localized:
            self.psi = (
                transitions((4, 0), 1, True, u)[1].dot(self.psi).reshape(-1, 8)[:, 0]
            )
        self.H = hamiltonian(*src, u)
        plus, self.add = transitions(src, spin, True, u)
        if src[spin]:
            minus, self.remove = transitions(src, spin, False, u)
            self.K = sp.block_diag([plus, -minus], format="csr")
        else:
            self.remove = None
            self.K = plus

    @lru_cache(None)
    def state(self, t):
        return evolve(self.H, t, self.psi)

    def columns(self, y):
        added = (self.add @ y).reshape(-1, 8)
        if self.remove is None:
            return added
        return np.vstack([added, (self.remove @ y).reshape(-1, 8).conj()])

    @lru_cache(None)
    def frame(self, t):
        y = self.state(t)
        Z = self.columns(y)
        V = self.columns(-1j * (self.H @ y)) + 1j * (self.K @ Z)
        return Z, V

    def response(self, t, s):
        zt, _ = self.frame(t)
        zs, _ = self.frame(s)
        return zt.conj().T @ evolve(self.K, t - s, zs)

    def defect(self, t):
        return np.linalg.norm(
            self.response(t, 0) - self.response(t, t / 2) @ self.response(t / 2, 0)
        )

    def normal(self, t):
        z, v = self.frame(t)
        return v - z @ (z.conj().T @ v)

    def kernel(self, n):
        # Transport orthogonally to the time-dependent response subspace.
        # RK4 in Schroedinger picture. The endpoints are s=1,t=2.
        def rhs(t, x):
            z, v = self.frame(t)
            return -1j * (self.K @ x) - z @ (v.conj().T @ x)

        r = self.normal(1)
        dt = 1 / n
        for j in range(n):
            t = 1 + j * dt
            a = rhs(t, r)
            b = rhs(t + dt / 2, r + a * dt / 2)
            c = rhs(t + dt / 2, r + b * dt / 2)
            e = rhs(t + dt, r + c * dt)
            r = r + dt / 6 * (a + 2 * b + 2 * c + e)
        return -1j * self.normal(2).conj().T @ r


def stationary(out, checks):
    probe = Probe(1, False)
    z = probe.frame(0)[0]
    H = probe.K.toarray() - np.eye(len(z)) * np.vdot(probe.psi, probe.H @ probe.psi)
    complement = null_space(z.T.conj())
    B = complement.T.conj() @ H @ complement
    W = complement.T.conj() @ H @ z
    M = z.T.conj() @ H @ z
    Y = np.linalg.solve(B, W)
    C0, C1 = W.T.conj() @ Y, Y.T.conj() @ Y
    eig = np.linalg.eigvalsh
    out["ground"] = {
        "B_range": eig(B)[[0, -1]],
        "C0_row": C0[0],
        "Z_spectrum": eig(I + C1),
    }
    checks["E009 kinetic bound"] = (
        eig(C1).min() > 1 / 16 and eig(B).min() > 0 and eig(B).max() < 2
    )
    checks["E010 signed C0"] = (
        np.linalg.norm(C0 - 0.3633623064 * I - 0.0105943755 * A) < 1e-8
    )
    checks["E010 moment inequality"] = (
        eig(C1 - 4 * C0 @ C0).min() > -1e-11 and eig(C0).min() > 1 / 3
    )
    checks["E010 moments"] = (
        np.linalg.norm(M - h - I / 2) + np.linalg.norm(W.T @ W - I / 4) < 1e-11
    )
    w = 1.2 + 0.35j
    full = z.T @ np.linalg.solve(w * np.eye(len(z)) - H, z)
    low = w * I - M - W.T @ np.linalg.solve(w * np.eye(len(B)) - B, W)
    checks["E010 resolvent"] = np.linalg.norm(full @ low - I) < 1e-11
    return -1j * W.T @ expm(-1j * B) @ W


def run():
    c = {}
    out = {"checks": c, "model": "real pi-flux hopping 1/16, U=1, half-filled up band"}
    ground = stationary(out, c)
    P = Probe(0)
    E = P.psi @ (P.H @ P.psi)
    var = np.linalg.norm(P.H @ P.psi - E * P.psi) ** 2
    y = P.state(2)
    p = np.sum(abs(y.reshape(-1, 8)) ** 2, axis=0)
    out["source"] = {"energy": E, "variance": var, "load2": p}
    c["E013 source"] = (
        abs(E + np.sqrt(3) / 4 - 0.5) + abs(var - 67 / 256) < 1e-12
        and abs(p[0] - 0.962764) < 6e-7
    )
    eps = 1e-3
    pe = np.sum(abs(P.state(eps).reshape(-1, 8)) ** 2, axis=0)
    c["E013 neighbors"] = max(abs(pe[[1, 2, 4]] / eps**2 - 1 / 256)) < 1e-8
    c["E014 short time"] = abs((1 - pe @ pe) / eps**2 - 3 / 128) < 1e-7
    c["E014 coincidence"] = (
        np.linalg.norm(P.normal(2).conj().T @ P.normal(2) - np.diag(p - p * p)) < 1e-12
    )
    for spin, name in enumerate(["up", "down"]):
        probe = P if not spin else Probe(1)
        ref = Probe(spin, False)
        free = Probe(spin, u=0.0)
        c[name + " free"] = (
            np.linalg.norm(free.response(2, 1) - expm(-1j * h)) < 1e-12
            and free.defect(2) < 1e-12
        )
        defects = [probe.defect(t) for t in (1, 2, 3)]
        if spin:
            c["E016 timing hypothesis"] = np.allclose(
                defects[:2], [0.172567, 0.640148], atol=1e-6, rtol=0
            )
            blind = max(
                np.linalg.norm((probe.response(t, 0) - ref.response(t, 0))[:, 0])
                for t in (1, 2, 4)
            )
            c["E017 blind launch"] = blind < 1e-11
            out["blind_error"] = blind
        else:
            c["E015 composition"] = np.allclose(
                defects, [0.00060840, 0.00858613, 0.03515976], atol=1e-8, rtol=0
            )
        kernels = [probe.kernel(n) for n in (16, 32, 64)]
        sigma = kernels[-1]
        delta = sigma - spin * ground
        c[name + " refinement"] = np.linalg.norm(kernels[-2] - sigma) < 2e-7
        targets = (
            [-0.006319 - 0.017959j, 0.000428 - 0.000001j, 0.022072, 0.022072],
            [-0.131157 - 0.196103j, 0.002984 - 0.004402j, 0.696318, 0.054968],
        )[spin]
        c["E016 " + name] = np.allclose(
            [sigma[0, 0], sigma[0, 1], np.linalg.norm(sigma), np.linalg.norm(delta)],
            targets,
            atol=4e-6,
            rtol=0,
        )
        row = out[name] = {
            "defects": defects,
            "sigma00_refinement": [x[0, 0] for x in kernels],
            "sigma01": sigma[0, 1],
            "norm": np.linalg.norm(sigma),
            "delta_norm": np.linalg.norm(delta),
            "delta00": delta[0, 0],
            "delta01": delta[0, 1],
        }
        distances = np.array([(x ^ 1).bit_count() for x in range(8)])
        row["columns"] = [
            "intensity",
            "mean Hamming",
            "mean squared Hamming",
            "neighbors",
            "rms Hamming / delay",
        ]
        for tau in (2, 4):
            stats = []
            for test in (ref, probe):
                intensity = abs(test.response(1 + tau, 1)[:, 1]) ** 2
                stats.append(
                    [
                        intensity.sum(),
                        intensity @ distances / intensity.sum(),
                        intensity @ (distances**2) / intensity.sum(),
                        intensity[distances == 1].sum(),
                        np.sqrt(intensity @ (distances**2) / intensity.sum()) / tau,
                    ]
                )
            row["delay_" + str(tau)] = stats
            expected = {
                0: {2: [1, 0.9617], 4: [1, 0.8764]},
                1: {2: [0.3104, 0.3062], 4: [0.2545, 0.1572]},
            }
            c[f"E017 {name} intensity {tau}"] = np.allclose(
                np.array(stats)[:, 0], expected[spin][tau], rtol=0, atol=0.00005
            )
            speeds = {
                0: {2: [0.10741, 0.10349], 4: [0.10490, 0.09524]},
                1: {2: [0.14315, 0.14447], 4: [0.04469, 0.05477]},
            }
            c[f"E017 {name} inferred scale {tau}"] = np.allclose(
                np.array(stats)[:, 4], speeds[spin][tau], rtol=0, atol=5.1e-6
            )
            matched = np.allclose(
                np.array(stats)[:, 3],
                [[0.17607, 0.12088], [0.00813, 0.00736]][spin],
                rtol=0,
                atol=5.1e-6,
            )
            c[f"E017 {name} inferred timing {tau}"] = matched == (tau == 4)
    return out
