# How does a third fermion change a pair?

[All instruments](README.md) · [Source](fermions.py) · [Saved report](../results/reconstructed/fermions.json)

## What we measure

The radial test enlarges an open box around a local defect. We choose side lengths 3, 5 and 7 and apply a staggered radial field of strength 64 away from the origin. The columns in `radial_columns` identify the central weight, gap, energy shifts, escaped weight at time 2 and phase at time 4. Stability across boxes checks sensitivity to the boundary.

On the periodic lattice we move the spectator between two positions and compare the pair transition. Integer arithmetic isolates the sixth-order coefficient. Repeating the propagation with the opposite Weyl hopping sign tests whether the measured phase depends on orientation.

## What we assume

- Two internal states on each of 27 sites give 24,804 antisymmetric triples. Contact means two fermions share one site. The third cannot occupy an already filled mode.
- The propagation comparison keeps source and receiver coordinates fixed and uses hopping ±iσⱼ/2. The interacting example uses coupling 1.14226676.
- For the reduced solve we select zero total momentum, leaving 52 contact vectors. We choose a complex spectral point 0.5 + 0.6i away from the real spectrum and a test vector drawn with seed 21.

## How to read the result

`relative_contact_error` compares a direct solve with a solve through the contact vectors. The Gram check measures the change in Fourier overlaps when the spectator cannot coincide with the pair. `conditional_lower` evaluates a supplied finite-spacing estimate. Neither the single solve nor the estimate controls the full continuum limit.

## Run and inspect

From the project root run `python3 run.py fermions`.

Experiments using this instrument

[E018](../experiments/OPH/E018/README.md) · [E019](../experiments/OPH/E019/README.md) · [E021](../experiments/OPH/E021/README.md) · [E022](../experiments/OPH/E022/README.md)

Compare [the reflection check](conventions.md) and [threshold integrals](continuum.md).
