# Which responses can persist at large distances?

[All instruments](README.md) · [Source](scaling.py) · [Saved report](../results/reconstructed/scaling.json)

## What we measure

We ask what a model would need to sustain a flat orbital-speed profile and what that would cost in field energy. The calculations test necessary conditions and small examples. They use no galaxy data.

| Output | Measurement and assumption |
|---|---|
| `radius_static_ratio`, `shell_masses` | Integrate the energy of a translating exterior profile and compare successive shells. The assumed radial falloff determines convergence. |
| `signed_example`, `signed_another_geometry` | Compare common and opposing motion of two sources while varying the observation point. |
| `domain_scales`, `slopes_1d_2d_3d` | Test a trial domain energy and use an infinite-lattice heat kernel to estimate low-frequency response in one, two and three dimensions. |
| `capacity_drive_minimum_quadratic`, `yukawa_first_sites` | Check a reduced energy and sample a discrete screened field under the chosen drive and boundary conditions. |

## What we assume

E203 places the sources at ±1 on the x-axis and reads the field on the y-axis. We chose y² = 5.5 and a common normalization to reproduce +14 and −34. Moving to y = 1 reverses even the common-motion sign. The original probe location is unknown.

Other controls distinguish a dilated Gaussian from a fixed-charge variation, supply a metric coupling for stress, assume positive spectral weights where required and eliminate auxiliary variables in a small linear system.

## How to read the result

Treat the fitted values as a demonstration of sensitivity. An asymptotic slope or a finite shell integral can rule out a proposed scaling under its assumptions. It cannot fix the astrophysical normalization or show that the assumed profile forms dynamically.

## Run and inspect

From the project root run `python3 run.py scaling`.

Experiments using this instrument

[E202](../experiments/DM/E202/README.md) · [E203](../experiments/DM/E203/README.md) · [E204](../experiments/DM/E204/README.md) · [E205](../experiments/DM/E205/README.md) · [E208](../experiments/DM/E208/README.md) · [E209](../experiments/DM/E209/README.md) · [E210](../experiments/DM/E210/README.md) · [E211](../experiments/DM/E211/README.md) · [E212](../experiments/DM/E212/README.md) · [E214](../experiments/DM/E214/README.md) · [E218](../experiments/DM/E218/README.md) · [E222](../experiments/DM/E222/README.md) · [E223](../experiments/DM/E223/README.md) · [E225](../experiments/DM/E225/README.md)

See [selected archived DM controls](replay.md#dm).
