# E052 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How can we detect information leaving the probe?

## Verdict

Quantum-channel diagnostics distinguish closed unitary probe evolution from source–probe information exchange.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E052/run.py
```

The script runs the shared calculations and selects the checks for E052. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [native instrument](../../../instruments/native.py) · [Full suite report](../../../results/reconstructed/native.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
