# E231 · DM-31 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How does thin-wall collapse time scale with radius?

## Verdict

Recalculated the equal-energy thin-wall collapse time per radius, 1.311029 in units with propagation speed one. The six quoted finite-domain collapse times and numerical energy errors remain reported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E231/run.py
```

The script runs the shared calculations and selects the checks for E231. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
