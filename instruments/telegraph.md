# How much timing noise should switching produce?

[All instruments](README.md) · [Source](telegraph.py) · [Saved report](../results/followup/diagnostics/telegraph.json)

## What we measure

For a signal crossing a unit patch we calculate the first four moments of travel time without drawing random samples. For 32 successive patches we calculate arrival-time spread and phase coherence. We compare those predictions with earlier simulation estimates.

## What we assume

Each patch starts at either speed √(1 ± δ) with equal probability. We use δ = 0.3 for the vector channel and 0.6 for the tensor channel. Switching is symmetric with a constant rate per unit time. Slower travel gives a switch more time to occur, so the generator per unit distance divides each row by its speed.

A matrix exponential gives the moments. Independence lets us add variances and multiply characteristic functions across patches. The sampling-error estimates use 512 crossings and 160 blocks. Comparing historical variances assumes an unbiased estimator. The original generator and estimator are unknown.

## How to read the result

- `speed_limit` is the reciprocal of mean crossing time. Frozen patches give the harmonic mean speed. Fast switching tends to the arithmetic mean.
- `block_sd` measures travel-time scatter. `coherence` measures squared phase alignment at four frequencies. `standardized_differences` expresses deviations in estimated standard errors.
- `resonance` is a separate deterministic oscillator. We alternate two frequencies for equal half-periods and measure growth over one period. A multiplier of magnitude above one indicates instability even when the product of both multipliers is one.

The calculation tests the chosen switching process. It cannot establish a shared speed for arbitrary screen dynamics.

## Run and inspect

From the project root run `python3 -m instruments.followup telegraph`.

Experiments using this instrument

[E071A](../experiments/OPH/E071A/README.md) · [E071B](../experiments/OPH/E071B/README.md) · [E071C](../experiments/OPH/E071C/README.md)

See [waves](waves.md) for the sampled reconstruction.
