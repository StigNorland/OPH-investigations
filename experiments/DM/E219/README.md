# E219 · DM-19 · Dark matter

[DM index](../README.md) · [All experiments](../../README.md) · [Setup](../../../README.md#run-the-instruments)

## Why we ran it

Do opposite charges leave a bound remnant in one dimension?

## Verdict

The measured local charge depends on preparation, resolution and observation window. These alternative runs do not settle permanent binding.

**Comparison [OK](results.json)** · [Saved checks and available measurements](results.json)

## Rerun

From this folder run [run.py](run.py) with `python3 run.py`. From the project root use

```sh
python3 experiments/DM/E219/run.py
```

The script runs the shared calculations and selects the checks for E219. It prints a fresh output path under `.scratch/`. The saved result stays unchanged.

## Collision plot

[View the saved plot](../../../results/followup/collision-readout.png) to see how the observation window affects the measured charge. Run [plot_remnants.py](plot_remnants.py) with `python3 plot_remnants.py` from this folder to rebuild the figure from the saved diagnostics.

## Evidence

- [collisions instrument](../../../instruments/collisions.py) · [Full suite report](../../../results/reconstructed/collisions.json)
- [remnants instrument](../../../instruments/remnants.py) · [Full suite report](../../../results/followup/diagnostics/remnants.json)
- [Follow-up diagnostics](../../../docs/FOLLOWUP.md)
- This experiment also requires g++ with C++17 support.
- [Research record](../../../archive/audit/experiment-crosswalk.md) · [Methods and limits](../../../docs/METHODS.md)
