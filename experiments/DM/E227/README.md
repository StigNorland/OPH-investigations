# E227 · DM-27 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How does contact stiffness scale with chain length?

## Verdict

Reproduced all twelve ordinary contact stiffnesses. The series-mismatch result W = 1/N follows from equal sharing at the constrained minimum. Spontaneous selection of the extensive constraint remains open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E227/run.py
```

The script runs the shared calculations and selects the checks for E227. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
