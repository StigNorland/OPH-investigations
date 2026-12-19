# E073b · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does one reported contrast identify a matching?

## Verdict

Twenty matching pairs round to 47.39% total variation. The original pair remains ambiguous.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E073b/run.py
```

The script runs the shared calculations and selects the checks for E073b. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [native instrument](../../../instruments/native.py) · [Full suite report](../../../results/reconstructed/native.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
