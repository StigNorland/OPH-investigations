"""Independent reconstruction of the static DM-32 ring. Run with Python, NumPy and SciPy."""
import json
import numpy as np
from scipy.linalg import block_diag, null_space, orth
from scipy.optimize import root

J, KAPPA, GAMMA = 0.1, 0.35, 0.002
G = GAMMA / 5
TETRA = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
AXIS = np.array([1., 0., 0., 0.])


def branch(cells, active):
    active = np.array(active, dtype=int)
    def pack(x):
        c = np.ones(cells)
        c[active] = x
        return c
    def derivative(x):
        s = 1 + 4 * pack(x)
        det_prime = 128 / 27 * x * (1 - x*x)**2 * (1 - 16*x*x)
        neighbors = np.roll(s, 1) + np.roll(s, -1)
        return -4*J*s[active] - KAPPA*det_prime - 4*G*neighbors[active]
    sol = root(derivative, np.full(len(active), -0.25), tol=1e-12)
    if max(abs(derivative(sol.x)), default=0) > 2e-13:
        raise ArithmeticError(sol.message)
    c = pack(sol.x)
    q = np.tile(AXIS, (cells, 5, 1))
    q[:, 1:, 0] = c[:, None]
    q[:, 1:, 1:] = np.sqrt(1-c*c)[:, None, None] * TETRA
    return q, (1+4*c)[active]


def energy(q):
    s = q.sum(axis=1)
    gram = q.transpose(0, 2, 1) @ q
    return float(np.sum(J/2*(25 - (s*s).sum(axis=1)) - KAPPA*np.linalg.det(gram)
                        + G*(25 - (s*np.roll(s, -1, axis=0)).sum(axis=1))))


def internal_gradient(q):
    gram = q.T @ q
    cof = np.empty_like(gram)
    for i,j in np.ndindex(4,4):
        minor = np.delete(np.delete(gram, i, axis=0), j, axis=1)
        cof[i,j] = (-1)**(i+j) * np.linalg.det(minor)
    return -J*q.sum(axis=0) - 2*KAPPA*(q @ cof)


def tangent_hessian(q):
    # Complex-step local derivative, exact link derivative, unit-sphere curvature.
    n = len(q)
    s = q.sum(axis=1)
    bases = [block_diag(*(null_space(v[None,:]) for v in cell)) for cell in q]
    link = -G * np.tile(np.eye(4), (5,5))
    h = np.zeros((15*n,15*n))
    grad_error = 0.
    def sl(i):
        return slice(15*i, 15*i+15)
    for m,cell in enumerate(q):
        basis = bases[m]
        grad = internal_gradient(cell) - G*(s[(m-1)%n] + s[(m+1)%n])
        grad_error = max(grad_error, float(np.max(abs(basis.T @ grad.ravel()))))
        multiplier = (grad*cell).sum(axis=1)
        local = np.column_stack([
            internal_gradient(cell.astype(complex) + 1e-20j*v.reshape(5,4)).imag.ravel()/1e-20
            for v in basis.T])
        h[sl(m),sl(m)] = basis.T @ local - np.diag(np.repeat(multiplier,3))
        nxt = (m+1)%n
        cross = basis.T @ link @ bases[nxt]
        h[sl(m),sl(nxt)] += cross
        h[sl(nxt),sl(m)] += cross.T
    return (h+h.T)/2, grad_error, block_diag(*bases)


def check(cells, sites, spectrum=True):
    q, amplitude = branch(cells,sites)
    row = dict(cells=cells, defects=list(sites), energy=energy(q), amplitude=amplitude.tolist())
    if spectrum:
        h, residual, basis = tangent_hessian(q)
        lam = np.linalg.eigvalsh(h)
        # All cells rotate together. Each structured cell can also rotate its
        # tetrahedron about the common S-axis without changing any bond.
        generators = []
        for i in range(4):
            for j in range(i+1, 4):
                rotated = np.zeros_like(q)
                rotated[:,:,i] = q[:,:,j]
                rotated[:,:,j] = -q[:,:,i]
                generators.append(basis.T @ rotated.ravel())
                if i > 0:
                    for m in sites:
                        one = np.zeros_like(q)
                        one[m] = rotated[m]
                        generators.append(basis.T @ one.ravel())
        symmetry = orth(np.stack(generators,axis=1),rcond=1e-12)
        transverse = null_space(symmetry.T)
        physical = np.linalg.eigvalsh(transverse.T @ h @ transverse)
        # Check several independent geodesic directions against the original energy.
        rng = np.random.default_rng(32)
        errors = []
        for _ in range(3):
            u = rng.normal(size=len(h))
            u /= np.linalg.norm(u)
            v = (basis @ u).reshape(q.shape)
            t = 0.0005
            angle = np.linalg.norm(v,axis=2,keepdims=True)*t
            p = np.cos(angle)*q
            d = t*np.sinc(angle/np.pi)*v
            fd = (energy(p+d)+energy(p-d)-2*energy(q))/t**2
            errors.append(abs(fd-u@h@u))
        row.update(symmetry_rank=symmetry.shape[1], symmetry_residual=float(np.linalg.norm(h@symmetry,ord=2)),
                   smallest_after_symmetry_projection=float(physical[0]), projected_gradient=residual, min_eigenvalue=float(lam[0]),
                   negative_below_minus_1e_13=int(sum(lam < -1e-13)),
                   zero_band_1e_13=int(sum(abs(lam)<=1e-13)),
                   first_positive_above_1e_13=lam[lam>1e-13][:9].tolist(),
                   max_directional_curvature_error=max(errors))
        if residual>1e-12 or max(errors)>1e-6:
            raise ArithmeticError(row)
    return row


def run():
    rows = []
    for cells in (5, 7, 9, 11, 17, 33):
        for sites in ([0], [0,2], [0,1], [0,1,2]):
            rows.append(check(cells,sites))
        if cells>=7:
            rows.append(check(cells,[0,2,4]))
        if cells>=9:
            rows.append(check(cells,[0, cells//2]))
    for count in (4,8,16):
        rows.append(check(33,range(count),False))
    return rows

if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
