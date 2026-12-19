# How to run the independent checks

[All instruments](README.md) · [Source](followup.py)

## What this launcher does

The launcher selects four sets of follow-up calculations and passes them to the project runner. It records which checks succeeded and where the fresh results were written. Each instrument below defines its own observable.

| Instrument | What changes | What stays fixed |
|---|---|---|
| [equilibrium](equilibrium.md) | Rounding, initial profile, grid and time step | Reported E101 values and E112 frozen trace |
| [conventions](conventions.md) | Link signs, coordinate reflection and probe order | Explicit state preparation for each comparison |
| [telegraph](telegraph.md) | Evaluate the probability law directly instead of sampling it | Independent patches and symmetric switching |
| [remnants](remnants.md) | Spatial resolution, time step, initial derivative and readout width | The rule for locating each charge sign |

## What we assume

These are diagnostic comparisons with previously recorded runs. A successful diagnosis can reproduce a discrepancy. For example, one equilibrium check requires that the original E101 value still misses its target. The baseline remains available for comparison.

## Run and inspect

From the project root, use any one of these commands. Running all four requires g++ with C++17 for the charge solver.

```sh
python3 -m instruments.followup --list
python3 -m instruments.followup equilibrium
python3 -m instruments.followup all
```

Open the fresh directory printed by the runner. Each suite has its own JSON report. The accompanying environment record identifies the sources and dependencies. Compare with the [saved diagnostics](../results/followup/diagnostics/README.md) and [interpretation of the results](../docs/FOLLOWUP.md).
