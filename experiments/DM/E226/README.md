# E226 · DM-26 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Which spectral weights yield a cubic response?

## Verdict

Reproduced all twelve tabulated 64-level spectral slopes. For the assumed weights the cubic exponent requires z = 2d. The particular 64-site boundary-placement comparison remains reported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E226/run.py
```

The script runs the shared calculations and selects the checks for E226. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
