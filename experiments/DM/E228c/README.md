# E228c · DM-28c · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How quickly does the antipodal chain soften?

## Verdict

Reproduced all five quoted antipodal 1D Bloch-band values. The largest systems exhibit ordinary inverse-length-squared softening. Other federations and schedule-dependent event counts remain reported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E228c/run.py
```

The script runs the shared calculations and selects the checks for E228c. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
