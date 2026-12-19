# E215 · DM-15 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

What fixes the low-frequency pole coefficient?

## Verdict

Recomputed the static infrared coefficient and the pole used in DM-17. The kinetic terms and source vertex are inputs. No microscopic derivation of relativistic causality was verified.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E215/run.py
```

The script runs the shared calculations and selects the checks for E215. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
