# E109 · Time, inertia and the OPH–SSV bridge

[Bridge index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a bound pair retain a coherent response with increasing length?

## Verdict

The finite chains recover the pair dispersion and contact residue.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/Bridge/E109/run.py
```

The script runs the shared calculations and selects the checks for E109. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [bridge instrument](../../../instruments/bridge.py) · [Full suite report](../../../results/reconstructed/bridge.json)
- [Research record](../../../docs/INVENTORY.md) · [Methods and limits](../../../docs/METHODS.md)
