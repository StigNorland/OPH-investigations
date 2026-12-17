"""E101 precision analysis and independent stationary controls for E112."""

import csv
import json
import runpy
from math import pi
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import circulant, eigh
from scipy.optimize import brentq

SOURCE = Path("archive/bridge/SSV_OPH_Experiment_12")
G, C, M = 0.85, 1.0, 250.0


def restoring():
    """Convolve the normalized Gaussian with the specified cosine. Units as in E101."""
    width = 0.8

    def curvature(k):
        return 0.5 * k * k * np.exp(-0.5 * (k * width) ** 2)

    def direct(k):
        def integrand(x):
            rho = np.exp(-0.5 * (x / width) ** 2) / (np.sqrt(2 * pi) * width)
            return 0.5 * np.cos(k * x) * rho * (1 / width**2 - x * x / width**4)

        return 2 * quad(integrand, 0, 10, epsabs=1e-14, epsrel=1e-13)[0]

    k = 0.1885
    target = 0.01756
    k_interval = np.array([k - 5e-5, k + 5e-5])
    c_interval = np.array([target - 5e-6, target + 5e-6])
    accepted = [brentq(lambda a: curvature(a) - y, 0.18, 0.20) for y in c_interval]
    return dict(
        stated_k=k,
        convolution=direct(k),
        analytic=curvature(k),
        reported=target,
        nominal_error=curvature(k) - target,
        nominal_rounding_match=bool(c_interval[0] <= curvature(k) < c_interval[1]),
        k_interval_if_rounded=k_interval,
        coefficient_range_if_rounded=curvature(k_interval),
        k_interval_for_target=accepted,
        common_interval=[
            max(accepted[0], k_interval[0]),
            min(accepted[1], k_interval[1]),
        ],
    )


def solve_even(grid, initial, velocity=0.0):
    """Newton solve for the normalized, even stationary orbital and its multiplier.

    Removing odd modes eliminates the near-null translation direction. The
    even subspace includes the single Nyquist and zero positions.
    """
    n = len(grid.x)
    if n % 2:
        raise ValueError("Even grid required")
    size = n // 2 + 1
    mirror = np.minimum(np.arange(n), n - np.arange(n))
    lift = np.eye(size)[mirror]
    weights = grid.dx * np.bincount(mirror)
    fourier = np.fft.rfft(lift, axis=0)
    q2 = grid.k[:size, None] ** 2
    T = np.fft.irfft(fourier * q2 / 2, axis=0)[:size]
    green = np.fft.irfft(-G * fourier / (1 + (C - M * velocity**2) * q2), axis=0)[:size]
    phi = (initial[:size] + initial[(-np.arange(size)) % n]) / 2
    phi /= np.sqrt(weights @ phi**2)
    mu = (weights * phi) @ (T @ phi + G * (green @ phi**2) * phi)
    history = []
    for _ in range(12):
        s = green @ phi**2
        f = T @ phi + (G * s - mu) * phi
        residual = np.r_[f, weights @ phi**2 - 1]
        history.append(float(np.max(abs(residual))))
        if history[-1] < 2e-13 and abs(residual[-1]) < 1e-15:
            break
        jac = T + np.diag(G * s - mu) + 2 * G * phi[:, None] * green * phi
        matrix = np.block(
            [[jac, -phi[:, None]], [(2 * weights * phi)[None, :], np.zeros((1, 1))]]
        )
        step = np.linalg.solve(matrix, residual)
        phi -= step[:-1]
        mu -= step[-1]
    else:
        raise ArithmeticError(history)
    return phi[mirror], s[mirror], history


def characterize(grid, phi, s, velocity=0.0):
    def kinetic(y):
        return np.fft.ifft(0.5 * grid.k**2 * np.fft.fft(y)).real

    def integral(y):
        return np.sum(y) * grid.dx

    h = kinetic(phi) + G * s * phi
    eig = integral(phi * h)
    field_residual = s + 2 * (C - M * velocity**2) * kinetic(s) + G * phi**2
    return dict(
        lattice_mass=64 * (1 + M * integral(grid.derivative(s).real ** 2)),
        radius=np.sqrt(integral(grid.x**2 * phi**2)),
        center=integral(grid.x * phi**2),
        energy=integral(phi * (kinetic(phi) + 0.5 * G * s * phi)),
        orbital_residual=np.linalg.norm(h - eig * phi) * np.sqrt(grid.dx),
        field_residual=np.linalg.norm(field_residual) * np.sqrt(grid.dx),
        norm_error=abs(integral(phi**2) - 1),
    )


def stationary_evolution(grid, phi, s, times):
    """Unsplit frozen-field evolution by diagonalizing the entire spectral grid Hamiltonian."""
    T = circulant(np.fft.ifft(0.5 * grid.k**2).real)
    vals, vec = eigh(T + np.diag(G * s))
    psi = phi * np.exp(0.03j * grid.x)
    amplitudes = (vec.T @ psi)[:, None] * np.exp(-1j * vals[:, None] * times)
    prob = abs(vec @ amplitudes) ** 2
    return grid.dx * grid.x @ prob, float(max(abs(prob.sum(axis=0) * grid.dx - 1)))


