# E010 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a single geometry describe the signed cube response?

## Verdict

The reduced resolvent reproduces the full calculation. The signed cube has two adjacency eigenvalues and differs from the ordinary cube.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E010/run.py
```

The script runs the shared calculations and selects the checks for E010. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [conventions instrument](../../../instruments/conventions.py) · [Full suite report](../../../results/followup/diagnostics/conventions.json)
- [cube instrument](../../../instruments/cube.py) · [Full suite report](../../../results/reconstructed/cube.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
