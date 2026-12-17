# Source manifest and recovery gaps

Snapshot: 2026-11-19. Original documents copied unchanged from the user's file library where available. See SHA256SUMS for exact archive file checksums. Repository issue links below were returned by the connected GitHub search; only issue titles/index were inspected in this pass, not complete issue bodies or all code.

## Recovered source files

| Archive path | Original provenance | Evidence status |
|---|---|---|
| `sources/OPH_Gravity_Experiments_and_Results.md` | [Library shared record](https://chatgpt.com/library/share/libfile_0903aeca14688191a5891a739d7eb0fc?account_id=personal), Nov 10, 2026, 48,252 bytes | 22-investigation extraction, explicitly partial and not rerun; subsequent red-team fixes not recovered |
| `sources/SSV_OPH_Experiment_15.md` | Library file `file_000000002a2881f4afcf2af65481fb9b` | Full note with solver code; slab check rerun in this snapshot |
| `sources/SSV_Experiment_30_trace.csv` | Library file `file_000000003a8481f4b61eb7a92ae80782` | Data, protocol/solver not recovered |
| `sources/SSV_Experiment_34_shape_trace.csv` | Library file `file_00000000b8bc81f48547f3874b10a633` | Data, protocol/solver not recovered |
| `sources/SSV_Experiment_34_measurements.csv` | Library file `file_00000000d82c81f4ae1d7ea6e41d5570` | Data, protocol/solver not recovered |

The Library note `SSV Working Note- Gravity, Inertia, Substrate Deformation, and Spin.md` (file-inline-libfile_45f7fdbdfce88191b16d2ea2eb66a009) was found as well. It describes the conceptual gravity/inertia common substrate hypothesis and is explicitly not a derivation. The latest user requirement defers inertia; do not use the earlier note as an established inertia law.

## Conversation sources

- Current ongoing DM/gravity derivation conversation, DM-01 through DM-32 and branch corrections; early messages retained as a summary, later messages directly available.
- October 12–15 SSV gravity experiment discussions; retrieved excerpts with SSV-G05–07,11–17,30–32,35–37. Earlier and intervening full messages missing.
- October stateful-history/causality branch (including proposed 35–39 sequence); results not fully recovered.
- November 6–11 Assess Gravity Progress and branches; original 22-investigation extraction is archived; later continuum proofs/red-team fixes not fully recovered.
- November 9 branch with OPH 44–50; user directly supplied findings 44–46. Full exact protocols/results not found during this pass.
- November 14–15 OPH Time Derivation and branch: exact numbered experiment record incomplete.
- Source IDs above are branch namespaces introduced for documentation, not renumbering of the user's original experiments.

## Public repository: SVT

Accessible repository: [StigNorland/SVT](https://github.com/StigNorland/SVT), main, public. Important issue index retrieved:

- [#119 Mutual-radiation mechanism falsified as written](https://github.com/StigNorland/SVT/issues/119)
- [#129 Gravity sector after #119: G, source extensivity, dSphs](https://github.com/StigNorland/SVT/issues/129)
- [#154 Gravity sector fork: emergent/holographic compliance](https://github.com/StigNorland/SVT/issues/154)
- [#155 H-EOS pre-registration](https://github.com/StigNorland/SVT/issues/155)
- [#161 Programme closure: consolidated failure inventory](https://github.com/StigNorland/SVT/issues/161)
- [#162 Superfluid in imposed container: dictionary and shear response](https://github.com/StigNorland/SVT/issues/162)
- [#166 Bulk–screen duality and missing TT gravity sector](https://github.com/StigNorland/SVT/issues/166)
- [#170 Presentist bulk-screen reconstruction and modular locality](https://github.com/StigNorland/SVT/issues/170)
- [#172 Emergent-Lorentz naturalness no-go map](https://github.com/StigNorland/SVT/issues/172)
- [#180 H-SSV covariant EFT compatibility theorem](https://github.com/StigNorland/SVT/issues/180)
- [#184 SSV-II citation/equation/computation audit](https://github.com/StigNorland/SVT/issues/184)
- [#210 Paper-series verification audit](https://github.com/StigNorland/SVT/issues/210)
- [#223 Speculative cylindrical holographic-screen resonance / apparent DM](https://github.com/StigNorland/SVT/issues/223)
- [#226 H-SSV causal screen, source, conservation and memory](https://github.com/StigNorland/SVT/issues/226)

These links are a recovery queue, not an assertion that issue contents or experiments have been fully reconciled. No repository was modified.

## OPH and private repository

- External OPH source: [FloatingPragma/observer-patch-holography](https://github.com/FloatingPragma/observer-patch-holography). Referenced in earlier conversations; native current source revision and full typed implementation were not independently audited for this snapshot.
- Private/local `screen-medium-foundations` repository: GitHub lookup of `StigNorland/screen-medium-foundations` returned 404 and the installed-repository search returned no matches. The local `/home/stig/Documents/screen-medium-foundations/theories/hypotheses/physical-screen-update-gravity/stateful-history-2026-10-29.md` path was not available. Do not interpret lack of access as nonexistence. Import/merge remains outstanding.
