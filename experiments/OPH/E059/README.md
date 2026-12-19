# E059 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can local updates preserve constraints with finite propagation?

## Verdict

Finite local transitions can preserve constraints without instantaneous communication. Naive delayed correction can destabilize constraint violations.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E059/run.py
```

The script runs the shared calculations and selects the checks for E059. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
