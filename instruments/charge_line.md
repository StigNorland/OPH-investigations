# How the collision field advances

[All instruments](README.md) · [Source](charge_line.cpp) · [Saved report](../results/followup/diagnostics/remnants.json)

## What the kernel produces

The compiled program advances a complex field χ on a line. It writes snapshots of the current and preceding time levels. The [Python driver](remnants.md) reconstructs velocity, chooses the observation windows and computes charge, momentum and energy. The kernel makes no decision about binding.

## What we assume

The acceleration is the centered spatial second difference of χ minus (1 − |χ|²)²χ. Both ends wrap around. There is no gravitational potential or absorbing boundary. The time update adds the acceleration times Δt² to twice the current field minus the preceding field.

| Input | Meaning |
|---|---|
| `n` | Number of sites, at least four. Spacing is 960/n. |
| `steps` | Positive number of updates. Time step is 400/steps. The program requires Δt/Δx < 1. |
| `stride` | Positive number of updates between snapshots. It must divide the step count. |
| Standard input | Four arrays of n native doubles in order, current real, current imaginary, preceding real, preceding imaginary. |

## How to read the result

Each snapshot uses the same four-array layout as the input. The first appears after one stride. The driver creates the preceding time level from the initial field, velocity and acceleration. It also checks the first coarse snapshot at time 25 against a Python evolution.

The step-size guard cannot establish convergence for the nonlinear solution. Compare the driver's spatial refinements and half-step test. Run through the driver so the solver receives the expected binary data and the report records the compiler and source hash.

## Run and inspect

From the project root run `python3 -m instruments.followup remnants`.

Experiments using this instrument

[E219](../experiments/DM/E219/README.md)
