# E107 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the same temporal bounds be used for both cubes?

## Verdict

The historical bounds require unsigned hopping. The signed spectrum gives bounds near 1.476 and 1.583.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E107/run.py
```

The script runs the shared calculations and selects the checks for E107. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [conventions instrument](../../../instruments/conventions.py) · [Full suite report](../../../results/followup/diagnostics/conventions.json)
- [bridge instrument](../../../instruments/bridge.py) · [Full suite report](../../../results/reconstructed/bridge.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
