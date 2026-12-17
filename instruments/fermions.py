"""E018–022. One-body defect and untruncated three-particle torus."""

from itertools import combinations, product

import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import expm_multiply

pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def lattice(r, periodic):
    coords = list(product(range(-r, r + 1), repeat=3))
    index = {x: i for i, x in enumerate(coords)}
    h = np.zeros((2 * len(coords),) * 2, complex)
    for x, i in index.items():
        a = slice(2 * i, 2 * i + 2)
        if not periodic and any(x):
            n = np.array([(-1) ** k * k for k in x]) / np.linalg.norm(x)
            h[a, a] = 64 * np.einsum("k,kij->ij", n, pauli)
        for j in range(3):
            z = list(x)
            z[j] += 1
            if periodic and z[j] > r:
                z[j] = -r
            if tuple(z) in index:
                k = index[tuple(z)]
                b = slice(2 * k, 2 * k + 2)
                h[a, b] = 0.5j * pauli[j]
                h[b, a] = h[a, b].conj().T
    return h, index


def radial(r):
    h, sites = lattice(r, False)
    origin = sites[(0, 0, 0)]

    def solve(a):
        e, V = np.linalg.eigh(a)
        ix = np.argsort(abs(e))[:3]
        psi = lambda t: V @ (np.exp(-1j * t * e) * V[2 * origin].conj())
        outside = np.delete(psi(2), [2 * origin, 2 * origin + 1])
        return e[ix], V[:, ix[:2]], np.linalg.norm(outside) ** 2, psi(4)

    e, W, escaped, v = solve(h)
    weight = (abs(W.reshape(-1, 2, 2)) ** 2).sum(axis=(1, 2)) / 2
    shift = weight / (2 * 65536)
    d, _, _, w = solve(h + np.diag(np.repeat(shift, 2)))
    return [weight[origin], abs(e[2]), *d[:2], escaped, np.angle(np.vdot(v, w))]


