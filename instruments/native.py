"""Historical icosahedral transport, contact and Interval Echo. Local sectors only."""

from itertools import combinations, product

import numpy as np
from scipy.linalg import block_diag, expm
from scipy.sparse.csgraph import shortest_path

from .fermions import pauli
from .geometry import D, L, edges, xyz


def transport(out, c):
    eye = np.eye(12)
    T = eye - L / 60
    dist = shortest_path((L < 0).astype(float))
    ticks = np.zeros_like(L)
    arrivals = np.zeros_like(L)
    for receiver in range(12):
        row = D[:, receiver] != 0
        B = (5 * eye - D[row].T @ D[row] / 2) / 30
        remote = T - B
        K = B @ np.linalg.inv(eye - remote)
        use = np.arange(12) != receiver
        ticks[receiver, use] = np.linalg.solve((eye - K.T)[use][:, use], np.ones(11))
        arrivals[receiver] = K[receiver]
    chord = np.linalg.norm(xyz[:, None] - xyz, axis=-1)
    out["first_arrival"] = []
    for s, (t, p) in enumerate([(22, 19 / 222), (28, 1 / 74), (30, 1 / 222)], 1):
        use = dist == s
        c[f"E049 all pairs shell {s}"] = (
            max(abs(ticks[use] - t)) < 1e-10 and max(abs(arrivals[use] - p)) < 1e-12
        )
        out["first_arrival"].append(
            [
                s,
                ticks[use].mean(),
                arrivals[use].mean(),
                np.mean(chord[use] / ticks[use]),
            ]
        )
    P = eye - np.ones((12, 12)) / 12
    ranks = [np.linalg.matrix_rank(-P @ a @ P / 2) for a in (chord**2, ticks)]
    c["E049 ranks"] = ranks == [3, 11]
    # Isometry V|x> = sum_y sqrt(T_yx) |x,y>; swap the two registers.
    V = np.zeros((144, 12))
    for i in range(12):
        V[12 * i : 12 * i + 12, i] = np.sqrt(T[:, i])
    Q = np.eye(144).reshape(12, 12, 144).transpose(1, 0, 2).reshape(144, 144)
    walk = Q @ (2 * V @ V.T - np.eye(144))
    f = xyz[:, 0] ** 2 - 1 / 3
    f /= np.linalg.norm(f)
    z = V @ f
    series = []
    for n in range(41):
        series.append([f @ np.linalg.matrix_power(T, n) @ f, f @ V.T @ z])
        z = walk @ z
    out["quadrupole"] = series[::5]
    c["E050 decay vs coherent walk"] = (
        np.max(
            abs(
                np.array(series)
                - np.array([[0.9**n, np.cos(n * np.arccos(0.9))] for n in range(41)])
            )
        )
        < 1e-12
    )


def contact(out, c):
    X = pauli[0]
    I = np.eye(2)
    P = np.diag([1.0, 0.0])
    K = -(np.kron(X, I) + np.kron(I, X)) / 2
    for g, targets, loss in [
        (32, [0.000550, 0.015151, 0.018190, 0.120949, 0.455027], 99.9952),
        (33, [0.000559, 0.014140, 0.043219, 0.210553, 0.032188], 99.9965),
    ]:
        values = []
        for t in (0.1, 0.5, 1, 2, 4):
            U = expm(-1j * t * (K - g * np.kron(P, P)))

            def channel(x, source=P):
                return (
                    (U @ np.kron(x, source) @ U.conj().T)
                    .reshape(2, 2, 2, 2)
                    .trace(axis1=1, axis2=3)
                )

            M = np.array(
                [[np.trace(b @ channel(a)).real / 2 for a in pauli] for b in pauli]
            )
            # E051 reconstructed X-eigenstate vs E052 contact eigenstate.
            shift = lambda src: (
                np.linalg.norm(channel(I / 2, src) - I / 2, ord="nuc") / 2
            )
            values.append(
                [
                    t,
                    shift((I + X) / 2),
                    100 * (1 - abs(np.linalg.det(M))),
                    shift(P),
                    shift((I - X) / 2),
                ]
            )
        out[f"contact_{g}"] = values
        c[f"E051 trace g={g}"] = np.allclose(
            np.array(values)[:, 1], targets, atol=5.1e-7, rtol=0
        )
        c[f"E052 volume g={g}"] = abs(values[-1][2] - loss) < 0.000051
        unitary = I
        for step in range(256):
            # Piecewise midpoint approximation to the freely precessing source.
            mean = np.cos((step + 0.5) / 128) ** 2
            unitary = expm(-1j * (-X / 2 - g * mean * P) / 64) @ unitary
        c[f"E054 fixed potential control {g}"] = (
            np.linalg.norm(unitary @ unitary.conj().T - I) < 1e-12
            and values[-1][1] > 0.01
        )


