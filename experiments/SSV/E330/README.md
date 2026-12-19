# E330 · SSV-G30 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

What equilibrium energy does the Gaussian source produce?

## Verdict

The normalized source on the 128³ grid gives about −0.001915519 in model units.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E330/run.py
```

The script runs the shared calculations and selects the checks for E330. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [structure instrument](../../../instruments/structure.py) · [Full suite report](../../../results/reconstructed/structure.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
