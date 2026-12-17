"""Independent controls for the sign, source ordering, and cube adjacency choices."""

from itertools import combinations

import numpy as np
from scipy import sparse
from scipy.linalg import null_space
from scipy.sparse.linalg import expm_multiply

from . import cube, fermions, response


def reflection(out, c):
    # Lift parity to the antisymmetric Fock basis, including the reordering sign.
    h, sites = fermions.lattice(1, True)
    basis, contact, H = fermions.sector(h)
    reflected = np.array(
        [2 * sites[tuple(-a for a in x)] + s for x in sites for s in [0, 1]]
    )
    states = reflected[np.array(list(basis))]
    sign = (-1) ** sum(
        (states[:, a] > states[:, b]).astype(int) for a, b in combinations(range(3), 2)
    )
    rows = [basis[tuple(v)] for v in np.sort(states, axis=1)]
    P = sparse.csr_matrix((sign, (rows, np.arange(len(rows)))), shape=H.shape)
    D = sparse.diags(contact, dtype=float)
    resid = [
        sparse.linalg.norm(P @ P - sparse.eye(len(basis))),
        sparse.linalg.norm(P @ H @ P + H),
        sparse.linalg.norm(P @ D @ P - D),
    ]
    c["E019 full sector reflection"] = max(resid) == 0
    out["reflection"] = dict(
        dimension=len(basis),
        parity_squared_error=resid[0],
        hopping_error=resid[1],
        contact_error=resid[2],
    )
    c["E020 contact and one-body sign"] = np.array_equal(
        h[np.ix_(reflected, reflected)], -h
    ) and np.array_equal(contact[rows], contact)


def kick(out, c):
    # Construct exchange through pair permutations, independently of diagonal-basis susceptibility.
    eye = sparse.eye(256, format="csr")
    sites = np.arange(256)
    H = sparse.csr_matrix((256, 256))
    X = [eye[sites ^ (1 << i)] for i in range(8)]
    for i in range(8):
        H -= (-1) ** i.bit_count() * X[i] / 8
        for d in (1, 2, 4):
            j = i ^ d
            if i >= j:
                continue
            differ = ((sites >> i) ^ (sites >> j)) & 1
            perm = sites ^ (differ << i) ^ (differ << j)
            H += (eye[perm] - eye) * 0.5
    values, V = np.linalg.eigh(H.toarray())
    g = V[:, 0]
    e = g * (-1) ** (sites % 2)
    c["E042 alternate spin preparation"] = (
        abs(values[0] + 8.239912399882) < 1e-12
        and abs(e @ (H @ e) - values[0] - 1.825861195061) < 1e-12
    )
    reference = {}
    response.spin(reference, {})
    comparison = {}
    t = np.array([0.05, 0.20, 0.50, 1.0])
    for src, read in [(1, 0), (0, 1)]:
        label = f"drive_{src}_read_{read}"

        def experiment(angle):
            # Exact finite kicks. Use the same ±angle for both preparations.
            x = np.column_stack(
                [
                    np.cos(angle) * p + sign * 1j * np.sin(angle) * (X[src] @ p)
                    for p in (e, g)
                    for sign in (-1, 1)
                ]
            )
            result = []
            for time in t:
                y = expm_multiply(-1j * time * H, x)
                obs = (y.conj() * (X[read] @ y)).sum(axis=0).real
                result.append((obs[0] - obs[1] - obs[2] + obs[3]) / (2 * angle))
            return np.array(result)

        angles = np.array([0.04, 0.02, 0.01])
        trials = np.array([experiment(a) for a in angles])
        # For X²=I, the odd part of the response is proportional to sin(2 angle).
        estimates = trials / np.sinc(2 * angles[:, None] / np.pi)
        truth = np.array(reference[label])
        deviation = np.max(abs(estimates - truth))
        errors = np.max(abs(trials - truth), axis=1)
        c[f"E043 {label} direct kicks"] = deviation < 1e-11 and np.allclose(
            errors[:-1] / errors[1:], 4, rtol=0.001
        )
        comparison[label] = dict(
            angles=angles,
            raw_estimates=trials,
            normalized=estimates[-1],
            max_error=deviation,
        )
    a = comparison["drive_1_read_0"]["normalized"]
    b = comparison["drive_0_read_1"]["normalized"]
    c["E043 direction resolved"] = (
        np.allclose(
            a, [-0.041726, -0.165050, -0.388302, -0.621905], rtol=0, atol=5.1e-7
        )
        and abs(a[-1] - b[-1]) > 0.2
    )
    out["kicks"] = dict(times=t, **comparison)


def hubbard(A):
    # Independent tensor-product construction, no mutating a shared hopping matrix or its caches.
    h = A / 16
    occ = list(combinations(range(8), 4))
    columns = {s: i for i, s in enumerate(occ)}
    up = np.zeros((len(occ), len(occ)))
    for j, s in enumerate(occ):
        for old, x in enumerate(s):
            for y in np.flatnonzero(h[:, x]):
                if y in s:
                    continue
                z = tuple(sorted((set(s) - {x}) | {y}))
                up[columns[z], j] += float(h[y, x]) * (-1) ** (old + z.index(y))
    ev, vecs = np.linalg.eigh(up)
    g = vecs[:, 0]
    H = np.kron(up - ev[0] * np.eye(len(occ)), np.eye(8)) + np.kron(np.eye(len(occ)), h)
    H += np.diag([int(x in s) for s in occ for x in range(8)])
    Z = np.kron(g[:, None], np.eye(8))
    R = np.kron(null_space(g[None]), np.eye(8))
    B = R.T @ H @ R
    W = R.T @ H @ Z
    spectrum = np.linalg.eigvalsh(B)
    Y = np.linalg.solve(B, W)
    C0 = W.T @ Y
    C1 = Y.T @ Y
    bound = np.eye(8) + 4 * C0 @ C0
    template = 0.3633623064 * np.eye(8) + 0.0105943755 * A
    edges = np.array(
        [
            A[i, i ^ a] * A[i ^ a, i ^ a ^ b] * A[i ^ a ^ b, i ^ b] * A[i ^ b, i]
            for a, b in combinations([1, 2, 4], 2)
            for i in range(8)
            if not i & (a | b)
        ]
    )
    return dict(
        face_products=edges,
        ground_energy=ev[0],
        spectator_spectrum=np.linalg.eigvalsh(A),
        B_range=spectrum[[0, -1]],
        C0_row=C0[0],
        template_error=np.linalg.norm(C0 - template),
        bound=np.linalg.eigvalsh(bound),
        temporal=np.linalg.eigvalsh(np.eye(8) + C1),
        lower_slack=np.linalg.eigvalsh(C1 - 4 * C0 @ C0)[0],
        reference_bound=np.linalg.eigvalsh(np.eye(8) + 4 * template @ template),
    )


def run():
    c = {}
    out = {"checks": c}
    signed = out["pi_flux"] = hubbard(cube.A)
    unsigned = out["zero_flux"] = hubbard(abs(cube.A))
    c["E010 signed full operator"] = (
        signed["template_error"] < 1e-8
        and abs(signed["ground_energy"] + np.sqrt(3) / 4) < 1e-12
    )
    c["E107 ordinary cube is inequivalent"] = np.all(
        signed["face_products"] == -1
    ) and np.all(unsigned["face_products"] == 1)
    c["E107 recomputed inequality"] = (
        min(row["lower_slack"] for row in (signed, unsigned)) > -1e-12
    )
    c["E107 test of coefficient transfer"] = unsigned["template_error"] > 1e-4
    kick(out, c)
    reflection(out, c)
    return out