def echo(out, c):
    # Integer sqrt(2) W. Distinguish a coherent write from free evolution.
    loads = list(product(range(3), repeat=2))
    labels = list(product(range(2), range(-2, 3)))
    B = np.zeros((90, 9), int)
    for j, (a, b) in enumerate(loads):
        lo = (a + b) // 2
        p = (a + b) % 2
        for coin in (0, 1):
            y = (lo + p * coin, lo + p * (1 - coin))
            B[9 * labels.index((coin, a - b)) + loads.index(y), j] = 1
    R = np.eye(10, dtype=int)[[labels.index((k, -d)) for k, d in labels]]
    swap = np.eye(9, dtype=int)[[loads.index((b, a)) for a, b in loads]]
    G2 = np.kron(
        np.eye(10, dtype=int) - R + 16 * np.diag([d * d for k, d in labels]),
        np.eye(9, dtype=int),
    )
    blank2 = (
        np.eye(9, dtype=int) - swap + 16 * np.diag([(a - b) ** 2 for a, b in loads])
    )
    c["E072 exact intertwiner"] = np.array_equal(
        B.T @ B, 2 * np.eye(9)
    ) and np.array_equal(G2 @ B, B @ blank2)
    W = B / np.sqrt(2)
    U = np.block([[np.zeros((9, 9)), W.T], [W, np.eye(90) - W @ W.T]])
    H = U @ block_diag(np.zeros((9, 9)), G2 / 2) @ U.T
    c["E072 echo"] = (
        np.linalg.norm(U @ U - np.eye(99)) < 1e-12
        and np.linalg.norm(H[:, :9] - np.eye(99, 9) @ blank2 / 2) < 1e-12
    )
    # 8h in integer arithmetic. The two blocks do not mix by intertwining.
    F = 2 * np.eye(90, dtype=int) - B @ B.T
    h8 = block_diag(4 * blank2, F @ G2 @ F)
    c["E072 scaled generator"] = np.max(abs(h8 - 8 * H)) < 1e-11
    memory = np.repeat([-1] + [abs(d) for _, d in labels], 9)
    for name, func in [
        ("load", lambda a, b: a + b),
        ("squares", lambda a, b: a * a + b * b),
        ("doubles", lambda a, b: int(a == 2) + int(b == 2)),
        ("class", None),
    ]:
        diag = memory if func is None else np.tile([func(*x) for x in loads], 11)
        c["E074 conserved " + name] = not np.any(h8 * (diag[:, None] - diag))
    c["E074 strict repair"] = all(
        (a * a + b * b - 2 == 2) for a, b in loads if abs(a - b) == 2
    )
    c["E074 adjacency contrast"] = all(
        (
            8 * np.linalg.norm(D @ (np.eye(12)[i] + np.eye(12)[j])) ** 2
            - (64 if (i, j) in edges else 80)
        )
        ** 2
        < 1e-20
        for i, j in combinations(range(12), 2)
    )
    # Memory modes antisymmetric in coin, orthogonal to all reachable write columns.
    # Eigenvalues 32 and 33 in |d|=2, respectively even/odd under d -> -d.
    mem = np.array(
        [
            [0.0]
            + [
                (-1) ** k * (1 if d > 0 else parity) / 2 if abs(d) == 2 else 0.0
                for k, d in labels
            ]
            for parity in (1, -1)
        ]
    ).T
    V = np.kron(mem, np.eye(9))
    c["E073 clock decoupling"] = (
        np.linalg.norm(H @ V - V * np.repeat([32, 33], 9)) < 1e-12
    )
    pairH = np.diag([64, 65, 65, 66])
    U2 = expm(-2j * pairH)
    obs = U2.conj().T @ np.kron(np.eye(2), pauli[0]) @ U2
    kick = np.kron(pauli[1], np.eye(2))
    c["E073a memory-only commutator"] = np.linalg.norm(obs @ kick - kick @ obs) < 1e-12

    # Enumerate all 125 perfect matchings rather than guessing which two were used.
    def partitions(remaining):
        if not remaining:
            yield []
            return
        i = min(remaining)
        for j in sorted(remaining - {i}):
            if (i, j) in edges:
                for tail in partitions(remaining - {i, j}):
                    yield [(i, j)] + tail

    ms = list(partitions(set(range(12))))
    probs = []
    errors = []
    for matching in ms:
        active = D[[e not in matching for e in edges]]
        # Internal edges only. Number term is uniform on the one-load subspace.
        K = active.T @ active / 2 + 32 * np.eye(12)
        probs.append(abs(expm(-2j * K)[:, 0]) ** 2)
        for background in (0, 160):
            h = (
                np.kron(K, np.eye(2))
                + np.kron(np.eye(12), np.diag([32, 33]))
                + background * np.eye(24)
            )
            E, V = np.linalg.eigh(h)
            y = (V @ (np.exp(-2j * E) * (V[0] + V[1]) / np.sqrt(2))).reshape(12, 2)
            errors.append(abs(np.vdot(y[:, 0], y[:, 1]) * 2 - np.exp(-2j)))
    p = np.array(probs)
    tv = np.sum(abs(p[:, None] - p), axis=2) / 2
    ix, jx = np.unravel_index(np.argmin(abs(tv - 0.4739)), tv.shape)
    out["example_only"] = [ms[ix], ms[jx]]
    out["matching_scan"] = {
        "unordered_pairs_rounding_to_47.39_percent": int(
            np.sum(np.triu(abs(tv - 0.4739) < 0.00005, 1))
        ),
        "count": len(ms),
        "max_tv": tv.max(),
        "nearest_to_reported": tv.flat[np.argmin(abs(tv - 0.4739))],
        "max_complex_clock_error": max(errors),
    }
    c["E073b alternative matching scan"] = (
        len(ms) == 125 and tv.max() > 0.1 and max(errors) < 1e-11
    )


def run():
    c = {}
    out = {"checks": c}
    out["contact_columns"] = [
        "time",
        "trace_plus_X",
        "volume_loss_percent_P",
        "trace_P",
        "trace_minus_X",
    ]
    transport(out, c)
    contact(out, c)
    echo(out, c)
    return out
