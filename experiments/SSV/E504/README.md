# E504 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can field preparation steer a released particle?

## Verdict

The numerical steering and release predictions reproduce. The proposed hardware trial has no recorded measurements.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E504/run.py
```

The script runs the shared calculations and selects the checks for E504. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [steering instrument](../../../instruments/replay.py) · [Full suite report](../../../results/ssv/steering.json)
- [Research record](../../../archive/ssv/SSV-Steering-Experiment/) · [Methods and limits](../../../docs/METHODS.md)
