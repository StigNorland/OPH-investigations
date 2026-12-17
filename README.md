# OPH investigations

Independent research notes and experiments on [Observer Patch Holography](https://github.com/FloatingPragma/observer-patch-holography), gravity, dark matter and inertia. This local collection includes separate Screen-State View (SSV) models. It is incomplete.

Start with the [inventory](INVENTORY.md) to locate a result by identifier. The labels describe the **records recovered**, not scientific validation. A correction takes precedence over the original claim within its stated scope.

## Three results worth reviewing

* **Exterior clock.** In the [stationary excitation test](archive/audit/oph-stationary-field.md), a clock with a node along the source axis kept its source-free rate. A second preparation allowed contact and disturbed the source. This limits what can be inferred from that preparation. Free fall and tidal curvature were not measured. The [replay](packages/oph-stationary-field-replay/) uses historical OPH code.
* **Binding and response.** The [November audit](archive/audit/reconciliation.md) reports a 7.52-fold reduction in the first positive energy curvature for adjacent defects on a nine-cell ring. This is a response of the prepared system. Its relation to gravitational coupling remains open. [DM-32 package](packages/oph-dm32-bond-probe/)
* **Long-range field.** [Bridge 15](archive/bridge/SSV_OPH_Experiment_15.md) obtains inverse-square behavior on a two-dimensional boundary in the infinite-depth limit. The model still needs a rule connecting deformation to clocks and light. This is a separate harmonic model.

## Reading and verification

The [red-team audit](archive/gravity/OPH_Gravity_Red_Team.md) and [repairs](archive/gravity/OPH_Repairs_12_20_22.md) qualify the early gravity log. The [research ledger](packages/gravity-research-ledger/gravity-research-ledger/README.md) and [crosswalk](archive/audit/experiment-crosswalk.md) explain the overlapping numbering. Historical plans in source files describe work at the time of writing.

Run `python3 verify.py` at the repository root to check [source fingerprints](sources.tsv) and compare extracted files with their ZIP members. This verifies preservation only. No experiments were run during import. Keep original inputs in `archive/` and use a scratch copy for reruns.

## Before sharing

Recover missing protocols, match each direct test to its upstream revision and check any later corrections. The local upstream checkout at intake was `c55a7cd06910ad65ba393adc13cf6447b73e047e`. That is not a blanket attribution for earlier tests. Review chat links, provenance, redistribution terms and bundled third-party code before publication. Prepare a short report for the OPH maintainers after that review.
