# E221 · DM-21 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a gravity-assisted collision isolate intrinsic binding?

## Verdict

Matching the initial density controls one ambiguity. Robust resolution-independent binding remains open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E221/run.py
```

The script runs the shared calculations and selects the checks for E221. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [collisions instrument](../../../instruments/collisions.py) · [Full suite report](../../../results/reconstructed/collisions.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
