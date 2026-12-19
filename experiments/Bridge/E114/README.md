# E114 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How long does the response to a turn persist?

## Verdict

The tested 10°, 30° and 60° turns settle on different time scales. Release and internal motion need separate readouts.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E114/run.py
```

The script runs the shared calculations and selects the checks for E114. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [bridge14 instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/bridge14.json)
- [Research record](../../../archive/bridge/SSV_OPH_Experiment_14/) · [Methods and limits](../../../docs/METHODS.md)
