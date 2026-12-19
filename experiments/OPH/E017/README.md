# E017 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a localized excitation affect packet spreading?

## Verdict

The intensities change. The reported neighbor values fit delay 4, while delay 2 misses them.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E017/run.py
```

The script runs the shared calculations and selects the checks for E017. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [cube instrument](../../../instruments/cube.py) · [Full suite report](../../../results/reconstructed/cube.json)
- [Corrections to the early tests](../../../archive/gravity/OPH_Repairs_12_20_22.md)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
