# E020 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Does a three-particle packet retain the reported bound-band response?

## Verdict

The two hopping signs recover different historical rows. Finite packet evolution leaves continuum binding open.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E020/run.py
```

The script runs the shared calculations and selects the checks for E020. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [conventions instrument](../../../instruments/conventions.py) · [Full suite report](../../../results/followup/diagnostics/conventions.json)
- [audit instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/audit.json)
- [packet instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/packet.json)
- [mirror instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/mirror.json)
- [Corrections to the early tests](../../../archive/gravity/OPH_Repairs_12_20_22.md)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- [Research record](../../../archive/gravity/OPH_Gravity_Experiments_and_Results.md) · [Methods and limits](../../../docs/METHODS.md)
