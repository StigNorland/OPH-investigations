# E216 · DM-16 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Can the pole predict moving-source resonance?

## Verdict

The low-frequency pole and the moving-source resonance give k proportional to v² cos²θ in this model. Its coefficient agrees with DM-15. The drag integration and physical normalization were not independently rerun.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E216/run.py
```

The script runs the shared calculations and selects the checks for E216. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Evidence

- [dm instrument](../../../instruments/replay.py) · [Full suite report](../../../results/replay/dm.json)
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
