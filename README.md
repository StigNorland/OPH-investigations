# OPH investigations

[Research recap](RECAP.md) · [Inventory](INVENTORY.md) · [Instrument audit](INSTRUMENTS.md) · [Recovery notes](RECOVERY.md)

Independent research notes and experiments on [Observer Patch Holography](https://github.com/FloatingPragma/observer-patch-holography), gravity, dark matter and inertia. This local collection includes separate Screen-State View (SSV) models. It is incomplete.

Start with the [inventory](INVENTORY.md) for catalogue IDs and original labels. The [recovery notes](RECOVERY.md) distinguish conversation summaries from source records. The [instrument audit](INSTRUMENTS.md) lists available programs, coverage gaps and rerun priorities. Corrections take precedence within their stated scope.

## Three results worth reviewing

* **Exterior clock.** In the [stationary excitation test](archive/audit/oph-stationary-field.md), a clock with a node along the source axis kept its source-free rate. A second preparation allowed contact and disturbed the source. This limits what can be inferred from that preparation. Free fall and tidal curvature were not measured. The [replay](archive/audit/oph-stationary-field-replay/) uses historical OPH code.
* **Binding and response.** The [November audit](archive/audit/reconciliation.md) reports a 7.52-fold reduction in the first positive energy curvature for adjacent defects on a nine-cell ring. This is a response of the prepared system. Its relation to gravitational coupling remains open. [DM-32 package](archive/audit/oph-dm32-bond-probe/)
* **Long-range field.** [Bridge 15](archive/bridge/SSV_OPH_Experiment_15.md) obtains inverse-square behavior on a two-dimensional boundary in the infinite-depth limit. The model still needs a rule connecting deformation to clocks and light. This is a separate harmonic model.

## Reading and verification

The [red-team audit](archive/gravity/OPH_Gravity_Red_Team.md) and [repairs](archive/gravity/OPH_Repairs_12_20_22.md) qualify the early gravity log. The [research ledger](archive/ledger/gravity-research-ledger/README.md) and [crosswalk](archive/audit/experiment-crosswalk.md) explain the overlapping numbering. Historical plans in source files describe work at the time of writing.

The current [SHA256SUMS](SHA256SUMS) covers the 313 archived files. From the repository root, use `sha256sum -c SHA256SUMS` for byte integrity. The original [import manifest](sources.tsv) identifies the source ZIPs, retained in Git at `4fccdbb`. The unchanged `verify.py` requires that earlier ZIP layout. It does not check this checkout. File integrity and scientific replication are separate checks.

## Before sharing

Recover missing protocols, match each direct test to its upstream revision and check any later corrections. The local upstream checkout at intake was `c55a7cd06910ad65ba393adc13cf6447b73e047e`. That is not a blanket attribution for earlier tests. Review chat links, provenance, redistribution terms and bundled third-party code before publication. Prepare a short report for the OPH maintainers after that review.
