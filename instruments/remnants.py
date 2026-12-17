"""E219 packet refinement. Alternative data, with a fixed selection rule for local readout."""

import hashlib
import subprocess
import tempfile
from pathlib import Path

import numpy as np


def acceleration(y, dx):
    return (np.roll(y, 1) + np.roll(y, -1) - 2 * y) / dx**2 - (1 - abs(y) ** 2) ** 2 * y


def initial(dx, factor):
    n = round(960 / dx)
    x = (np.arange(n) - (n - 1) / 2) * dx
    y = np.zeros(n, complex)
    v = y.copy()
    for side, pol in [(-1, 1), (1, 1j)]:
        z = x - side * 24
        wave = 2.1 * pol * np.cos(np.pi * z / 24) ** 2 * np.cos(z) * (abs(z) < 12)
        y += wave
        v += side * factor * (np.roll(wave, -1) - np.roll(wave, 1)) / (2 * dx)
    return x, y, v


def measure(t, x, y, v, dx):
    charge = dx * (y.conj() * v).imag
    sq = abs(y) ** 2
    grad2 = abs(np.roll(y, -1) - y) ** 2
    energy = dx * (
        0.5 * abs(v) ** 2
        + sq * (0.5 + sq * (-0.5 + sq / 6))
        + (grad2 + np.roll(grad2, 1)) / (4 * dx * dx)
    )
    momentum = -0.5 * (v.conj() * (np.roll(y, -1) - np.roll(y, 1))).real
    row = dict(
        t=t,
        Q=charge.sum(),
        energy=energy.sum(),
        momentum=momentum.sum(),
        half_charge=charge[: len(x) // 2].sum(),
    )
    if t < 300:
        return row
    # Anchor at the largest absolute integrated charge in a width-12 interval.
    # All three intervals must fit on the left side, away from the opposite packet.
    cs = np.r_[0, np.cumsum(charge)]
    r = round(6 / dx)
    centers = np.arange(4 * r, len(x) // 2 - 4 * r + 1)
    total = cs[centers + r] - cs[centers - r]
    row["largest_absolute"] = "positive" if max(total) > -min(total) else "negative"
    for name, i in [("positive", np.argmax(total)), ("negative", np.argmin(total))]:
        k = centers[i]
        anchor = {"x": x[k] - dx / 2}
        row[name] = anchor
        for radius in (6, 12, 24):
            a = round(radius / dx)
            sl = slice(k - a, k + a)
            q, e, p = [float(field[sl].sum()) for field in (charge, energy, momentum)]
            ratio = (
                np.sqrt(e * e - p * p) / abs(q)
                if abs(q) > 1e-12 and abs(p) <= e
                else None
            )
            mirror = charge[len(x) - k - a : len(x) - k + a].sum()
            anchor[f"r{radius}"] = dict(
                Q=q, E=e, P=p, rest_per_charge=ratio, mirror_error=abs(q + mirror)
            )
    return row


def experiment(binary, dx, ratio, factor=np.sqrt(2)):
    x, y, v = initial(dx, factor)
    steps = round(400 / (ratio * dx))
    dt = 400 / steps
    prev = y - dt * v + 0.5 * dt**2 * acceleration(y, dx)
    start = np.array([y.real, y.imag, prev.real, prev.imag])
    cmd = [str(binary), str(len(y)), str(steps), str(steps // 16)]
    raw = subprocess.check_output(cmd, input=start.tobytes())
    snapshots = np.frombuffer(raw, dtype=np.float64).reshape(16, 4, len(y))
    rows = [measure(0, x, y, v, dx)]
    first = snapshots[0, 0] + 1j * snapshots[0, 1]
    if dx == 0.2 and ratio == 0.2:
        # Cross-check the independent implementation before a collision.
        for _ in range(steps // 16):
            prev, y = y, 2 * y - prev + dt**2 * acceleration(y, dx)
        comparison = np.max(abs(y - first))
    else:
        comparison = None
    for j, (a, b, u, w) in enumerate(snapshots, 1):
        y = a + 1j * b
        prev = u + 1j * w
        v = (y - prev) / dt + 0.5 * dt * acceleration(y, dx)
        rows.append(measure(j * 25, x, y, v, dx))
    return dict(
        dx=dx,
        dt=dt,
        velocity_factor=factor,
        steps=steps,
        python_crosscheck=comparison,
        max_charge_error=max(abs(r["Q"]) for r in rows),
        max_relative_energy_error=max(
            abs(r["energy"] / rows[0]["energy"] - 1) for r in rows
        ),
        trace=rows,
    )


def run():
    src = Path(__file__).with_name("charge_line.cpp")
    flags = ["-std=c++17", "-O3", "-ffp-contract=off"]
    c = {}
    out = dict(
        checks=c,
        scope="E219 alternative. Each time selects a new candidate. No worldline is inferred.",
        compiler=subprocess.check_output(["g++", "--version"], text=True).splitlines()[
            0
        ],
        compiler_flags=flags,
        cpp_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
    )
    with tempfile.TemporaryDirectory(dir=".scratch") as tmp:
        binary = Path(tmp).resolve() / "evolve"
        subprocess.run(["g++", *flags, str(src), "-o", str(binary)], check=True)
        rows = [experiment(binary, dx, 0.2) for dx in [0.2, 0.1, 0.05, 0.025]]
        fine = experiment(binary, 0.025, 0.1)
        variants = [experiment(binary, dx, 0.2, 1.0) for dx in [0.2, 0.1, 0.05, 0.025]]
    out["alternative_velocity"] = variants
    out["levels"] = rows
    out["half_step"] = fine
    c["independent propagation to t=25"] = rows[0]["python_crosscheck"] < 1e-9
    c["charge balance"] = (
        max(r["max_charge_error"] for r in [*rows, fine, *variants]) < 1e-7
    )
    c["energy drift"] = (
        max(r["max_relative_energy_error"] for r in [*rows, fine, *variants]) < 0.005
    )
    observations = [
        t[sign][f"r{radius}"]
        for r in [*rows, fine, *variants]
        for t in r["trace"][-5:]
        for sign in ["positive", "negative"]
        for radius in [6, 12, 24]
    ]
    c["finite windows"] = all(
        item["rest_per_charge"] is not None and np.isfinite(item["rest_per_charge"])
        for item in observations
    )
    c["reflection and charge conjugation"] = (
        max(item["mirror_error"] for item in observations) < 1e-7
    )
    return out
