# E209 · DM-09-OPH · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does an agreement offset change the stiffness?

## Verdict

The quadratic stiffness is independent of the offset. The lattice exponents depend on dimension.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E209/run.py
```

The script runs the shared calculations and selects the checks for E209. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
