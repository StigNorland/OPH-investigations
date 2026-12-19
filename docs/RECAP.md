# What the archived tests establish about OPH gravity

Historical results · 17 December 2026 · [19 December audit of the current reference law](OPH-AUDIT.md)

The strongest direct test in this collection is a **stationary excitation with an exterior clock**. It gives a precise control for a question that remains open in these records. Can an excitation that carries physical energy change an independent clock’s rate at a distance through the native update law?

The [December replays](../results/README.md) reproduce the clock readouts, nine-cell curvature ratio and finite slab checks. The full limiting arguments retain the assumptions in their reports. The experiments concern different laws and preparations, so their conclusions cannot be combined into a single derivation.

## A clock that avoids contact

[E079](../archive/audit/oph-stationary-field.md) used the [historical executable specification](https://github.com/FloatingPragma/observer-patch-holography/blob/3db6e6d74416c26ca0f2e1be4bb3da2f6ad9d5fa/simulator/SPEC.md). The source occupied a stationary loop. A standing-wave clock had a node along the source axis. The joint amplitude for coincident positions vanished, leaving the contact interaction inactive. Under these conditions, the clock evolved exactly as it did without the source.

| Spatial carrier | Readable sites | Maximum absolute rate difference from vacuum, radians per update |
|---|---:|---:|
| 8 × 8 × 4 | 240 | 2.50 × 10⁻¹⁵ |
| 12 × 12 × 4 | 560 | 4.05 × 10⁻¹⁵ |
| 16 × 16 × 4 | 944 | 3.83 × 10⁻¹⁵ |

A second preparation allowed overlap. A single update produced capture probability 5.9270 × 10⁻⁵ and disturbed the source. This control confirms sensitivity to contact. The first test reads one extended clock at multiple locations. The excitation has no calibrated gravitational mass here. These limitations prevent a general conclusion about redshift or tidal gravity.

## Two independent model results

**Binding changes response.** In [E232](../archive/audit/reconciliation.md), adjacent defects on a nine-cell ring had lower energy and about 7.52 times smaller first positive energy curvature than separated defects. The [bond probes](../experiments/DM/E232/results.json) have relative overlap below 2 × 10⁻¹⁵ with the softest positive subspace in both configurations. This measures the local energy landscape of a prepared system. Connecting that response to gravitational stress or motion remains a separate problem.

**Boundary conditions change the force law.** [E115](../archive/bridge/SSV_OPH_Experiment_15.md) derives an inverse-square response on a two-dimensional boundary in the infinite-depth limit of a harmonic model. Finite depth changes its long-distance behavior. The construction supplies no native OPH identification of the boundary variable with the metric read by clocks and light.

## What changed under review

The [November audit](../archive/gravity/OPH_Gravity_Red_Team.md) and [corrections](../archive/gravity/OPH_Repairs_12_20_22.md) constrain three earlier claims.

* **E012.** The clock comparison holds the state fixed. Comparing different ground states requires separate justification.
* **E020.** The corrected finite run reports near-minus-far phase 0.11666169 radians at τ = 2, replacing 0.11389 for that comparison. In a separate diagnostic, reversing the Weyl hopping sign at fixed coordinates reproduces the older far-source values. This isolates a candidate convention difference. The original program is missing.
* **E022.** The cutoff estimate applies to the specified exchange operator. Extending it to the native operator requires control of omitted channels. The later [three-body work](INVENTORY.md#three-body-follow-up) should be reviewed under its own assumptions.

## Further numerical corrections

The [follow-up calculations](FOLLOWUP.md) distinguish the direction of the transient E043 response and the hopping choices behind E107. The quoted −0.621905 is the change read at site 0 after probing site 1. In the reverse direction the value is −0.406173. For E107, both independently solved cubes satisfy the lower-bound inequality. The four old numbers combine coefficients from the signed model with the spectrum of the ordinary cube. They should be retired as a model-specific table.

The reconstructed one-dimensional DM-19 collision has two charge concentrations of different sign in each half-box. Selection and time-step sensitivity preclude a robust claim of binding from these runs.

## Question for the maintainers

Which preparation in Unison Spindle could change the source while keeping proper volume fixed, and which independent area survey and off-centre clock would read those same events? The [December audit](OPH-AUDIT.md) explains how a change that preserves total load can escape a local gate measurement. The historical E079 replay supplies a control design for a future comparison.
