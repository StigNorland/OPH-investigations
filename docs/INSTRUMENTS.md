# Original instrument audit and rerun order

**Historical snapshot.** This was the initial file inspection. See [methods and coverage](METHODS.md) and [the actual run record](../results/README.md) for the subsequent reconstruction and verdicts.

This is a file inspection on 17 December 2026. **No instrument was executed or changed in this pass.** “Present” means a source file exists. “Embedded” means the source survives inside a document. “Partial” means only some reported calculations are covered. Historical checks in the November ledger keep their original dates.

## First reruns

| ID | Source available | What to check against the historical record |
|---|---|---|
| E079 | [Clock replay](../archive/audit/oph-stationary-field-replay/run.py), historical law and [protocol](../archive/audit/oph-stationary-field-replay/protocol.md) | Compare all three carrier sizes, changed clock and contact control. Check the built-in verdict and readout counts 240, 560, 944. The nodal preparation limits the inference. |
| E030 | [Interval verifier](../archive/gravity/oph30_verify.py) | Check upper enclosure below 1 at the documented resolution. Record arithmetic assumptions. This only covers the stated operator. |
| E232 | [Reconstruction](../archive/audit/verification-evidence/independent/verify_dm32.py) and [bond probe](../archive/audit/oph-dm32-bond-probe/check_bond_probe.py) | Recover projected energies, symmetry ranks and the nine-cell curvature ratio. Compare adjacent energy 0.820964 with separated 0.830799. Retain the reconstruction label. |
| E020 | Embedded in [repairs](../archive/gravity/OPH_Repairs_12_20_22.md), finite sector | Compare corrected phase contrast at τ = 2 with 0.11666169 rad. The far-source table and continuum limit remain separate. |
| E115 | Embedded in [Bridge 15](../archive/bridge/SSV_OPH_Experiment_15.md) with a [second implementation](../archive/ledger/gravity-research-ledger/checks/check_controls.py) | Compare free and pinned boundaries at matching resolution against their respective analytic stiffnesses. |
| E001, E018–020, E022 | Partial, [red-team appendix A](../archive/gravity/OPH_Gravity_Red_Team.md) | Check entropy arithmetic, radial localization, sixth moments, two-body spectrum and cutoff quadrature. Compare the appendix table. Each check supports only the corresponding subclaim. |

## Additional source files

| Catalogue | Existing material | Coverage limit |
|---|---|---|
| E112 | [Moving pair](../archive/bridge/SSV_OPH_Experiment_12/) with experiment12.py and hubbard12.py | Keep field and Hubbard outputs separate. |
| E113 | [Steering history](../archive/bridge/SSV_OPH_Experiment_13/run.py) | Compare main and refined traces. Later copies of the solver are dependencies. |
| E114 | [Turns](../archive/bridge/SSV_OPH_Experiment_14/) | run.py, controls.py, geometry.py and chord.py cover different cases. |
| E201, E206–207, E213, E215–217, E224, E226–228, E228b–c, E230–231 | Partial [independent controls](../archive/audit/verification-evidence/independent/verify_controls.py) | Check individual output keys and compare against the [crosswalk](../archive/audit/experiment-crosswalk.md). Shared coefficients and asymptotic checks do not replay whole trajectories. |
| E229 | [Alternative trial functions](../archive/audit/verification-evidence/independent/verify_dm29.py) | Independent bound only. Original trial family still needed. |
| E332 | [Screen replay](../archive/audit/verification-evidence/screen32/replay.py) | Source-derived reconstruction for mesh sizes 5, 7 and 9. |
| E430, E434–439 | [History scripts](../archive/audit/verification-evidence/history/) | Existing scripts cover 30 and 34–39. The recovery utility references a separate local checkout. |
| E501 | [Circular motion](../archive/ssv/SSV-Circular-Motion/SSV-Circular-Motion.py) | Compare circular-results.csv. |
| E502 | [Directional memory](../archive/ssv/SSV-Directional-Memory/README.md) | direction.py uses the E113 solver. |
| E503 | [Field inertia](../archive/ssv/SSV-Field-Inertia/README.md) | run.py builds evolve.cpp with g++. analyze.py reads generated traces. Preserve compiler flags and hardware details. |
| E504 | [Steering and release](../archive/ssv/SSV-Steering-Experiment/README-steering.md) | Separate steering, release check and benchmark. |
| E505 | [Write energy](../archive/ssv/SSV-Write-Energy/README.md) | Clock, write, drive and benchmark programs share a solver. |

## Gaps at intake

* **Early OPH.** E002–017 and E021 lack a complete standalone implementation here. The E012 correction is analytical. E001 and E018–022 also need coverage beyond the partial checks above.
* **Three-body branch.** Recover the protocols behind E023–029 and numerical parts of E031–033. E030 cannot stand in for the other operators. Establish the identity of E034–043 before allocating work.
* **Late OPH.** E044–074 need primary instruments and in several cases full specifications. Start with [E049, E071 and E073](RECOVERY.md), where numerical targets exist. Recover the native law revision and initial state before rebuilding. Keep E075–078, E101–111 and E233 outside the completed set.
* **DM and SSV.** Treat every ID absent from the tables as uncovered until mapped. Record analytical arguments separately. A numerical consistency check can accompany a proof but cannot certify it. The historical SMF stage files are outputs of an external instrument, not local reruns.

## Acceptance criteria

Each experiment needs a runnable entry point, source revision, input parameters, units, dependencies, random seeds where relevant, a comparison target and tolerance justified before execution. Record output, environment and verdict in a separate run directory. Several programs overwrite their own reference files. Work in a fresh copy and keep the baseline immutable.

Identify each implementation as original, repaired, reconstructed or independent. A new reconstruction gets its own provenance even if it matches the old numbers. The historical [comparison script](../archive/audit/verification-evidence/check_results.py) reads archived paths. Verify that each compared result came from the new run before calling it a reproduction. Preserve negative results and discrepancies.
