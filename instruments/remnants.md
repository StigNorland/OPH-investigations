# Does the candidate remnant survive a change of window?

[All instruments](README.md) · [Source](remnants.py) · [Saved report](../results/followup/diagnostics/remnants.json)

## What we measure

The original half-box combines opposite charge and escaping radiation. We instead integrate charge Q, energy E and momentum P in windows around each signed concentration. We report √(E² − P²)/|Q| when |Q| exceeds 10⁻¹² and E ≥ |P|. A value below one meets the proposed energy criterion for that window in model units.

## What we assume

We reconstruct the initial packets at ±24 with amplitude 2.1 and half-width 12. They have orthogonal complex phases. We compare inward derivative factors √2 and 1. The periodic line has length 960, with no gravity or damping. A C++17 solver advances the field to time 400.

- Compare spacings 0.2, 0.1, 0.05 and 0.025 with time step 0.2 times the spacing. Halve that step on the finest baseline grid.
- At times 300 through 400, every 25 units, slide a width-12 window across the left half. Find the largest and smallest integrated charges separately. Require even the widest window to fit.
- Keep each center fixed while increasing the half-width from 6 to 12 and 24. Check the opposite charge in the reflected window. Select new centers at the next time.

## How to read the result

Compare `levels`, `half_step` and `alternative_velocity`. Inside each trace inspect both signs and all three radii. The selected center can jump between concentrations, so the sequence does not track one object. The widest-window verdict changes with the time step. Global charge balance alone cannot establish binding.

## Run and inspect

From the project root run `python3 -m instruments.followup remnants`.

Experiments using this instrument

[E219](../experiments/DM/E219/README.md)

See [the evolution kernel](charge_line.md), [the original collision comparison](collisions.md) and [the window plot](../results/followup/collision-readout.png).
