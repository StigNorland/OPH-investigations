# E229 · DM-29 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Is the binary tide unstable for other trial profiles?

## Verdict

The eigenvalue degeneracy of a spherical tide gives χ = 0. A different variational trial family independently confirms instability at all three quoted binary parameter choices. These trials do not reproduce the author’s precise trial quotients.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E229/run.py
```

The script runs the shared calculations and selects the checks for E229. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
