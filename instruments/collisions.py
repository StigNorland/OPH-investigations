"""DM19–21 alternative protocols. No stored collision data or fitted remnant claims."""

import numpy as np
from scipy.fft import fftfreq, irfftn, rfftfreq, rfftn


def solve(dx, dim, gravity="off"):
    lengths = (960,) if dim == 1 else (84, 48, 48)
    shape = tuple(round(L / dx) for L in lengths)
    end = 400 if dim == 1 else 60
    n = round(end / min(0.1, dx / 5))
    dt = end / n
    grid = np.ix_(*[(np.arange(m) - (m - 1) / 2) * dx for m in shape])
    x = grid[0]
    width, sep = (12.0, 48.0) if dim == 1 else (10.0, 30.0)
    chi = np.zeros(shape, dtype=complex)
    vel = chi.copy()
    sponge = np.zeros(shape)
    transverse = np.exp(-sum(y * y for y in grid[1:]) / 72)
    if dim == 3:
        for coord, length in zip(grid, lengths):
            sponge += 1.5 * np.clip(1 - (length / 2 - abs(coord)) / 6, 0, 1) ** 2
    for side, pol in [(-1, 1), (1, 1j)]:
        u = x - side * sep / 2
        envelope = np.cos(0.5 * np.pi * np.clip(u / width, -1, 1)) ** 2
        wave = 2.1 * pol * transverse * envelope * np.cos(u) * (abs(u) < width)
        chi += wave
        # Inward traveling Klein-Gordon carrier. Initial velocity is an assumption.
        vel += (
            side * np.sqrt(2) * (np.roll(wave, -1, 0) - np.roll(wave, 1, 0)) / (2 * dx)
        )
    axes = range(dim)
    if gravity != "off":
        freq = [
            (rfftfreq if i == dim - 1 else fftfreq)(m, dx) for i, m in enumerate(shape)
        ]
        k2 = sum((2 * np.sin(np.pi * dx * f) / dx) ** 2 for f in np.ix_(*freq))
        k2.flat[0] = np.inf
        kernel = -4 * np.pi * 1e-4 / k2
        if gravity == "collective":
            kernel *= 1 + 0.517486145 / np.sqrt(k2)

    def force(y):
        a = abs(y) ** 2
        potential = 0.0 if gravity == "off" else irfftn(kernel * rfftn(a), s=shape)
        lap = sum(np.roll(y, 1, i) + np.roll(y, -1, i) for i in axes) - 2 * dim * y
        return lap / dx**2 - ((1 - a) ** 2 + 2 * potential) * y, potential

    def observe(t, y, v, potential):
        q = (y.conj() * v).imag
        a = abs(y) ** 2
        energy = 0.5 * abs(v) ** 2 + a * (0.5 + a * (-0.5 + a / 6))
        for i in axes:
            diff = abs(np.roll(y, -1, i) - y) ** 2
            energy += (diff + np.roll(diff, 1, i)) / (4 * dx**2)
        cut = shape[0] // 2
        left = np.s_[:cut]

        def integral(field):
            return float(field.sum() * dx**dim)

        momentum = [
            -integral((v.conj() * (np.roll(y, -1, i) - np.roll(y, 1, i))).real[left])
            / (2 * dx)
            for i in axes
        ]
        rest2 = integral(energy[left]) ** 2 - np.dot(momentum, momentum)
        charge = integral(q[left])
        ratio = (
            None
            if abs(charge) < 1e-10 or rest2 < 0
            else float(np.sqrt(rest2) / abs(charge))
        )
        return dict(
            t=t,
            charge=integral(q),
            left_charge=charge,
            intrinsic=integral(energy),
            interaction=0.5 * integral(a * potential),
            left_rest_per_charge=ratio,
            max_density=float(a.max()),
        )

    acc, pot = force(chi)
    trace = [observe(0, chi, vel, pot)]
    # Centered damping. Track charge lost in the sponge separately.
    prev = chi - dt * vel + 0.5 * dt**2 * (acc - sponge * vel)
    f = sponge * dt / 2
    loss = 0.0
    max_balance = 0.0
    sample = {round(n * j / 8) for j in range(1, 9)}
    for i in range(1, n + 1):
        nxt = (2 * chi - (1 - f) * prev + dt**2 * acc) / (1 + f)
        if dim == 3:
            loss += (
                float((sponge * (chi.conj() * (nxt - prev)).imag).sum()) * dx**dim / 2
            )
        prev, chi = chi, nxt
        acc, pot = force(chi)
        if i in sample:
            # Centered velocity at the measured step, without an extra evolution.
            v = ((chi - prev) / dt + acc * dt / 2) / (1 + f)
            row = observe(i * dt, chi, v, pot)
            trace.append(row)
            max_balance = max(
                max_balance,
                abs(
                    row["charge"]
                    + loss
                    + 0.5 * dt * np.sum(sponge * (chi.conj() * v).imag) * dx**dim
                    - trace[0]["charge"]
                ),
            )
    return dict(
        shape=shape,
        dx=dx,
        dt=dt,
        gravity=gravity,
        charge_balance=float(max_balance),
        trace=trace,
    )


def run():
    c = {}
    out = {
        "checks": c,
        "scope": "Alternative initial data. Half-box rest energy includes radiation.",
    }
    for dx in [0.2, 0.1]:
        row = solve(dx, 1)
        out[f"1d_{dx}"] = row
        data = row["trace"]
        c[f"E219 charge and energy dx={dx}"] = (
            row["charge_balance"] < 1e-8
            and max(abs(r["intrinsic"] / data[0]["intrinsic"] - 1) for r in data)
            < 0.005
        )
    for dx in [1.5, 1.2]:
        group = [solve(dx, 3, g) for g in ["off", "newton", "collective"]]
        out[f"3d_{dx}"] = group
        c[f"E220 neutral and absorbing dx={dx}"] = all(
            abs(r["trace"][0]["charge"]) < 1e-10
            and r["charge_balance"] < 1e-7
            and r["trace"][-1]["intrinsic"] < r["trace"][0]["intrinsic"]
            for r in group
        )
        a, b, d = [r["trace"][0]["interaction"] for r in group]
        c[f"E221 identical initial density dx={dx}"] = (
            d < b < a == 0
            and np.ptp([r["trace"][0]["intrinsic"] for r in group]) < 1e-10
        )
    return out
