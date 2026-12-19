# Do strain, clocks and inertia change together?

[All instruments](README.md) · [Source](bridge.py) · [Saved report](../results/reconstructed/bridge.json)

## What we measure

We change the background or coupling and ask which observables change in step. These dimensionless models use different definitions of mass and time.

- **Deformation.** Solve for a static field driven by a normalized Gaussian. Measure its mass integral, energy and restoring coefficient. Compare each nonlinear case with its own unstrained baseline.
- **Clocks and light.** Compare oscillator periods and two local clocks. Compare the assumed lapse and radial light speed with the isotropic Schwarzschild expressions. On the same agreement graph, contrast first-order relaxation with second-order oscillation.
- **Particle response.** Check cube bounds and a two-component pole model. For a Hubbard pair measure the bound energy, contact weight, group speed and inverse curvature of the band near zero momentum. Compare a common scalar potential with a change in hopping.

## What we assume

The Gaussian width is 0.8 and the perturbation vanishes at ±32. We add uniform strain inside the stress law. The bending coefficient is 0.2 + 1.5κ². The exponential lapse is a trial law. The one-dimensional pair has a contact interaction, baseline hopping 1/16 and fixed total momentum on 8, 16, 32 or 64 sites.

## How to read the result

E101 at the printed wave number 0.1885 gives 0.017565263, just outside rounding to 0.01756. Trying 6π/100 after seeing the discrepancy tests sensitivity. The original comparison still fails. E107 uses ordinary cube eigenvalues in its historical substitution. Its coefficients require a separate signed-cube check. A common scalar shift per particle alone does not establish universal acceleration.

## Run and inspect

From the project root run `python3 run.py bridge`.

Experiments using this instrument

[E101](../experiments/Bridge/E101/README.md) · [E102](../experiments/Bridge/E102/README.md) · [E103](../experiments/Bridge/E103/README.md) · [E104](../experiments/Bridge/E104/README.md) · [E105](../experiments/Bridge/E105/README.md) · [E106](../experiments/Bridge/E106/README.md) · [E107](../experiments/Bridge/E107/README.md) · [E108](../experiments/Bridge/E108/README.md) · [E109](../experiments/Bridge/E109/README.md) · [E110](../experiments/Bridge/E110/README.md) · [E111](../experiments/Bridge/E111/README.md)

See [precision and equilibrium](equilibrium.md), [cube conventions](conventions.md) and [later bridge replays](replay.md#bridge12).
