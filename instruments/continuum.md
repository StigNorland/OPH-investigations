# What happens near the three-particle threshold?

[All instruments](README.md) · [Source](continuum.py) · [Saved report](../results/reconstructed/continuum.json)

## What we measure

We ask which low-energy channels remain close to interaction threshold as the lattice spacing decreases. We then ask whether a specific incoming packet still has a finite response as its energy approaches the threshold.

1. Use symmetry among the eight momentum valleys to tabulate threshold offsets. Evaluate the lattice integral `W0` and the critical contact strength. Track the seven detuned channels separately.
2. Keep a small periodic box as a control. A discrete zero mode can dominate when the regulator becomes small at fixed volume.
3. Integrate angular components and radial matrix elements. Vary the momentum cutoff and the order of piecewise Gauss–Legendre quadrature. Follow a Gaussian packet toward the edge and estimate the coefficient of the square-root correction.

## What we assume

The valley reduction uses permutations and reflections of the lattice axes. The E027 example fixes a 4³ box, spacing 1/16384, γ = 1 and an odd-valley spectator. Excluding pairs containing that spectator gives weight 1/32. The radial calculation supplies the projected kernel and packet shape.

## How to read the result

Compare `threshold_detuning` and `detuned_inverse` for the diagonal terms. Compare `fixed_packet` with `limit_M_b_C` for the endpoint. A finite response to one packet can coexist with a divergent operator norm. The diagonal calculation leaves off-diagonal mixing and convergence of the full reduced operator open.

## Run and inspect

From the project root run `python3 run.py continuum`.

Experiments using this instrument

[E023](../experiments/OPH/E023/README.md) · [E024](../experiments/OPH/E024/README.md) · [E025](../experiments/OPH/E025/README.md) · [E026](../experiments/OPH/E026/README.md) · [E027](../experiments/OPH/E027/README.md) · [E028](../experiments/OPH/E028/README.md) · [E029](../experiments/OPH/E029/README.md) · [E031](../experiments/OPH/E031/README.md) · [E032](../experiments/OPH/E032/README.md) · [E033](../experiments/OPH/E033/README.md)

The separate [interval check](replay.md#bound) runs the surviving E030 verifier.
