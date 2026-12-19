# E217 · DM-17 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How quickly can the proposed response develop?

## Verdict

Reproduced the seven listed phase velocities and inverse-frequency times with the supplied 112.28 kpc scale. The original driven transients and astrophysical displacement history remain reported.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E217/run.py
```

The script runs the shared calculations and selects the checks for E217. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
