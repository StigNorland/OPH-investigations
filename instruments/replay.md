# Which archived calculations can we reproduce?

[All instruments](README.md) · [Source](replay.py)

## What we measure

The replay runner asks whether surviving programs reproduce recorded numbers. Each case below describes its physical readout and the assumptions behind it. Some archived programs were themselves reconstructions or independent controls. Repeating those calculations preserves that distinction.

## How to run a case

Run `python3 run.py clock` at the project root, replacing `clock` with the heading of any case below. The runner verifies the archive and copies source files or extracts embedded programs into a fresh directory. It runs trusted local code with normal process permissions. It removes an obsolete output prefix from embedded programs. The originals stay in place.

## How to read the result

Package comparisons check keys, sequence lengths and individual values. Numeric fields allow absolute error 10⁻⁸ or relative error 10⁻⁶. Individual cases can specify other thresholds. A match means the stated comparison succeeded, including when an experiment reproduced a counterexample.

[clock](#clock) · [bound](#bound) · [packet](#packet) · [mirror](#mirror) · [slab](#slab) · [audit](#audit) · [dm](#dm) · [bridge12](#bridge12) · [bridge13](#bridge13) · [bridge14](#bridge14) · [history](#history) · [screen](#screen) · [circular](#circular) · [direction](#direction) · [field](#field) · [steering](#steering) · [write](#write)

## clock

Compare local clock rates in radians per update with and without a compact stationary source. We test three carrier sizes, change the clock to verify that it can detect a rate difference and remove its node to check for contact effects. The standing clock has a node at the source. A null response with that preparation cannot exclude other clock responses or establish a universal metric.

[Saved report](../results/replay/clock.json) · [E079](../experiments/OPH/E079/README.md)

## bound

Run the surviving interval verifier. It bounds the specified operator using separate origin and regular regions, 256 energy subdivisions and 512 angular cells per axis. The check requires an overall enclosure below one. Its scope is the operator and interval arithmetic used by the verifier.

[Saved report](../results/replay/bound.json) · [E030](../experiments/OPH/E030/README.md)

## packet

Measure the phase difference, bound-channel weight and projection rank of the repaired three-particle packet. At model time 2 the phase comparison uses 0.11666169 radians. The embedded source has a malformed duplicate coupling line. The runner checks the exact pair of lines before dropping the damaged copy.

[Saved report](../results/replay/packet.json) · [E020](../experiments/OPH/E020/README.md)

## mirror

Repeat the packet calculation with the opposite hopping sign, holding sources and readout coordinates fixed. Compare phases, weights, far echoes and projection residuals. The name refers to a sign test. A complete spatial reflection would move the probes too.

[Saved report](../results/replay/mirror.json) · [E020](../experiments/OPH/E020/README.md)

## slab

Compare eight harmonic-slab stiffness calculations with the analytic values for free and pinned boundaries. All eight errors must be below 2 × 10⁻⁵. Each boundary condition has its own reference. The checks assume the slab model and its depth.

[Saved report](../results/replay/slab.json) · [E115](../experiments/Bridge/E115/README.md)

## audit

Run the independent calculations embedded in the red-team appendix. Compare entropy arithmetic, radial origin weight, exchange, a two-body spectral edge and sixth moments. Each value tests a selected finite example under the appendix conventions.

[Saved report](../results/replay/audit.json) · [E001](../experiments/OPH/E001/README.md) · [E018](../experiments/OPH/E018/README.md) · [E019](../experiments/OPH/E019/README.md) · [E020](../experiments/OPH/E020/README.md) · [E022](../experiments/OPH/E022/README.md)

## dm

Run selected independent checks on stiffness, spectral slopes, static response, contact and defects. E229 substitutes a trial family. E232 compares adjacent and separated configurations and the lowest positive curvatures. Only checks using fresh outputs run. Static coefficients cannot reconstruct missing trajectories or set astronomical scales.

[Saved report](../results/replay/dm.json) · [E115](../experiments/Bridge/E115/README.md) · [E201](../experiments/DM/E201/README.md) · [E206](../experiments/DM/E206/README.md) · [E207](../experiments/DM/E207/README.md) · [E213](../experiments/DM/E213/README.md) · [E215](../experiments/DM/E215/README.md) · [E216](../experiments/DM/E216/README.md) · [E217](../experiments/DM/E217/README.md) · [E224](../experiments/DM/E224/README.md) · [E226](../experiments/DM/E226/README.md) · [E227](../experiments/DM/E227/README.md) · [E228](../experiments/DM/E228/README.md) · [E228b](../experiments/DM/E228b/README.md) · [E228c](../experiments/DM/E228c/README.md) · [E229](../experiments/DM/E229/README.md) · [E230](../experiments/DM/E230/README.md) · [E231](../experiments/DM/E231/README.md) · [E232](../experiments/DM/E232/README.md)

## bridge12

Compare moving-pair field and Hubbard calculations separately. Check lattice mass and the trajectory with its field held fixed. The stored summary and frozen trace both disagree with the fresh calculation. They describe the same trajectory. See [equilibrium](equilibrium.md) for preparation sensitivity.

[Saved report](../results/replay/bridge12.json) · [E112](../experiments/Bridge/E112/README.md)

## bridge13

Compare the force after different imposed steering histories on the original and refined grids. The common-delay model is a hypothesis to test. Agreement with the replay concerns these prepared paths.

[Saved report](../results/replay/bridge13.json) · [E113](../experiments/Bridge/E113/README.md)

## bridge14

Measure the response after prescribed turns and compare release, geometry and chord controls. The comparison ignores only two extra defaults where absent from the saved rows, start angle 0 and tail 130. Internal motion and the released trajectory are separate readouts.

[Saved report](../results/replay/bridge14.json) · [E114](../experiments/Bridge/E114/README.md)

## history

Test how a reversible interaction leaves a record, how scattering exports it, how many readers can access it and what survives local erasure. The chosen record overlaps and reader model determine distinguishability. The runner also checks the E438 log and E439 assertions.

[Saved report](../results/ssv/history.json) · [E430](../experiments/SSV/E430/README.md) · [E434](../experiments/SSV/E434/README.md) · [E435](../experiments/SSV/E435/README.md) · [E436](../experiments/SSV/E436/README.md) · [E437](../experiments/SSV/E437/README.md) · [E438](../experiments/SSV/E438/README.md) · [E439](../experiments/SSV/E439/README.md)

## screen

Compare the reconstructed screen on periodic tetrahedral meshes with 5, 7 and 9 sites per axis. The chosen edge stiffness and vertex neighborhoods determine the response. Agreement across these runs tests reproducibility at those sizes.

[Saved report](../results/ssv/screen.json) · [E332](../experiments/SSV/E332/README.md)

## circular

Measure the field correction during prescribed circular motion at several radii. The reported ratios use the package’s orbit and field preparation. They do not establish a universal law of inertia.

[Saved report](../results/ssv/circular.json) · [E501](../experiments/SSV/E501/README.md)

## direction

Measure whether the direction of a previous turn affects motion after release. A control erases the field rate while retaining the prepared field. The result depends on which part of that state survives.

[Saved report](../results/ssv/direction.json) · [E502](../experiments/SSV/E502/README.md)

## field

Compare apparent inertia for preparations with matched energy under the package’s chosen coupling. The field simulation and subsequent analysis require a C++17 compiler. Matched energy alone need not give identical field configurations.

[Saved report](../results/field/field.json) · [E503](../experiments/SSV/E503/README.md)

## steering

Compute the change in the released trajectory after preparing the field. The program supplies the preparation and release law. A blank trial sheet is excluded because it contains no hardware measurements.

[Saved report](../results/ssv/steering.json) · [E504](../experiments/SSV/E504/README.md)

## write

Compare work during driven direction changes and reversals of a preloaded excitation. Keep the ideal clock calculation separate from the field model. Zero net supplied work in a prepared state does not imply zero stored energy.

[Saved report](../results/ssv/write.json) · [E505](../experiments/SSV/E505/README.md)

See the [original source inventory](../docs/INSTRUMENTS.md) for the surviving programs.
