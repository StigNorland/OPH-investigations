# E040 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a stationary source sustain another field?

## Verdict

The pinned system supports a static second profile proportional to the chosen coupling.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E040/run.py
```

The script runs the shared calculations and selects the checks for E040. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [response instrument](../../../instruments/response.py) · [Full suite report](../../../results/reconstructed/response.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
