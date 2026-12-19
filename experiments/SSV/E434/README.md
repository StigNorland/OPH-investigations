# E434 · SSV-H34 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can scattering export a record while remaining reversible?

## Verdict

The scattering and shape controls show outward records in the reversible model.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E434/run.py
```

The script runs the shared calculations and selects the checks for E434. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [history instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/history.json)
- [Research record](../../../archive/audit/verification-evidence/history/) · [Methods and limits](../../../docs/METHODS.md)
