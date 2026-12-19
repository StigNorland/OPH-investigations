# E071A · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does switching change the effective speed?

## Verdict

Static paths give the harmonic speed. Fast switching approaches the averaged speed in this realization.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E071A/run.py
```

The script runs the shared calculations and selects the checks for E071A. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [telegraph instrument](../../../instruments/telegraph.py) · [Full suite report](../../../results/followup/diagnostics/telegraph.json)
- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
