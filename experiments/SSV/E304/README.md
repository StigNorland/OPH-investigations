# E304 · SSV-G04 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a pinned lattice sustain a scalar profile?

## Verdict

The small pinned grid satisfies the discrete Green function equation.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E304/run.py
```

The script runs the shared calculations and selects the checks for E304. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [structure instrument](../../../instruments/structure.py) · [Full suite report](../../../results/reconstructed/structure.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
