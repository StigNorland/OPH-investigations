# E030 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Is the proposed operator positive on the tested range?

## Verdict

The interval verifier completes under the subdivision and arithmetic assumptions of the positivity note.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E030/run.py
```

The script runs the shared calculations and selects the checks for E030. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [bound instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/bound.json)
- [Research record](../../../archive/gravity/OPH_Investigation_30_Positivity.md) · [Methods and limits](../../../docs/METHODS.md)
