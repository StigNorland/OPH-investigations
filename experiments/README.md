# Experiments

[Project and setup](../README.md) · [Instruments](../instruments/README.md) · [Methods](../docs/METHODS.md) · [Numbering history](../docs/INVENTORY.md)

Pick a series, then a question. Each numbered folder contains the motivation, scientific verdict, a runnable script and a saved result.

- [OPH](OPH/) · Observer Patch Holography (80)
- [Bridge](Bridge/) · Time, inertia and the OPH–SSV bridge (15)
- [DM](DM/) · Dark matter (34)
- [SSV](SSV/) · Screen-State View (30)

## How to read a result

**OK** means the selected comparisons passed. A counterexample can pass. **REVIEW** means at least one comparison missed its target. Start with [E101](Bridge/E101/) and [E112](Bridge/E112/) for the three open comparisons.

Results come from the [saved suite runs](../results/README.md). Some instruments report only true or false. Others include measurements. Shared checks can appear in several folders. The DM entries compare their individual fields against the archived controls. The batch also checks the combined file and thresholds.

## Run one experiment

After [setup](../README.md#run-the-instruments), open any numbered folder and run `python3 run.py`. To choose a fresh destination use `--out .scratch/my-run` relative to the project root. The [shared runner](runner.py) verifies the archive, runs each required suite once, keeps the full output and writes a filtered `results.json`. It returns 1 for a comparison that needs review. See also the [package initializer](__init__.py).

To add an experiment, choose an unused ID in the appropriate series. Put reusable calculations in [instruments](../instruments/). Follow [E002](OPH/E002/) for the local script and declare the exact check names and measurement fields. Record the source run, save the selected results, explain the limits and link the new folder from its series index.
