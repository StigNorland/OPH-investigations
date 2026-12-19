# E220 · DM-20 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does charge concentration imply binding in three dimensions?

## Verdict

The new collision controls track charge balance. The original claim of robust binding remains unsupported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E220/run.py
```

The script runs the shared calculations and selects the checks for E220. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [collisions instrument](../../../instruments/collisions.py) · [Full suite report](../../../results/reconstructed/collisions.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
