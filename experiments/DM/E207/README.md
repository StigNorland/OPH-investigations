# E207 · DM-07 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a long chain realize the target stiffness?

## Verdict

Reproduced the long-chain stiffness with independent recurrence elimination. Free and pinned finite-size curves and the dynamical claims were not separately reproduced.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E207/run.py
```

The script runs the shared calculations and selects the checks for E207. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