def compare_frozen(sim, grid, profiles):
    with (SOURCE / "trace_frozen.csv").open() as f:
        archive = list(csv.DictReader(f))
    times = np.array([float(row["time"]) for row in archive])
    old = np.array([float(row["pair"]) for row in archive])

    def sample(profile, dt):
        rows = sim["trajectory"](grid, *profile, 0.03, False, dt)
        if not np.array_equal([r["time"] for r in rows], times):
            raise ArithmeticError("Sample times differ")
        return np.array([r["pair"] for r in rows])

    original = sample(profiles["package"], 0.1)
    ideal = profiles["newton"]
    unsplit, norm_error = stationary_evolution(grid, *ideal, times)
    split = [sample(ideal, dt) for dt in [0.2, 0.1, 0.05, 0.025]]
    maxerr = np.array([max(abs(v - unsplit)) for v in split])
    # Apply the identical integrator to a second independently refined equilibrium.
    other = sample(profiles["sech"], 0.1)
    alternative = sample(profiles["perturbed"], 0.1)
    # Compare the complete traces to test the hypothesis of a common drift shape.
    x = original - split[1]
    y = old - split[1]
    projection = x @ y / (x @ x)
    return dict(
        samples=len(times),
        times=times[::25],
        archive=old[::25],
        package=original[::25],
        newton_dt_01=split[1][::25],
        newton_unsplit=unsplit[::25],
        dt=[0.2, 0.1, 0.05, 0.025],
        max_split_error=maxerr,
        ratios=maxerr[:-1] / maxerr[1:],
        frozen_norm_error=norm_error,
        package_archive_max=max(abs(original - old)),
        refined_seeds_max=max(abs(split[1] - other)),
        alternative_seed_max=max(abs(alternative - original)),
        package_newton_max=max(abs(x)),
        archive_newton_max=max(abs(y)),
        shape_projection=projection,
        relative_shape_residual=np.linalg.norm(y - projection * x) / np.linalg.norm(y),
        end=dict(
            archive=old[-1],
            package=original[-1],
            newton_dt_01=split[1][-1],
            other_seed_dt_01=alternative[-1],
            newton_unsplit=unsplit[-1],
        ),
    )


def run():
    sim = runpy.run_path(str(SOURCE / "experiment12.py"))
    historical = json.loads((SOURCE / "results.json").read_text())
    c = {}
    output = dict(
        checks=c,
        scope="Independent diagnostics. Original comparisons remain unchanged.",
    )
    f = output["E101"] = restoring()
    c["E101 quadrature agrees with the analytic derivative"] = (
        abs(f["analytic"] - f["convolution"]) < 2e-14
    )
    c["E101 overlapping rounding intervals"] = (
        f["common_interval"][0] < f["common_interval"][1]
    )
    c["E101 literal mismatch retained"] = not f["nominal_rounding_match"]
    output["historical"] = dict(
        lattice_mass=historical["lattice_mass"],
        radius=historical["rms_radius"],
        refined_lattice_mass=historical["refined_lattice_mass"],
    )
    grid = sim["Grid"](256.0, 0.25)
    package = grid.profile()
    perturbed = grid.profile(seed=1 / np.cosh(grid.x / 3.01))
    newton = solve_even(grid, package[0])
    sech = solve_even(grid, 1 / np.cosh(grid.x / 3))
    profiles = dict(
        package=package, perturbed=perturbed, newton=newton[:2], sech=sech[:2]
    )
    output["profiles"] = p = {
        name: characterize(grid, *pair) for name, pair in profiles.items()
    }
    output["residual_histories"] = [newton[2], sech[2]]
    c["E112 two Newton starts"] = max(abs(newton[0] - sech[0])) < 1e-11
    c["E112 field and orbital equations"] = (
        max(
            p["newton"][key]
            for key in ("orbital_residual", "field_residual", "norm_error")
        )
        < 1e-12
    )
    other = sim["Grid"](320.0, 0.2)
    a, b, _ = solve_even(other, 1 / np.cosh(other.x / 3))
    output["refined"] = refined = characterize(other, a, b)
    c["E112 equilibrium grid refinement"] = (
        abs(refined["lattice_mass"] - p["newton"]["lattice_mass"]) < 1e-8
    )
    c["E112 prepared energy stationary"] = (
        abs(p["package"]["energy"] - p["newton"]["energy"]) < 1e-11
    )
    energy0 = p["newton"]["energy"]
    output["moving"] = []
    for v in [0.008, 0.004, 0.002, 0.001, 0.0005]:
        phi, s, _ = solve_even(grid, newton[0], v)
        E, P = grid.moving_energy_momentum(phi, s, v)
        output["moving"].append([v, 64 * P**2 / (2 * (E - energy0)), 64 * P / v])
    mass = np.array(output["moving"])[:, 1]
    output["extrapolations"] = (4 * mass[1:] - mass[:-1]) / 3
    output["extrapolated_mass"] = output["extrapolations"][-1]
    c["E112 curvature limit"] = (
        abs(output["extrapolated_mass"] - p["newton"]["lattice_mass"]) < 2e-6
    )
    output["frozen"] = trace = compare_frozen(sim, grid, profiles)
    c["E112 unitary spectral evolution"] = trace["frozen_norm_error"] < 1e-11
    c["E112 independent starting profiles"] = trace["refined_seeds_max"] < 1e-9
    c["E112 second order integrator"] = np.all(abs(trace["ratios"] - 4) < 0.1)
    return output
