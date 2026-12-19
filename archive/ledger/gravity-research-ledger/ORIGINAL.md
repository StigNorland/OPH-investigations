# Gravity research ledger — consolidation snapshot

**2026-11-19 · Draft v0.1 · DM-33 on hold**

This directory consolidates SSV (Screen-State View), SSV–OPH bridge work, OPH-inspired gravity investigations and the DM series. It is a navigation and evidence ledger, not a paper claiming a derived theory. Preserve original numbering; prefixes distinguish independent branches. Numerical values from prior chat are reports unless a runnable artifact is recovered and executed. Do not promote a toy-model result to a physical result merely because it passes a conditional mathematical test.

## Start here

- [Current hypotheses](CURRENT_HYPOTHESES.md) — working assumptions and observational constraints.
- [Experiment registry](EXPERIMENT_REGISTRY.md) — all 34 DM entries (including 28b/c), the 22 recovered OPH gravity investigations, and an explicitly incomplete index of older branches.
- [Established results](ESTABLISHED_RESULTS.md) — reusable conditional mathematical results and controls.
- [Failed approaches](FAILED_APPROACHES.md) — restrictions, falsifications and caveats.
- [Model compatibility](MODEL_COMPATIBILITY.md) — prerequisites for combining tracks.
- [Research roadmap](RESEARCH_ROADMAP.md) — evidence recovery, auditing, then DM-33.
- [Source manifest](SOURCES.md) — provenance, recovery gaps and attachments.
- `DM_INDEX.json` — machine-readable DM registry.
- `checks/check_controls.py` — fresh limited reproducibility checks; outputs in `checks/control_results.txt`.

The existing source report and numerical artifacts are archived in `sources/`; these are unchanged copies. They do not independently certify their conclusions. The public SVT issue history is linked, not exhaustively audited. The private `screen-medium-foundations` repository and local path were unavailable in this session; no repository files have been changed.

## Evidence tags

- **A**: analytical result reported, with sufficient equations for independent review (not automatic certification).
- **R**: numerical result reported in chats/reports; not rerun here.
- **D**: data or runnable code recovered, not necessarily independently reproduced.
- **V**: specific calculation freshly checked in this consolidation (scope is explicitly stated).
- **H**: hypothesis, assumed constitutive relation or proposed experiment.
- **G**: missing record; do not infer the result.

Maintain a separate outcome field (conditional pass, failure, unresolved) from the evidence tag. Append new entries or corrections with dates rather than deleting negative results. An experiment is ready for reliance only when its source, model, boundary conditions, units, code/input/output or analytical proof, and limitations are reproducibly recorded.
