# E039 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can agreement sustain a quadrupole?

## Verdict

Both tested quadrupoles decay by a factor of 0.9 per step.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E039/run.py
```

The script runs the shared calculations and selects the checks for E039. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [response instrument](../../../instruments/response.py) · [Full suite report](../../../results/reconstructed/response.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
