# E205 · DM-05 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the exterior field energy supply a growing halo?

## Verdict

Checked the asymptotic obstruction. A finite compact source has exterior field energy density proportional to r⁻⁴, whose integrated exterior mass converges. A Poisson source of that form gives an inverse-square leading acceleration. The six illustrative source comparisons were not rerun.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E205/run.py
```

The script runs the shared calculations and selects the checks for E205. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
