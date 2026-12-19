# E036 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can light and screen exchange energy consistently?

## Verdict

The reciprocal coupling conserves total energy within the numerical tolerance.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E036/run.py
```

The script runs the shared calculations and selects the checks for E036. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [response instrument](../../../instruments/response.py) · [Full suite report](../../../results/reconstructed/response.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
