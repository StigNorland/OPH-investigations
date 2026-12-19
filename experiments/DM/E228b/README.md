# E228b · DM-28b · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Which offsets survive on the icosahedron?

## Verdict

Rebuilt the icosahedral graph and its twenty oriented faces. Spectrum, cycle rank, harmonic rank, one-edge residual energy and support reproduce. Stochastic event counts were not rerun.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E228b/run.py
```

The script runs the shared calculations and selects the checks for E228b. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
