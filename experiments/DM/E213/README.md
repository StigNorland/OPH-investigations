# E213 · DM-13 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does the direction of a probe change the inferred stiffness?

## Verdict

Reproduced all twelve displayed stiffness ratios using independent quadrature for absolute, longitudinal and transverse probes. The transverse coupling explicitly senses relative row shifts.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E213/run.py
```

The script runs the shared calculations and selects the checks for E213. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
