# E305 · SSV-G05 · Screen-State View

[SSV index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How many transverse traceless modes can propagate?

## Verdict

The continuum count gives two polarizations. Centered lattice differences introduce another zero.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/SSV/E305/run.py
```

The script runs the shared calculations and selects the checks for E305. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [structure instrument](../../../instruments/structure.py) · [Full suite report](../../../results/reconstructed/structure.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
