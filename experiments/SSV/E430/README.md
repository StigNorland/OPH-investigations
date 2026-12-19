# E430 · SSV-H30 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a reversible interaction leave a record?

## Verdict

The conservative history replay retains a record of the interaction.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E430/run.py
```

The script runs the shared calculations and selects the checks for E430. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [history instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/history.json)
- [Research record](../../../archive/audit/verification-evidence/history/) · [Methods and limits](../../../docs/METHODS.md)
