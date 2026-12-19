# E222 · DM-22 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How do spatial stresses enter the source?

## Verdict

The weak-field matter-action variation yields the stated combination of energy density and weighted spatial stresses for the prescribed metric. Its spatial response and absolute-force normalization are inputs. No independent ephemeris analysis.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E222/run.py
```

The script runs the shared calculations and selects the checks for E222. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
