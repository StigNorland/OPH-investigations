# Which screen configurations are stable?

[All instruments](README.md) · [Source](structure.py) · [Saved report](../results/reconstructed/structure.json)

## What we measure

We separate three questions. Can a configuration persist? Does a small disturbance lower its energy? Can a localized disturbance travel to the next cell? The last question requires a time evolution even when the first two can be tested statically.

| Test | Measurement | Assumptions |
|---|---|---|
| Pulse and equilibrium | Count switched sites, check local energy balance and measure static response | A chosen pulse on 41 sites and a separate pinned 3³ scalar grid |
| Walls and winding | Check kink motion, wall stress, the energy-minimizing trial radius and winding | A prescribed wall, a restricted soliton shape and a six-site ring |
| Simplex and five cells | Count soft and unstable directions from the energy Hessian, then test transfer after a kick | An isolated simplex at κ = 1 and five coupled cells at κ = 0.4 using the archived DM32 routines |
| Smooth screen | Measure equilibrium elastic energy and test a uniform change of scale | A normalized Gaussian of width 1.25 on a 128³ Fourier grid with the constant mode removed |
| Tensor comparison | Count modes and inspect a lattice zero and double-curl dispersion | Chosen difference operators and a comparison with three vector fields |

## How to read the result

The five-cell stability calculation includes 75 tangent directions. The subsequent motion in `restricted_impulses` keeps only one tetrahedral angle per cell. Opposite kicks ±v on adjacent cells inject 4v². The last column is the fraction of the final 200 samples dominated by the right neighbor.

Compare the competing minima before interpreting persistence. Local stability permits a lower-energy phase elsewhere. The restricted trajectory leaves unrestricted mobility open, just as a six-site winding check leaves three-dimensional stability open.

## Run and inspect

From the project root run `python3 run.py structure`.

Experiments using this instrument

[E302](../experiments/SSV/E302/README.md) · [E304](../experiments/SSV/E304/README.md) · [E305](../experiments/SSV/E305/README.md) · [E306](../experiments/SSV/E306/README.md) · [E307](../experiments/SSV/E307/README.md) · [E311](../experiments/SSV/E311/README.md) · [E312](../experiments/SSV/E312/README.md) · [E313](../experiments/SSV/E313/README.md) · [E314](../experiments/SSV/E314/README.md) · [E315](../experiments/SSV/E315/README.md) · [E316](../experiments/SSV/E316/README.md) · [E317](../experiments/SSV/E317/README.md) · [E330](../experiments/SSV/E330/README.md) · [E331](../experiments/SSV/E331/README.md) · [E335](../experiments/SSV/E335/README.md) · [E336](../experiments/SSV/E336/README.md) · [E337](../experiments/SSV/E337/README.md)

See [the screen replay](replay.md#screen) for E332 and [waves](waves.md) for related tensor constraints.
