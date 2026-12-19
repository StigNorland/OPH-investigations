# E067 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can averaging orientations suppress anisotropy?

## Verdict

Orientation averaging can eliminate sixth-order anisotropy but does not guarantee universal speed or demonstrate native physical homogenization.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E067/run.py
```

The script runs the shared calculations and selects the checks for E067. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
