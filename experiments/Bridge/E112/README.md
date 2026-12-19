# E112 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the moving-pair calculation reproduce the frozen control?

## Verdict

The frozen trajectory differs by up to 4.94 × 10⁻⁶. Both failed files describe the same trajectory. The equilibrium study finds sensitivity to the starting profile.

**Comparison [REVIEW](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E112/run.py
```

The script runs the shared calculations and selects the checks for E112. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [equilibrium instrument](../../../instruments/equilibrium.py) · [Full suite report](../../../results/followup/diagnostics/equilibrium.json)
- [bridge12 instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/bridge12.json)
- [Open comparisons](../../../results/README.md#open-comparisons)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../archive/bridge/SSV_OPH_Experiment_12/) · [Methods and limits](../../../docs/METHODS.md)
