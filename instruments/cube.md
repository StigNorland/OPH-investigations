# How much of the response survives projection?

[All instruments](README.md) · [Source](cube.py) · [Saved report](../results/reconstructed/cube.json)

## What we measure

Can a signal be propagated using only the response visible at the eight sites? We compare direct propagation with two successive half-steps with a projection onto the visible subspace at the midpoint. A nonzero difference means that information left the subspace and affected the later readout.

- **Stationary probe.** We add a particle to the reference state. We eliminate the complementary states by a Schur complement, measure the first two response coefficients and check the reduced inverse against a full solve.
- **Localized excitation.** We add a down spin at vertex 0 and measure energy spread, early neighbor occupation and the response of each spin channel. We combine particle addition and conjugated removal amplitudes.
- **Memory.** We measure the midpoint composition error with the Frobenius norm. We also propagate the omitted component from model time 1 to 2 using 16, 32 and 64 fourth-order Runge–Kutta steps. The free case checks the effect of switching off the interaction.

## What we assume

The three bits of a vertex label give its cube coordinates. Flipping a bit picks up the parity of the lower bits. This gives signed adjacency A with A² = 3I, hopping A/16 and on-site interaction U = 1. Four up spins fill the negative band. We reconstructed these conventions from surviving data.

## How to read the result

Start with `ground` and `source`, then compare `up` and `down`. For E017 we infer a launch at vertex 1 at time 1 and report both delays 2 and 4. The spreading statistic uses intensity-weighted root-mean-square Hamming distance per delay. The coherent intensities need not sum to one. This finite-cube statistic cannot establish a universal propagation speed.

## Run and inspect

From the project root run `python3 run.py cube`.

Experiments using this instrument

[E009](../experiments/OPH/E009/README.md) · [E010](../experiments/OPH/E010/README.md) · [E013](../experiments/OPH/E013/README.md) · [E014](../experiments/OPH/E014/README.md) · [E015](../experiments/OPH/E015/README.md) · [E016](../experiments/OPH/E016/README.md) · [E017](../experiments/OPH/E017/README.md)

See [conventions](conventions.md) for the effect of removing the hopping signs.
