# E332 · SSV-G32 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does the recovered screen calculation agree at multiple sizes?

## Verdict

The source-derived replay matches the comparisons at sizes 5, 7 and 9.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E332/run.py
```

The script runs the shared calculations and selects the checks for E332. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [screen instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/screen.json)
- [Research record](../../../archive/audit/verification-evidence/screen32/) · [Methods and limits](../../../docs/METHODS.md)
