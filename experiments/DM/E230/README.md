# E230 · DM-30 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a static source support a stable nonlinear branch?

## Verdict

Reproduced the six exterior amplitudes, four radial stability signs, four critical masses and two nonlinear equilibria. Both nonlinear solutions lower the energy and have positive radial fluctuation spectra at the tested discretization. The source remains present.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E230/run.py
```

The script runs the shared calculations and selects the checks for E230. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
