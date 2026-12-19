# E201 · DM-01 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can translation alone explain an enhanced radial field?

## Verdict

Recalculated all five transverse distortions of the translating scalar point-source field. At 600 km/s the enhancement is 0.00020028%. Its radial dependence stays inverse-square.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E201/run.py
```

The script runs the shared calculations and selects the checks for E201. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
