# E202 · DM-02 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

How does motion change the energy outside the source?

## Verdict

Analytically checked the exterior energy ratio. Angular averaging of the squared translation derivative introduces 1/3. Its radial integral has the same 1/R dependence as the static exterior energy, leaving v²/(3c²).

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E202/run.py
```

The script runs the shared calculations and selects the checks for E202. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [scaling instrument](../../../instruments/scaling.py) · [Full suite report](../../../results/reconstructed/scaling.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
