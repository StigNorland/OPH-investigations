# What survives a collision of two wave packets?

[All instruments](README.md) · [Source](collisions.py) · [Saved report](../results/reconstructed/collisions.json)

## What we measure

We collide two packets with zero total charge and look for charge separation after impact. Nine samples per trajectory record intrinsic energy, gravitational interaction, total charge, left-half charge and an estimate of rest energy per unit charge. We repeat the run at two resolutions.

## What we assume

The field acceleration is Δχ − [(1 − |χ|²)² + 2Φ]χ. The two packets have amplitude 2.1, carrier wave number 1, orthogonal complex phases and compact cosine-squared envelopes. We choose an inward time derivative with factor √2. The historical preparation is incomplete.

| Model | Box and initial geometry | Grid spacing | End time |
|---|---|---|---|
| 1D | Periodic length 960, separation 48, half-width 12 | 0.2 and 0.1 | 400 |
| 3D | 84 × 48 × 48, separation 30, half-width 10, transverse Gaussian width 6 | 1.5 and 1.2 | 60 |

Centered leapfrog uses a time step equal to the smaller of 0.1 and one fifth of the spacing. The 3D run damps the outer six units. We compare gravity off, a Newtonian kernel and a collective correction multiplying it by 1 + 0.517486145/|k|. Both potentials use the instantaneous density |χ|², a periodic Fourier solve without its constant mode and G = 10⁻⁴ in model units.

## How to read the result

Compare grids before interpreting a candidate remnant. An entire half-box includes escaping radiation and can combine opposite charges. Even the sign of the 1D half-box charge changes with resolution. The original detection window is unknown, so the calculation leaves the binding question open.

## Run and inspect

From the project root run `python3 run.py collisions`.

Experiments using this instrument

[E219](../experiments/DM/E219/README.md) · [E220](../experiments/DM/E220/README.md) · [E221](../experiments/DM/E221/README.md)

The [localized follow-up](remnants.md) measures each sign separately.
