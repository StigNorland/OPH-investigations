# E012 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does the pole argument survive a same-state comparison?

## Verdict

The corrected moment identity holds in the same state. Two poles can contribute to the moments.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E012/run.py
```

The script runs the shared calculations and selects the checks for E012. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [geometry instrument](../../../instruments/geometry.py) · [Full suite report](../../../results/reconstructed/geometry.json)
- [Corrections to the early tests](../../../archive/gravity/OPH_Repairs_12_20_22.md)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
