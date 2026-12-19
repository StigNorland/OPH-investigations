# E043 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does reversing the drive and readout change the response?

## Verdict

Direct kicks resolve the reversed transient indices. The stationary profile is a separate comparison.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E043/run.py
```

The script runs the shared calculations and selects the checks for E043. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [conventions instrument](../../../instruments/conventions.py) · [Full suite report](../../../results/followup/diagnostics/conventions.json)
- [response instrument](../../../instruments/response.py) · [Full suite report](../../../results/reconstructed/response.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
