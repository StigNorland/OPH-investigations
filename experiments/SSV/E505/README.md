# E505 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does changing direction require a universal write cost?

## Verdict

Reversing a preloaded excitation can change the turn with zero net work. The ideal clock calculation is separate from the field model.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E505/run.py
```

The script runs the shared calculations and selects the checks for E505. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [write instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/write.json)
- [Research record](../../../archive/ssv/SSV-Write-Energy/) · [Methods and limits](../../../docs/METHODS.md)
