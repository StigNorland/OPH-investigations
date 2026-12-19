# E203 · DM-03 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the nonlinear response change sign with source geometry?

## Verdict

The example admits a signed correction under the chosen nonlinear law. The original six configurations remain unverified.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E203/run.py
```

The script runs the shared calculations and selects the checks for E203. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
