# E218 · DM-18 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a static profile resist collapse?

## Verdict

The uncharged positive energy falls under contraction. A conserved charge adds a competing term that changes this argument.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E218/run.py
```

The script runs the shared calculations and selects the checks for E218. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
