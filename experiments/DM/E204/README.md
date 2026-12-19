# E204 · DM-04 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Which radial stiffness would give flat circular speeds?

## Verdict

Checked the required radial stiffness in the spherical exterior. With g = GM/(μr²), flat circular speed requires μ proportional to 1/r. The relaxation model’s detailed perturbative response remains source-reported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E204/run.py
```

The script runs the shared calculations and selects the checks for E204. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
