# E113 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a fixed delay explain the force after steering?

## Verdict

Earlier steering changes the subsequent force. A single delay misses this history dependence.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E113/run.py
```

The script runs the shared calculations and selects the checks for E113. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [bridge13 instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/bridge13.json)
- [Research record](../../../archive/bridge/SSV_OPH_Experiment_13/) · [Methods and limits](../../../docs/METHODS.md)
