# E079 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can a stationary excitation slow an exterior clock?

## Verdict

The nodal clock keeps its free rate in the [November two-constituent model](../../../archive/audit/oph-stationary-field-replay/protocol.md). Allowing contact disturbs the source. This result applies to one extended clock and an excitation of unknown gravitational mass. The December reference law, Unison Spindle, needs its own test.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E079/run.py
```

The script runs the shared calculations and selects the checks for E079. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [December OPH audit](../../../docs/OPH-AUDIT.md)
- [clock instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/clock.json)
- [Research record](../../../archive/audit/oph-stationary-field.md) · [Methods and limits](../../../docs/METHODS.md)
