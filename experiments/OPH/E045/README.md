# E045 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can tensor waves preserve the constraints?

## Verdict

Compatible evolution preserves the tensor constraints. The generic update can violate them.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E045/run.py
```

The script runs the shared calculations and selects the checks for E045. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
