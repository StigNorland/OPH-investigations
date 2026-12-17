# SSV–OPH Experiment 12 | Inertia of a pair with a moving deformation

A two-particle Hubbard calculation with a dynamical classical field, and an independent traveling-wave calculation in its long-wavelength approximation. All reported quantities are from this experiment. The elastic law and its coefficients were selected for this test. The model is a polaron-like analogue of the SSV proposal.

## Microscopic calculation

Use the one-dimensional nearest-neighbor Hubbard ring with one particle of each spin, t=1/16, U=1 and lattice spacing and ℏ equal to one. Measure position in lattice sites and define scaled time τ = physical lattice time / 64, so numerical energies are multiplied by 64. In these units the undressed band-minimum mass is 1, equivalent to 64 in the earlier lattice units. Subtract the constant pair energy 64U. Add

    H_field + H_int = Σ [ M ṡᵢ²/2 + sᵢ²/2 + C(sᵢ₊₁−sᵢ)²/2 + g sᵢ Dᵢ ]

where Dᵢ counts double occupancy at site i. Use C=1 and g=0.85 in scaled energy units. The screen is a classical Hamiltonian degree of freedom with unit on-site restoring coefficient. Its equation is M s̈ᵢ = −sᵢ + C(sᵢ₊₁+sᵢ₋₁−2sᵢ) − g〈Dᵢ〉. There is no damping.

At rest find a localized stationary pair state self-consistently by alternating a shift-invert eigensolve targeting the repulsively bound band (shift −0.3 in scaled units) and the static field equation. The solution is an excited-sector preparation in the two-particle spectrum. The field is initially at rest. Give the pair center of mass a phase gradient exp(i q (x₁+x₂)/2). In the local coordinate chart for the packet this uses x₁+r/2, with signed relative coordinate r=x₂−x₁. Hold the field fixed or evolve it from identical initial data. Measure the particle center of mass and the centroid of s². Branch-cut effects are suppressed by localization of the dominant packet. Weakly occupied scattering components can wrap around the ring.

The unperturbed Hubbard time step is evaluated by exact exponentiation in total momentum and relative position. The elastic field propagates harmonically. A symmetric split step couples the two through the on-site interaction. The standard run uses 128 sites, |r|≤5 and Δτ=0.05. A joint refinement uses 192 sites, |r|≤8 and Δτ=0.025. The largest impulse q=0.03 is small compared with the Brillouin-zone scale. The inferred transport mass is 64 q divided by the fitted center velocity over τ=300–600. It is a finite-window measurement. It does not determine an exact discrete-lattice pole curvature.

| Case | q | Pair displacement at τ=600 | Field displacement | Mass from motion |
|---|---:|---:|---:|---:|
| Frozen | 0.0300 | −0.0124 | 0 | — |
| Moving, M=250 | 0.0300 | 8.9651 | 9.0429 | 127.35 |
| Moving, refined | 0.0300 | 8.9648 | 9.0296 | 128.57 |
| Moving, M=250 | 0.0150 | 4.5584 | 4.5272 | 126.64 |
| Moving, M=250 | 0.0075 | 2.2911 | 2.2623 | 126.58 |
| Moving, M=125 | 0.0075 | 3.0072 | 3.0148 | 95.75 |
| Moving, M=500 | 0.0075 | 1.5220 | 1.5407 | 189.72 |

The frozen pair centroid ranges from −0.388 to +0.479. The zero-kick mobile control moves by less than 3×10⁻⁹ sites. The probability of double occupancy stays above 0.9997 in the main mobile run. The static equation contains no M, giving identical starting data across the three field-inertia choices. This distinguishes field inertia from the depth of the initial well. The norm drift in the refined run is below 4×10⁻¹¹; the maximum absolute energy drift there is 4.5×10⁻⁷ in scaled units. Small scattering populations, finite cutoffs and finite fitting time limit accuracy.

## Traveling-wave curvature

Replace the bare pair dispersion about K=π by its quadratic term and double occupancy by the normalized envelope density ρ=|ψ|². The scaled energy functional becomes

    H = ∫ [ |∂ₓψ|²/2 + g sρ + M(∂τs)²/2 + s²/2 + C(∂ₓs)²/2 ] dx.

For a traveling localized solution with center velocity v, use the matter phase gradient v and field velocity −v∂ₓs. Stationarity of H−vP gives [1−(C−Mv²)∂ₓ²]s=−gρ and a stationary Schrödinger equation in potential gs. The traveling solution has total momentum P=v[1+M∫(∂ₓs)²dx]. Consequently the dimensionless low-velocity mass is 1+M∫(∂ₓs₀)²dx. The extra kinetic energy comes from changing each local field value as the profile passes. The formula uses a field kinetic term put into the model. It measures how much of that inertia the moving pair acquires.

The stationary packet has RMS radius 2.94 sites. For M=250 the analytic expression evaluated on the numerical profile gives 122.11984 in lattice mass units. Re-solving on a larger and finer grid gives 122.11993. Computing ΔE and P directly along the moving solutions yields P²/(2ΔE) in the same lattice mass units of 122.384, 122.185, 122.136 and 122.124 at scaled velocities 0.008, 0.004, 0.002 and 0.001. This is curvature of the continuum traveling branch. The lattice kick estimate near 126.6 differs by about 3.7%.

Independent split-step envelope trajectories show comparable co-motion. The mobile pair moves 9.282 sites; the field moves 9.315. A finite-time far-field diagnostic measures field kinetic energy plus excess elastic energy beyond 20 sites from the pair, after subtracting a translated equilibrium field from the displacement and gradient terms. At τ=600 the diagnostic is 1.15% of the applied kick energy (0.62% at half kick). This diagnostic omits field energy still near the pair and energy carried by matter. It is not a total radiation budget. The stationary-branch curvature exists independently of transient emission.

## Interpretation

The dynamical deformation supplies additional inertia in the chosen model. A deformation held fixed instead confines the pair over the observation window. The change from 64 to roughly 125 is parameter-dependent. Neither the field kinetic coefficient nor the double-occupancy coupling is derived from OPH. A lone particle has zero double occupancy and cannot source this field by this coupling. No universal clock, gravity or relativistic rest-mass result follows. Polaron effective-mass analyses provide related precedents, for example Feliciangeli, Rademacher and Seiringer, Journal of Physics A 55, 015201 (2022), https://doi.org/10.1088/1751-8121/ac3947.

## Reproduction

Python 3 with NumPy, SciPy and Matplotlib. Run from this directory. A single BLAS thread keeps small-matrix overhead low.

    OPENBLAS_NUM_THREADS=1 python experiment12.py
    OPENBLAS_NUM_THREADS=1 python hubbard12.py
    python make_figure.py

The two JSON files contain summary measurements. CSVs include observations every two scaled time units. The PNG plots the microscopic trajectories.
