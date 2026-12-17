# Reusable results and controls

“Established” here means a conditional mathematical result or a specified control, not a validated theory of gravity. A result marked reported still needs independent reproduction. See the registry for evidence tags and the checks directory for limited fresh verification.

| Result | Scope | Dependency / warning |
|---|---|---|
| Newtonian / GR weak-field controls | Physical benchmarks, not SSV predictions | Spherical exterior potential −GM/r; metric potentials Φ and Ψ; GR light deflection 4GM/(bc²). Scalar clock-only model gives half if spatial curvature omitted. |
| Conservative waves compatible with agreement (OPH-44) | Reported effective model | Compatibility is not proof that repair produces physical time or waves. |
| Constraint-preserving tensor oscillations (OPH-45, SSV-G05) | Reported conditional tensor model | Recover constraints and stencil; do not invent extra spin modes or suppress scalar constraints. |
| Einstein free kinetic structure (OPH-46, SSV-G05) | Conditional massless spin-2 result | Lorentz, gauge and locality assumptions; no nonlinear gravity or universal physical source derived. |
| Quadratic agreement Hessian | L=DᵀWD; cycle offsets do not change Hessian | DM-09, 28; L positive for positive weights. A stationary residual need not affect susceptibility. |
| Positive network spectral response | K=k²/(1+R), R=⟨B,(L+a²k²)⁻¹B⟩ | DM-06–07,09,12–15,26. Assumed gravity-to-network coupling; static scalar reduction. |
| Spectral threshold | d_s=1 gives R~1/‖k‖ for suitable probe weight, hence K~‖k‖³ | DM-09,26; not enough to count modes; a gauge-invariant probe can suppress the singularity. |
| Cumulative series constraint | E_min=H²/(2N) for N equal independent residuals with fixed sum H | DM-27. A single cycle is not an entire connected graph; DM-28 demonstrates the distinction. |
| Icosahedral control | 12 vertices, 30 edges; graph cycle rank 19, spherical harmonic 1-cycle rank 0 | DM-28b. Fresh graph-only check in `checks/control_results.txt`. Not native typed OPH simulation. |
| Local agreement integration | (1−ℓ²∇²)u=d yields Yukawa smoothing | DM-25/30. Local equilibrium can span vacuum; finite correlation length and explicit scale. |
| Source-profile distinction | Same exterior Φ does not imply identical hidden internal state | DM-30 exact uniform sphere Yukawa solution; conditional extra degree of freedom. |
| Stable relational defects | Reported SSV-G15–17 positive Hessians; mobility caveats | Need source files. Discrete graph local minimum not continuum proof. |
| Composite binding and softening | Reported DM-32, unchanged microscopic γ | Could be dark to gravity; near-zero modes may be gauge/symmetry/numerical. Need full spectral weights and size scaling. |
| Finite harmonic extension | Free K=Ak tanh(kH), pinned K=Ak coth(kH) | SSV–OPH bridge 15. Solver recovered and rerun as a limited check. |
| Persistent coupling to EM | Reported conditional cross-layer toy mechanism | Need derive common metric, reciprocal backreaction, evidence recovery. |

## Key calculation to carry forward

For a self-adjoint positive Hessian L and a physical probe B, define its spectral measure ν_B(A)=⟨B,P_L(A)B⟩. Then

`R(k)=∫ dν_B(λ)/(λ+a²k²)`.

If the density near zero is `C λ^(-1/2)` with nonzero C, the integral is asymptotically `π C/(a |k|)`, giving cubic stiffness in the specific DM network model. A gap estimate alone is insufficient. If B vanishes on soft modes, the measure can be regular even if the unweighted spectrum is singular. A zero mode with finite weight instead produces k^-2 in R and must be treated separately.

The physical metric, actual matter/EM vertex, units, normalization and full retarded tensor action remain missing. No combination of the above facts currently derives the observed dark matter phenomenology.
