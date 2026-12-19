# E115 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a boundary support an inverse-square response?

## Verdict

In the continuum half-space, a point source gives a 1/r boundary potential and an inverse-square gradient. The rerun checks eight finite-slab stiffness values. Depth and coupling are model inputs. The response of clocks remains open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E115/run.py
```

The script runs the shared calculations and selects the checks for E115. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [December OPH audit](../../../docs/OPH-AUDIT.md)
- [slab instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/slab.json)
- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/bridge/SSV_OPH_Experiment_15.md) · [Methods and limits](../../../docs/METHODS.md)
