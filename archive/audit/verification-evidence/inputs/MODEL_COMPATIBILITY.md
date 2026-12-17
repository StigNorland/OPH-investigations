# Model compatibility and integration gates

## Dependency graph

```mermaid
graph TD
 A[OPH 44–46: conservative constraint-compatible tensor benchmark] --> X[Common closed action and metric]
 B[DM-09/10: restoring stiffness and adaptive susceptibility] --> X
 C[SSV G15–17: relational defect stability] --> D[DM-32: composite softness]
 D --> E[DM-33a: verified weighted spectrum]
 E --> X
 F[DM-25/30: state organization and profile information] -. conditional .-> D
 G[Earlier screen-to-EM coupling] --> X
 X --> Y[DM-33b/c: tensor constraints and observable response]
 Y --> Z[Mass scaling, UV, clusters, cosmology]
```

Arrows are proposed dependencies, not derivations. No current experiment closes X. The relations between the OPH benchmark and SSV effective configurations are hypotheses.

| Pair / combination | Current compatibility | Required bridge |
|---|---|---|
| OPH-44 + OPH-45 + OPH-46 | Reported conditional compatibility | Recover original action, constraints, gauge transformations and actual repair/physical time distinction. |
| OPH-46 + DM-09 | Not shown | Tensorial local/stated-nonlocal covariant action; distinguish lapse/shift constraints and propagating TT modes from scalar static toy stiffness. |
| DM-09 + DM-10 | Same quadratic/adaptive toy family | Hessian about actual stable background, control of uniform ellipticity. |
| SSV-G15–17 + DM-32 | Direct reported reuse of revised vector model | Recover code, verify normalization and parameter history; independent reproduction. |
| DM-26/27 + DM-32 | Scaling target compatible as a question; not yet achieved | Weighted spectral density, not just lowest eigenvalue; physical relation scale, geometry and hierarchy. |
| DM-28b/c + emergent gravitational layer | Optional lower-layer comparison | No need to force microscopic repair to implement collective gravity. Native OPH only if using its actual geometry and typed evolution. |
| DM-25/30 + DM-32 | Both suggest richer substrate states; different constitutive models | Derive or map corresponding variables; identify conserved energy and what persists. Do not simply add external sources. |
| DM-31 + SSV-G16 | Negative scalar control and reported relational stability not contradictory | Distinguish continuum scalar dilation assumptions from discrete internal geometry and pinning. |
| DM-32 + common EM/matter geometry | Unknown | Identify effective metric from response; reciprocal matter/EM coupling and physical stress energy. |
| DM-22/23 + candidate DM-33 | Mandatory falsification controls | Derive UV safety and source dependence rather than fitting arbitrary suppression; preserve positive physical dynamics. |

## Candidate mathematical bridge (not executed)

Expand a single closed effective action around a stable composite background in physical metric perturbations h and internal organization coordinates ξ. Write the quadratic operator in block form:

`A = [[A_hh, A_hξ], [A_ξh, A_ξξ]]`.

On the physical constrained subspace, the retarded metric response could be extracted from

`A_eff = A_hh − A_hξ (A_ξξ)_ret^(-1) A_ξh`.

This is a formal Schur complement, not a proposed derived action. It requires properly defined constraints, gauge fixing/projectors, compatible dimensions, no double counting, boundary conditions, and a physically meaningful coupling block. In particular, a scalar proxy of a defect's net vector S is not automatically an energy–momentum vertex.

Minimum acceptable combined result: a stable physical spectrum, retarded causality, Ward identities/constraint propagation, source conservation, common metric for matter/EM, appropriate weak-field normalization, and a collective response distinguishable from GR with ordinary stress–energy sources. A cubic static response alone is not sufficient.