def sector(h):
    basis = list(combinations(range(54), 3))
    ix = {t: i for i, t in enumerate(basis)}
    contact = np.array([int(len({j // 2 for j in t}) == 2) for t in basis])
    hops = [list(zip(np.flatnonzero(col).tolist(), col[col != 0])) for col in h.T]
    data = []
    rows = []
    cols = []
    for i, t in enumerate(basis):
        for k, j in enumerate(t):
            for dest, v in hops[j]:
                if dest in t:
                    continue
                moved = t[:k] + (dest,) + t[k + 1 :]
                other = tuple(sorted(moved))
                data.append(v * (-1) ** (other.index(dest) - k))
                rows.append(ix[other])
                cols.append(i)
    H = sp.csr_matrix((data, (rows, cols)), shape=(len(ix),) * 2)
    return ix, contact, H


def polynomial(H, d, a, b):
    # Propagate coefficients of (2H+2uD)^m in Z[i] using separate int64 buffers.
    # At m<=6 every coefficient is bounded by (18+2)^6.
    R = (2 * H.real).astype(np.int64)
    J = (2 * H.imag).astype(np.int64)
    X = np.zeros((len(d), 7), np.int64)
    X[a, 0] = 1
    Y = np.zeros_like(X)
    values = []
    for _ in range(6):
        x, y = R @ X - J @ Y, J @ X + R @ Y
        x[:, 1:] += 2 * d[:, None] * X[:, :-1]
        y[:, 1:] += 2 * d[:, None] * Y[:, :-1]
        X, Y = x, y
        values.append([X[b, 1:], Y[b, 1:]])
    return np.array(values)


def momentum_zero(ix, sites):
    # Three occupied modes, translation signs from sorting the translated wedge.
    maps = [
        [
            2 * sites[tuple((np.array(x) + t + 1) % 3 - 1)] + s
            for x in sites
            for s in (0, 1)
        ]
        for t in sites
    ]
    seen = set()
    rows = []
    cols = []
    data = []
    for state, i in ix.items():
        if i in seen:
            continue
        orbit = {}
        for move in maps:
            t = [move[j] for j in state]
            dest = ix[tuple(sorted(t))]
            orbit[dest] = orbit.get(dest, 0) + (-1) ** sum(
                a > b for a, b in combinations(t, 2)
            )
        seen.update(orbit)
        n = np.linalg.norm(list(orbit.values()))
        if n:
            col = cols[-1] + 1 if cols else 0
            for j, v in orbit.items():
                rows.append(j)
                cols.append(col)
                data.append(v / n)
    return sp.csc_matrix((data, (rows, cols)))


def run():
    c = {}
    out = {
        "checks": c,
        "radial_columns": [
            "origin",
            "gap",
            "shift1",
            "shift2",
            "escaped_T2",
            "phase_T4",
        ],
    }
    vals = np.array([radial(r) for r in (1, 2, 3)])
    out["radial"] = vals.real
    c["E018 radial"] = np.allclose(
        vals[:, 0], [0.999633833771, 0.999633856116, 0.999633856114], rtol=0, atol=1e-11
    )
    c["E018 shifts"] = (
        np.max(
            abs(
                vals[:, 2:4]
                - np.array([7.62380848e-6, 7.62380881e-6, 7.62380881e-6])[:, None]
            )
        )
        < 1e-12
    )
    c["E018 escape"] = np.allclose(
        vals[:, 4], [0.00101644, 0.00101853, 0.00101853], atol=6e-9, rtol=0
    )
    h, sites = lattice(1, True)
    ix, d, H = sector(h)

    def state(x, y):
        j = 2 * sites[x]
        return ix[tuple(sorted([j, j + 1, 2 * sites[y]]))]

    o = (0, 0, 0)
    near, far = (1, 1, 0), (1, 1, 1)
    pairs = [(state(o, y), state((1, 0, 0), y)) for y in (near, far)]
    diff = polynomial(H, d, *pairs[0]) - polynomial(H, d, *pairs[1])
    wanted = np.zeros_like(diff)
    wanted[5, 0, 1] = 16
    c["E019 exact sixth moment"] = np.array_equal(diff, wanted)
    out["sixth_u_squared_coefficient"] = diff[5, 0, 1] / 64
    u = 1.14226676
    J = H + sp.diags(u * d)
    prob = []
    for op in (H, J, -H, -H + sp.diags(u * d)):
        psi = np.zeros((len(ix), 2), complex)
        for j, (a, b) in enumerate(pairs):
            psi[a, j] = 1
        for t in (1, 2):
            psi = expm_multiply(1j * op, psi)
            prob.append([abs(psi[b, j]) ** 2 for j, (_, b) in enumerate(pairs)])
    out["positive_hop"] = prob[:4]
    out["negative_hop"] = prob[4:]
    c["E019 torus"] = np.allclose(
        prob[4:],
        [
            [0.00184374, 0.00195030],
            [0.00014781, 0.00007138],
            [0.00176489, 0.00182188],
            [0.00175268, 0.00192111],
        ],
        atol=6e-9,
        rtol=0,
    )
    c["E019 hopping sensitivity"] = (
        np.allclose(
            np.array(prob[:4])[:, 0], np.array(prob[4:])[:, 0], atol=1e-12, rtol=0
        )
        and abs(prob[3][1] - prob[7][1]) > 1e-5
    )
    Q = momentum_zero(ix, sites)
    K = -(Q.T @ H @ Q).toarray()
    D = (Q.T @ sp.diags(d.astype(float)) @ Q).toarray()
    ids = np.flatnonzero(np.diag(D) > 0.5)
    c["E021 contact sector"] = (
        len(ix) == 24804
        and d.sum() == 1404
        and len(ids) == 52
        and np.linalg.norm(D @ D - D) < 1e-12
    )
    # Off-real spectral point to avoid eigenvalues. Compare direct and reduced solves.
    A = K - (0.5 + 0.6j) * np.eye(len(K))
    b = np.random.default_rng(21).normal(size=len(K))
    R = np.linalg.solve(A, np.column_stack((b, np.eye(len(K))[:, ids])))
    v, U = R[:, 0], R[:, 1:]
    reduced = v + U @ np.linalg.solve(np.eye(52) / u - U[ids], v[ids])
    exact = np.linalg.solve(A - u * D, b)
    err = np.linalg.norm(exact - reduced) / np.linalg.norm(exact)
    out["relative_contact_error"] = err
    c["E021 reduced inverse"] = (
        err < 1e-12 and sp.linalg.norm(H @ Q + Q @ sp.csr_matrix(K)) < 1e-10
    )
    z = (0, 0, 1)
    c["E021 exchange"] = abs(H[state(o, z), state(z, o)]) == 0.5
    a = 1 / 16384
    out["reference_error_bound"] = a * a * (0.25 + 1 / 3) + 22 / 7 * a * 141
    c["E021 reference"] = abs(out["reference_error_bound"] - 0.027047296) < 1e-9
    # Relative spectator position excludes coincidence with the pair.
    F = np.exp(
        2j * np.pi * np.array(list(sites)) @ np.array(list(sites)).T / 3
    ) / np.sqrt(27)
    T = sp.block_diag([np.delete(F, sites[o], axis=0)] * 2).toarray()
    c["E022 Gram"] = (
        np.linalg.norm(T.conj().T @ T - np.kron(np.eye(2), np.eye(27) - 1 / 27)) < 1e-12
    )
    lower = (np.sqrt(1.5) - 1) / np.pi - 1 / (1.5 * (2 * np.pi) ** 3) - 24 * a
    out["conditional_lower"] = lower
    c["E022 conditional cutoff"] = lower > 0.06738604
    return out
