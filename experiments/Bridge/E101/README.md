# E101 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How much inertia does a Gaussian deformation carry?

## Verdict

The static mass is about 0.05311. At the printed wave number the restoring coefficient is 0.017565263, just outside tolerance. Rounding could explain the discrepancy.

**Comparison [REVIEW](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E101/run.py
```

The script runs the shared calculations and selects the checks for E101. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [equilibrium instrument](../../../instruments/equilibrium.py) · [Full suite report](../../../results/followup/diagnostics/equilibrium.json)
- [bridge instrument](../../../instruments/bridge.py) · [Full suite report](../../../results/reconstructed/bridge.json)
- [Open comparisons](../../../results/README.md#open-comparisons)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
