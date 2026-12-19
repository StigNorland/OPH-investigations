# E232 · DM-32 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can adjacent defects bind and soften a local mode?

## Verdict

On the nine-cell ring the first positive curvature falls by a factor of 7.52 for adjacent defects. The coupling of this mode to gravity remains open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E232/run.py
```

The script runs the shared calculations and selects the checks for E232. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/oph-dm32-bond-probe/) · [Methods and limits](../../../docs/METHODS.md)
