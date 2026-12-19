# E074 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

What can strict local repair actually change?

## Verdict

The generator preserves load, squares, doubles and class. Adjacency can still distinguish configurations.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E074/run.py
```

The script runs the shared calculations and selects the checks for E074. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [native instrument](../../../instruments/native.py) · [Full suite report](../../../results/reconstructed/native.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
