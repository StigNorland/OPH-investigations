# E022 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can exchange be bounded after antisymmetrization?

## Verdict

The Gram calculation gives a conditional finite-spacing bound. The full microscopic identification remains open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E022/run.py
```

The script runs the shared calculations and selects the checks for E022. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [fermions instrument](../../../instruments/fermions.py) · [Full suite report](../../../results/reconstructed/fermions.json)
- [audit instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/audit.json)
- [Corrections to the early tests](../../../archive/gravity/OPH_Repairs_12_20_22.md)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
