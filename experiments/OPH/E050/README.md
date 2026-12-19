# E050 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does coherent transport relax like classical averaging?

## Verdict

The quadrupole comparison distinguishes coherent evolution from dissipative decay.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E050/run.py
```

The script runs the shared calculations and selects the checks for E050. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [native instrument](../../../instruments/native.py) · [Full suite report](../../../results/reconstructed/native.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
