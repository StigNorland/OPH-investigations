# E111 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a common scalar potential imply equal acceleration?

## Verdict

The gradient produces differential acceleration. Hopping changes also affect the clocks differently.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E111/run.py
```

The script runs the shared calculations and selects the checks for E111. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [bridge instrument](../../../instruments/bridge.py) · [Full suite report](../../../results/reconstructed/bridge.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
