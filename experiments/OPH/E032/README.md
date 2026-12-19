# E032 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does the physical packet survive the change of basis?

## Verdict

The state counts and interacting, cross and free matrix elements agree with the packet table.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E032/run.py
```

The script runs the shared calculations and selects the checks for E032. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [continuum instrument](../../../instruments/continuum.py) · [Full suite report](../../../results/reconstructed/continuum.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
