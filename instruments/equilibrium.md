# Can rounding or preparation explain a discrepancy?

[All instruments](README.md) · [Source](equilibrium.py) · [Saved report](../results/followup/diagnostics/equilibrium.json)

## What we measure

**E101.** Calculate the curvature of a Gaussian averaged over a cosine in two ways, by direct integration and by analytic differentiation of the convolution. Compare the results at the printed wave number. Then find the interval of wave numbers that could round to both printed quantities.

**E112.** Start the stationary equations from the archived package profile and from a hyperbolic secant. Measure orbital and field residuals, normalization, radius, energy and lattice mass. Check the mass independently from energy and momentum at decreasing velocities. Evolve the orbital with the field frozen and compare complete traces.

## What we assume

- Printed values are rounded to their displayed precision. We examine 6π/100 as a possible underlying value after observing the E101 discrepancy.
- The equilibrium is even and normalized. The Newton solves use a box of length 256 and spacing 0.25, then length 320 and spacing 0.2. This changes box size and resolution together.
- For frozen evolution we compare the time-stepping solver with direct spectral evolution. Varying both the initial profile and the step size separates preparation sensitivity from integration error.

## How to read the result

`E101.common_interval` establishes that rounding could matter. It cannot recover the original input. Compare `profiles`, `extrapolated_mass` and `frozen` separately. Near-identical equilibrium energies can precede different time traces. The baseline still records one failed comparison for E101 and two for E112.

## Run and inspect

From the project root run `python3 -m instruments.followup equilibrium`.

Experiments using this instrument

[E101](../experiments/Bridge/E101/README.md) · [E112](../experiments/Bridge/E112/README.md)

See [the original bridge calculations](bridge.md) and [the frozen replay](replay.md#bridge12).
