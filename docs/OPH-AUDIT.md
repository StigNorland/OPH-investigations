# Which measurement would connect OPH gravity to Spindle?

19 December 2026 · [Project](../README.md) · [Historical recap](RECAP.md) · [Audit checks](../tests/test_oph_audit.py)

**The most useful question for Bernhard is which records define the physical area of a ball when we change its contents at fixed volume.** The updated OPH paper proves an entropy–area balance for a full boundary and constructs a calibrated example. Its [conclusion](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L3594-L3604) asks whether an independent ruler and clock agree on those same events. The [reference law’s evidence table](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/README.md#L414-L419) still marks gravity and the extra gravitational source open.

We reviewed [OPH 948b643](https://github.com/FloatingPragma/observer-patch-holography/commit/948b6431786ea44440c48cedd56be35832d502db) through [PR 1380](https://github.com/FloatingPragma/observer-patch-holography/pull/1380), against the [intake snapshot](https://github.com/FloatingPragma/observer-patch-holography/blob/c55a7cd06910ad65ba393adc13cf6447b73e047e/README.md#L128-L136) and local investigation revision `868ddf0`. At intake the phase-per-tick example extended a simulated law by a mass. Today the reference calculation is [Unison Spindle](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/README.md#L1-L25), with Loom as its control. Our November clock used a [different executable](https://github.com/FloatingPragma/observer-patch-holography/blob/3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa/simulator/SPEC.md).

## What stationarity now means

1. **Counting records.** If inside record $i$ admits $d_i$ outside completions and $Z=\sum_i d_i$, the [stock identity](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L2222-L2236) is $S+K=\ln Z-D(p\Vert d/Z)$, where $K=\sum_i p_i\ln d_i$. It gives the maximizing distribution. Which distribution a physical preparation realizes still matters.
2. **Identifying area.** A [constructed receiver](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L2264-L2273) has $K=\mathrm{constant}+\eta A$. The [stationarity theorem](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L2359-L2382) takes a differentiable two-sided path at fixed volume, a common upper bound on $S+\eta A$, and equality at the reference. At that maximum the derivative vanishes. The [Lean statement](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/Lean/ObserverPatchHolography/EinsteinBranch/StationarityReadout.lean#L37-L52) lists each condition. This is stronger than simply assuming cancellation.
3. **Measuring gravity.** The [small-ball calculation](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/Lean/ObserverPatchHolography/EinsteinBranch/SmallBall.lean#L101-L125) also uses a bulk entropy–stress relation and a geometric area relation. [Ten frame readings and the calibrated construction](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L3095-L3129) address the tensor equation. On Spindle the [labelled survey](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/paper/recovering_observer_spacetime_and_einstein_dynamics_from_overlap_consistency.tex#L3051-L3059) measures statistical distinguishability. Interpreting that as proper distance still needs independent evidence. The [light-beam test](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/FOCUSING.md#L1-L18) has a source estimate on six of eight histories and lacks the corresponding area measurement.

### One load constraint can hide another

The merged [finite screen audit](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/code/finite_screen_audit/README.md#L13-L37) bears directly on [E001](../experiments/OPH/E001/) and [E006](../experiments/OPH/E006/). Its [Lean partition theorem](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/Lean/Screen/FiniteScreenAudit.lean#L70-L82) checks the integer count. The [Python calculations](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/code/finite_screen_audit/verify_finite_screen_audit.py#L627-L710) cover the probability variations. The two scopes differ.

On four homes let $i=0211$ and $j=1111$. Both contain four units. Move a small probability $t$ from $j$ to $i$. With the opening weights $(1,5,1)/7$ and equal counting of outside completions, $p_j/p_i=25$ and $d_i=d_j$. Therefore

$$
\left.\frac{d(S+K)}{dt}\right|_{0}=\ln\frac{p_j d_i}{p_i d_j}=2\ln 5.
$$

**Our additional check** conditions the entire 20-home product distribution on total load 20. Both four-home records leave 16 units for the same 16 outside homes. Their outside weight factors still cancel. The derivative remains $2\ln 5$. The same argument works for either ordering of the 0 and 2 and all nine settings of the other two homes. By contrast, fixing all three global counts to (3, 14, 3) makes all 775,200 configurations equiprobable. Then $p_i=d_i/Z$ on the support and all normalized first variations vanish at fixed completion counts.

**Why this matters for the fair gate.** On the first pair both 02 and 11 have even total. Reweighting them leaves the odd-total frequency and hence the fair gate’s keep/reverse probabilities unchanged. Other seams can distinguish the records. That [local identity](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/cosmology/oph_dark_matter_paper.tex#L530-L560) can coexist with a changing regional entropy. The [actual balancing rule](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/chime/sphere.py#L77-L88) sends 02 to 11, preserving total load while changing the three counts. Spindle [uses Loom’s simulation](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/law.py#L35-L39) with its [specified opening](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_loom/law.py#L48-L53).

The variation is a probability comparison. It has **not** been shown to be an allowed two-sided intervention on settled Spindle histories. Counting homes holds discrete size fixed. It supplies no independent measurement of proper volume. This tests the choice of ensemble. The continuum theorem remains intact.

## What the latest clocks can tell us

The [receiver comparison](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/registration/BLIND.md#L219-L254) uses 32,208 charged signs per law. With 849 groups defined by receiving wait, charge, crossings and parity, Spindle scores 5.792 and Loom 2.773 against a cutoff near 2.146. Both reject that calibration family. Finer grouping by report or home survives the merged test. A shared rejection on both laws cannot isolate Spindle’s extra turn. The [law specifies its clock step](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/law.py#L15-L32). A sign at a detector, a decision time and physical proper time are distinct measurements.

We recalculated the interval between **separate decisions** from the published lag pairs. For each group add the launch separation to the second lag and subtract the first lag. Compare far and near intervals within each history, then take the geometric mean of their ratios.

| Spindle sample | Far shorter / equal / longer | Far / near | Range after dropping one history |
|---|---:|---:|---:|
| [Initial decisions](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/registration/prefix.json) | 8 / 1 / 5 | 0.96589 | 0.95511–0.97869 |
| [Repetition](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/registration/repeat.json) | 2 / 0 / 4 | 1.02388 | 0.98826–1.05400 |

With the calibrated reader the far decision came later for both launches on all 20 histories. The **shortening between decisions failed to repeat**. The ranges describe sensitivity to individual histories. Comparing the calibrated and direction readers, four histories lack a separate decision. Of the other 16, three give strictly opposite signs for the interval difference, in report units.

| History | Calibrated | Direction |
|---|---:|---:|
| L2-288093 | +1 | −3 |
| L2-407093 | +1 | −8 |
| L2-434093 | −2 | +3 |

This extends the [published examples](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/registration/PERIOD.md#L139-L164) to every complete pair in these two samples. The data do not establish a gravitational frequency shift.

**Open at review time.** [PR 1381](https://github.com/FloatingPragma/observer-patch-holography/pull/1381) reports evidence for a turn before transfer under shared calibrations. Its separate 34-pair timing check admits zero shift. [PR 1382](https://github.com/FloatingPragma/observer-patch-holography/pull/1382) reports a stronger test on 32,829 signs per law that rejects both finer receiver families on both laws. These are branch reports at [af3b241](https://github.com/FloatingPragma/observer-patch-holography/commit/af3b241bc313fb3e67513d0f46fdf21fc5616313) and [94c4b3b](https://github.com/Arithmon/observer-patch-holography/commit/94c4b3bba7cf82c57e720de3b74db80d86c7b7fc). Neither establishes a source-induced change of proper time.

## Four local reruns

All four selected comparisons passed. Scope matters more than the pass count.

| Entry | What survived | Limit for a contribution to OPH |
|---|---|---|
| [E079](../experiments/OPH/E079/) | Across three carrier sizes the largest rate difference from vacuum was $4.06\times10^{-15}$ radians per update or less. The overlap control disturbed the source. | One extended clock with a node, an uncalibrated source and the historical contact law. Reuse the control design. A Spindle comparison needs a new protocol. |
| [E058](../experiments/OPH/E058/) | Adding a scalar curvature constraint to the transverse conditions raises the rank to four on six symmetric components, leaving two. | [The code](../instruments/waves.py) imposes the row. It computes neither an entropy derivative nor a matter-sourced solution. |
| [E232](../experiments/DM/E232/) | The separated-to-adjacent curvature ratio is 7.5231 on the nine-cell ring. Both relative projections of the bond perturbations onto the softest positive subspace are below $2\times10^{-15}$. | A soft mode can be effectively invisible to the chosen probe. A stress coupling and a source distribution are still needed. |
| [E115](../experiments/Bridge/E115/) | Eight slab stiffness comparisons pass. The continuum half-space gives a $1/r$ boundary potential and an inverse-square gradient. | Depth and coupling are inputs. Neither the Newtonian normalization nor a clock response follows from this calculation. |

### Dark matter

OPH’s [shared-record calculation](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/Lean/ObserverPatchHolography/EinsteinBranch/SharedRecordGravity.lean#L92-L135) relates omitted entropy to a residual source under the small-ball assumptions. Its [galaxy paper](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/cosmology/oph_dark_matter_paper.tex#L92-L96) supplies two rules and fits an acceleration scale. The model overpredicts the six slow dwarfs’ rotation speeds by a median factor of [2.27](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/cosmology/oph_dark_matter_paper.tex#L860-L864). The [unresolved measurement](https://github.com/FloatingPragma/observer-patch-holography/blob/948b6431786ea44440c48cedd56be35832d502db/cosmology/oph_dark_matter_paper.tex#L1196-L1201) is the amount and distribution of omitted entropy. E232 supplies neither quantity. Its useful warning is to measure how strongly the specified source actually excites the candidate mode.

## What to ask Bernhard

> In Spindle, which regional record distribution and allowed changes should we use to test a full boundary at fixed proper volume? Can the same events supply an independent area reading and an off-centre clock? We can test a load-preserving change that leaves the fair gate statistics unchanged.

Before interpreting a new run, specify the reference ensemble, two allowed perturbations of opposite sign, the proper-volume match and an independent area observable. Fix the conversion from openness to area using other data. Test the residual $\delta S+\eta\,\delta A$ on withheld cases. Keep the detector fixed and include a sensitivity control. If the rule lacks one of these observables, record that limitation before drawing a gravitational conclusion.

## Reproduce the review

From the project root run [the checks](../tests/test_oph_audit.py) with the standard library. For the optional receiver check, point `REG` at the [registration directory](https://github.com/FloatingPragma/observer-patch-holography/tree/948b6431786ea44440c48cedd56be35832d502db/model/candidate_laws/unison_spindle/registration/) in the pinned OPH checkout. It reads `prefix.json`, `period.json`, `repeat.json` and `receiver.json`.

```sh
python3 tests/test_oph_audit.py
python3 tests/test_oph_audit.py --registration "$REG"
python3 experiments/OPH/E079/run.py
python3 experiments/OPH/E058/run.py
python3 experiments/DM/E232/run.py
python3 experiments/Bridge/E115/run.py
```

The [local reruns](RUNNING.md) require the project dependencies. We inspected the paper, Lean statements, model code and selected records. We recomputed the finite counts, probability ratios, decision intervals and receiver threshold checks. We did not rebuild Lean, generate new upstream settlements, refit the galaxies or independently certify the pending pull requests.
