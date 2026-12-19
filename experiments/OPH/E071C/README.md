# E071C · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a fluctuating medium destabilize waves?

## Verdict

The period map has an unstable band alongside stable reference points.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E071C/run.py
```

The script runs the shared calculations and selects the checks for E071C. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [telegraph instrument](../../../instruments/telegraph.py) · [Full suite report](../../../results/followup/diagnostics/telegraph.json)
- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
