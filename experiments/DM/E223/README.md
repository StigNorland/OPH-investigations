# E223 · DM-23 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can positive linear exchange produce the required enhancement?

## Verdict

The sign and monotonicity restrictions obstruct the target scaling for direct positive linear couplings.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E223/run.py
```

The script runs the shared calculations and selects the checks for E223. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
