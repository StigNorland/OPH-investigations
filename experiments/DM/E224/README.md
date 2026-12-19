# E224 · DM-24 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a smooth density trigger survive granularity?

## Verdict

Reproduced the strong-sphere threshold and four Plummer critical sizes. The trace trigger is zero in Newtonian vacuum. Smooth-source success does not remove the granular-source failure.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E224/run.py
```

The script runs the shared calculations and selects the checks for E224. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
