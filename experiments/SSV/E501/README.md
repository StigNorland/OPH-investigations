# E501 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How large is the field correction in circular motion?

## Verdict

The reported ratios approach unity from about 1.00248 at radius 2 to 1.0004 at radius 4.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E501/run.py
```

The script runs the shared calculations and selects the checks for E501. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [circular instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/circular.json)
- [Research record](../../../archive/ssv/SSV-Circular-Motion/) · [Methods and limits](../../../docs/METHODS.md)
