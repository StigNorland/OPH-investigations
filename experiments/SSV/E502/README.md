# E502 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does the field remember which way the source turned?

## Verdict

The sign survives release in the tested preparation. Erasing the field rate removes the effect.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E502/run.py
```

The script runs the shared calculations and selects the checks for E502. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [direction instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/direction.json)
- [Research record](../../../archive/ssv/SSV-Directional-Memory/) · [Methods and limits](../../../docs/METHODS.md)
