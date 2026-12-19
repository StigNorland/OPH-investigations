# Run record · 17 December 2026

All 28 suites finished in four batches. **402 of 405 comparison checks passed.** Three checks need review. The checks include file comparisons, identities, refinement tests and deliberately limited examples. They do not count independent experiments or establish a replication rate. No historical protocol is inferred solely from an agreement.

| Batch | Suites | Passed / total | Saved reports |
|---|---:|---:|---|
| [Reconstructed calculations and controls](reconstructed/environment.json) | 11 | 199 / 200 | [Geometry](reconstructed/geometry.json), [cube](reconstructed/cube.json), [fermions](reconstructed/fermions.json), [continuum](reconstructed/continuum.json), [EM and spins](reconstructed/response.json), [waves](reconstructed/waves.json), [transport and Echo](reconstructed/native.json), [bridge](reconstructed/bridge.json), [scaling](reconstructed/scaling.json), [collisions](reconstructed/collisions.json), [SSV structure](reconstructed/structure.json) |
| [Source and embedded programs](replay/environment.json) | 10 | 91 / 93 | [Clock](replay/clock.json), [bound](replay/bound.json), [packet](replay/packet.json), [opposite sign](replay/mirror.json), [slab](replay/slab.json), [audit](replay/audit.json), [DM](replay/dm.json), [12](replay/bridge12.json), [13](replay/bridge13.json), [14](replay/bridge14.json) |
| [SSV packages](ssv/environment.json) | 6 | 84 / 84 | [History](ssv/history.json), [screen](ssv/screen.json), [circular](ssv/circular.json), [direction](ssv/direction.json), [steering](ssv/steering.json), [write](ssv/write.json) |
| [Compiled field model](field/environment.json) | 1 | 28 / 28 | [Field inertia](field/field.json) |

The [separate follow-up](../docs/FOLLOWUP.md) records 33 further checks, all passed. Its [diagnostic reports](followup/diagnostics/) leave the original counts and tolerances intact.

## Open comparisons

| Entry | Historical target | Fresh value | Interpretation |
|---|---:|---:|---|
| E101 restoring coefficient | ≈ 0.01756 | 0.01756526257 | At the stated k = 0.1885 the absolute difference is 5.263 × 10⁻⁶, just over the 5 × 10⁻⁶ comparison threshold. The nearby 6π/100 is a sensitivity check only. |
| E112 [field summary](replay/controls/results.json) | −0.08821885677 | −0.08821391571 | Final frozen-pair position. The corresponding lattice masses are 122.11983862 and 122.11990465. The [new equilibrium calculation](../docs/FOLLOWUP.md) isolates sensitivity to the initial profile. The historical profile is unavailable. |
| E112 [frozen trace](replay/controls/trace_frozen.csv) | [Archived trace](../archive/bridge/SSV_OPH_Experiment_12/trace_frozen.csv) | Max position error 4.94106 × 10⁻⁶ | Same trajectory. The other 13 Bridge 12 file checks pass, including all compared Hubbard outputs. |

## Findings that affect interpretation

* **E017.** The four nearest-neighbor intensities agree at delay 4. The inferred RMS graph-distance convention matches all eight spreading values. The new [cube record](reconstructed/cube.json) retains both delays.
* **E019–020.** The repaired positive hop gives 0.11666169 radians of near-minus-far contrast at τ = 2. Reversing the hop at fixed coordinates gives 0.11388631 and matches the historical far-source data. The sign change is a sufficient explanation, with original provenance unresolved.
* **E030–033.** The historical verifier returns an upper enclosure of 0.976849408929704. New quadratures recover the reported limiting fixed-packet response 0.539732756. The latter is a numerical result for the stated packet.
* **E043.** The table agrees with drive 1, read 0. At t = 1 the other direction gives −0.406173 instead of −0.621905. The stationary difference +0.184973 survives the independent calculation.
* **E045.** The seven oscillating modes survive the divergence test. Generic admissible data violate the constraint under the unprojected wave law.
* **E073b.** Twenty pairs of perfect matchings produce a total variation rounding to 47.39%. This excludes unique reconstruction of the pair from that number.
* **E107.** The old bounds use a different adjacency spectrum from the signed E010 reconstruction. See [the two independent Hamiltonian calculations](../docs/FOLLOWUP.md).
* **E219–221.** The alternative collisions pass charge and integration checks. Their left-half charges are resolution sensitive. No earlier binding verdict has been independently established.
* **E232.** The independent nine-cell bond probe gives a curvature ratio of 7.52313. Detailed fresh [DM-32 results](replay/controls/dm32_results.json), [DM-29 trial](replay/controls/dm29-results.txt) and [other numerical controls](replay/controls/control_results.json) accompany the summaries.

Each environment file records the invoked suites, dependency versions and SHA-256 digests of the runner, manifest and relevant implementation files. The compiler and CPU are recorded for the native build. To replay a batch, supply its listed suite names to [run.py](../run.py). Fresh working trees, complete raw traces and process logs go under the new run directory. Only summary records and selected data files are tracked here.

## Contents

- [field](field)
- [followup](followup)
- [reconstructed](reconstructed)
- [replay](replay)
- [ssv](ssv)
