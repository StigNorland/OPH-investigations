# E058 · Observer Patch Holography

[OPH index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can entropy stationarity remove the extra scalar?

## Verdict

The [rank check](../../../instruments/waves.py) starts with six symmetric tensor components. Transversality leaves three. Imposing the vacuum curvature constraint leaves two. The experiment assumes that constraint. It does not derive entropy stationarity or test a matter source.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/OPH/E058/run.py
```

The script runs the shared calculations and selects the checks for E058. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [December OPH audit](../../../docs/OPH-AUDIT.md)
- [waves instrument](../../../instruments/waves.py) · [Full suite report](../../../results/reconstructed/waves.json)
- [Research record](../../../docs/RECOVERY.md) · [Methods and limits](../../../docs/METHODS.md)
