# E503 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can equal energy produce different apparent inertia?

## Verdict

At the tested coupling of 4 the apparent inertia rises by about 11.45% despite matched energy.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E503/run.py
```

The script runs the shared calculations and selects the checks for E503. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [field instrument](../../../instruments/replay.py) · [Full suite report](../../../results/field/field.json)
- This experiment also requires g++ with C++17 support.
- [Research record](../../../archive/ssv/SSV-Field-Inertia/) · [Methods and limits](../../../docs/METHODS.md)
