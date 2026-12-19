# E042 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a spin excitation stay local?

## Verdict

The protected state retains large local contrast and much smaller contrast at the opposite corner.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E042/run.py
```

The script runs the shared calculations and selects the checks for E042. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [conventions instrument](../../../instruments/conventions.py) · [Full suite report](../../../results/followup/diagnostics/conventions.json)
- [response instrument](../../../instruments/response.py) · [Full suite report](../../../results/reconstructed/response.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
