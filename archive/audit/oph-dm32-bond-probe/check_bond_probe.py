"""DM-32 nine-cell bond-strength control. Run with Python, NumPy and SciPy."""
import json
import numpy as np
from verify_dm32 import G, branch, tangent_hessian


def check(sites):
    states, _ = branch(9, sites)
    hessian, stationarity, basis = tangent_hessian(states)
    curvature, modes = np.linalg.eigh(hessian)
    first = curvature[curvature > 1e-10][0]
    group = np.abs(curvature - first) < 1e-13
    sums = states.sum(axis=1)
    probes = []
    for left in range(len(states)):
        right = (left + 1) % len(states)
        # Derivative of the bond energy gradient under a fractional change
        # of its coefficient G. The sign has no effect on squared overlap.
        gradient = np.zeros_like(states)
        gradient[left] = -G * sums[right]
        gradient[right] = -G * sums[left]
        probes.append(basis.T @ gradient.ravel())
    probes = np.column_stack(probes)
    spectral = modes.T @ probes
    norm = np.linalg.norm(probes)
    positive = curvature > 1e-10
    return dict(defect_sites=sites, stationarity_residual=stationarity,
                lowest_positive_curvature=first, multiplicity=int(group.sum()),
                soft_subspace_overlap_ratio=np.linalg.norm(spectral[group])/norm,
                probe_norm=norm,
                positive_subspace_overlap_ratio=np.linalg.norm(spectral[positive])/norm,
                next_distinct_curvature=float(curvature[curvature > first+1e-13][0]))


if __name__ == '__main__':
    print(json.dumps([check(sites) for sites in ([0, 2], [0, 1])], indent=2))
