# E073 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the prepared clock evolve independently of load?

## Verdict

The selected clock subspace retains energies 32 and 33 across the nine loads.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E073/run.py
```

The script runs the shared calculations and selects the checks for E073. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [native instrument](../../../instruments/native.py) · [Full suite report](../../../results/reconstructed/native.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
