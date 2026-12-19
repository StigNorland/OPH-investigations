# E006 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does entropy track geometry across source choices?

## Verdict

The entropy slope depends on the chosen sector weights.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E006/run.py
```

The script runs the shared calculations and selects the checks for E006. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [geometry instrument](../../../instruments/geometry.py) · [Full suite report](../../../results/reconstructed/geometry.json)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
