# Reconstruction notebook

17 December 2026 · [Follow-up diagnostics](FOLLOWUP.md) · [Run instructions](../README.md#run-the-instruments) · [Comparison results](../results/README.md) · [Catalogue](INVENTORY.md)

Each name in the second column is an argument to `python3 run.py`. **Replay** runs surviving code. **Reconstruction** implements reported mathematics or a protocol afresh. **Control** tests a narrower statement. **Alternative** fills a gap with explicit choices. A single suite can contain more than one kind of evidence. The code and the recorded inputs take precedence over summaries. All quantities use the original model units unless indicated. Complex numbers in JSON are pairs of real and imaginary parts.

## Early gravity and three particles

Sources include the [gravity log](../archive/gravity/OPH_Gravity_Experiments_and_Results.md), [red team](../archive/gravity/OPH_Gravity_Red_Team.md), [repairs](../archive/gravity/OPH_Repairs_12_20_22.md) and [investigations 29–33](INVENTORY.md#three-body-follow-up). Dated conversation evidence is indexed in [RECOVERY.md](RECOVERY.md).

| IDs | Suite | Evidence and remaining limits |
|---|---|---|
| E001–005 | [geometry](../instruments/geometry.py), audit | Seam counts, fixed-volume deformation, the 5/33 movement rate and entropy arithmetic. Small counterexamples for sector weights, clock generators and hidden charges. These leave the physical entropy derivative open. |
| E006–009 | geometry, cube | Binary entropy, perturbed Gram geometry, area and clock normalization. The three inferred couplings differ. The action examples and kinetic bound test separate assumptions. |
| E010–012 | cube, geometry | Eight-site Schur reduction, free cone, conditional variance on the assumed density interval and the corrected same-state Hubbard test. No infinite-lattice interacting pole was isolated. |
| E013–017 | [cube](../instruments/cube.py) | Local excitation, early-time moments, memory, composition defects and coherent intensities in both spin channels. Inferred timing and distance convention below. |
| E018–020 | [fermions](../instruments/fermions.py), audit, packet, mirror | Open radial volumes, integer sixth-order coefficients and finite periodic evolution. The two signs are a diagnostic of the conflicting historical records. |
| E021–022 | fermions, audit | Zero-momentum reduction, exchange, resolvent comparison, Gram matrix, reference error and a conditional finite-spacing lower bound. The continuum exchange norm is independently sampled. Identifying every microscopic contraction remains open. |
| E023–029 | [continuum](../instruments/continuum.py) | Threshold detunings, diagonal scaling, Gaussian ratios, Pauli exclusion in the small box, Watson integral and angular multipliers. E024 and E026 test the detuned diagonal only. They leave helicity estimates and full Schur convergence open. |
| E030 | bound | Runs the supplied [interval verifier](../archive/gravity/oph30_verify.py) with its original subdivision and arithmetic assumptions. Scope is the operator in the [positivity note](../archive/gravity/OPH_Investigation_30_Positivity.md). |
| E031–033 | continuum | Radial quadrature tables, physical packet matrix elements, finite limit and square-root coefficient. Numerical agreement cannot establish the accompanying operator proofs. |

### Geometry, cube and memory

The carrier is the regular icosahedron with 12 unit vectors, 30 oriented edges and 20 oriented faces. Let D be its incidence matrix and L = DᵀD. The E007 reconstruction adds the difference of two incident edge Laplacians with coefficient θ. Normalize the rows of the three slow nonconstant eigenvectors, build the convex hull, then rescale its area to the reference volume. This recovers the tabulated slopes without assigning a physical area law to the construction.

For E010, label the eight vertices by three bits. Flipping bit j acquires the parity of all lower bits. This real π-flux convention gives A² = 3I. Use hopping A/16, on-site U = 1 and four up fermions occupying the negative band. Add one down fermion at vertex 0 for E013–017. The initial state, hopping gauge and signs are reconstructed from the surviving spectra and observables. There is no random state sampling.

Creation amplitudes and complex-conjugated removal amplitudes form columns Z. The generator K contains the addition Hamiltonian and the negative removal Hamiltonian in this real convention. In the stationary case, split off the response span. B acts in its complement and W couples the two subspaces. Solving BY = W gives C₀ = W†Y and C₁ = Y†Y. An independent full resolvent checks the reduction.

For two times use V = dZ/dt + iKZ and A⊥ = (I − ZZ†)V. Start R(s) = A⊥(s), evolve dR/dt = −iKR − ZV†R, then form Σ(t,s) = −i A⊥(t)†R(t). The orthogonal propagation uses RK4 with 16, 32 and 64 steps from 1 to 2. Composition defects use the midpoint and Frobenius norm. The E017 probe starts at site 1 at time 1. Reference rows precede excited rows. The observed spreading column fits the intensity-weighted RMS Hamming distance divided by delay. The four reported nearest-neighbor intensities match delay 4 and disagree at delay 2. Coherent intensity need not sum to one.

### Hopping convention and threshold

At fixed source coordinates, hold the propagation convention of the repairs fixed and change only the sign in the positive-direction Weyl hop ±iσⱼ/2. The positive sign reproduces the repaired E020 rows. The negative sign recovers the older phases, far echoes and weights and the E019 torus table. A spatial reflection would also move the sources. This comparison neither determines which historical program ran nor establishes a physical asymmetry.

The torus has 24,804 three-fermion basis vectors, 1,404 contact configurations and 52 contact vectors in the zero-total-momentum block. The test uses a complex spectral point and a seeded right-hand side (21). The E027 witness uses a 4³ box, a = 1/16384, γ = 1, an odd valley spectator and exclusion of coincident partners. The resulting contact weight is 1/32. For E031–033 the radial integral uses piecewise Gauss–Legendre nodes and symmetric quadrature weights. The stored refinements vary both support and order. The threshold value concerns a fixed packet, even when the full resolvent norm diverges.

## Electromagnetic branch and later OPH work

| IDs | Suite | Evidence and remaining limits |
|---|---|---|
| E033b, E034–037 | [response](../instruments/response.py) | E033b computes information from the reported conditional probabilities only. E034 evolves the polarization-preserving hopping model. E035 checks arrival arithmetic. E036 integrates reciprocal screen and light oscillators for both couplings. E037 tests the prescribed optical metric. |
| E038–041 | response | Radiation trace and flux, native quadrupole decay, five-site equilibrium and the anchored potential 35/198. No full cavity gravity calculation or proof that a derived potential is independently stored. |
| E042–043 | response | Exact 256-dimensional spin cube. Compares actual one-site trace distances with reported bounds and computes transient and stationary susceptibilities. The scalar attachment and general locality bound are outside this implementation. |
| E044–048 | [waves](../instruments/waves.py) | Edge/face evolution, the tensor divergence, gauge and divergence conditions on a five-term ansatz, a pure-gradient example and finite chart substitution. The E047 vector is illustrative. Its historical norm 353 remains unverified. E048 uses compatible displacements. |
| E049–052, E054 | [native](../instruments/native.py) | Receiver-clock stopping, classical and coherent transport and the two-qubit contact channel. The source preparation for E051 is ambiguous. |
| E053–061 | waves, native | Directional energy slopes, stress ambiguity, damping, twist, dispersion, constrained sectors, delayed instability and lattice momentum drift. These are finite witnesses for the summarized claims. |
| E062–070 | waves | Two-field locking and counterexample, a reversible update, velocity-dependent inertia, angular moments, balanced access and ensemble swaps. These controls leave selection by a microscopic law open. |
| E071A–C | waves | Alternative telegraph process for A and B. C reconstructs the exact two-step monodromy at four periods. |
| E072–074 | native | Single-edge Echo, memory selection rules, an isolated-cell clock and propagation scan, double-load count and adjacency cost. No complete federation evolution or event history. |
| E079 | clock | Replay of the historical [stationary exterior clock](../archive/audit/oph-stationary-field-replay/protocol.md) including overlap and changed preparation. The source has no calibrated gravitational mass in this test. |

**Protected spin response.** Use the cube edges once, staggered sign (−1) to the Hamming weight, spin exchange Sᵢ·Sⱼ − 1/4 and transverse term −εᵢ Sᵢˣ/4. The excited state is Z₀ applied to the ground state. Time averaging preserves coherence inside each degenerate energy block, grouped within 10⁻¹⁰. For χᵢⱼ = −i⟨[Xᵢ(t),Xⱼ]⟩, i is read and j is driven. An early summary labeled the table 10. The [ordering check](FOLLOWUP.md) and a later retrieval agree on **read 0, drive 1**, or χ₀₁. At t = 1 its difference is −0.621905. The other direction gives −0.406173. The stationary site-1 difference at t = 0.5 is +0.184973. Both directions are saved.

**Tensor test.** Sum the contraction of unit edge direction with each neighboring tensor difference. The 36 independent rows act on 60 symmetric traceless components. Of 24 admissible configurations, five constant and seven oscillating modes are individually preserved Laplacian eigenmodes. The latter have squared frequency 6. Projecting the Laplacian onto the allowed subspace closes the constraints at the cost of a nonlocal projection.

**Transport and clocks.** For E049, separate receiver-incident updates from all other transitions and sum the latter with a geometric series before each receiver tick. The 132 distinct ordered pairs fall into three shells. E050 uses the square-root transition isometry and a register swap. E051 uses a mixed probe, H = −(X₁ + X₂)/2 − g P⊗P and g = 32, 33. Either source X eigenstate matches the trace distances. The E052 Bloch-volume loss uses the occupied P state. The freely precessing mean-field control only tests preservation of unitarity.

E071 uses seed 71, independent symmetric initial signs, exponential waiting times in each unit cell and shared switch histories across channels. A takes 512 samples. B uses 160 blocks of 32 and population standard deviations. The infinite-rate control averages speeds. The original random generator and estimator remain unknown. E068 uses seed 68.

In E072 the integer matrix √2 W maps 9 blank load states into 90 memory states. An integer version of the generator checks the intertwiner and conserved classes. The chosen E073 clock lies in the coin-antisymmetric, |d| = 2 subspace with energies 32 and 33. It is prepared explicitly. Compare isolated one-load propagation at t = 2 for all 125 perfect matchings of the icosahedron. Twenty unordered pairs round to the reported 47.39% total variation. The example pair was selected after comparison. Its endpoints have no special historical status. The E074 count is a local constraint on strict writes.

## Time, inertia and the bridge

The [bridge reconstruction](../instruments/bridge.py) follows the Nov 14–15 time thread. Its dimensionless settings stay separate from the 12–15 packages. The [archived source index](INSTRUMENTS.md) gives the original programs.

| IDs | Suite | Method and scope |
|---|---|---|
| E101–102 | bridge | Unit normalized Gaussian, σ = 0.8. Solve the static deformation with the background strain added inside the nonlinear stress derivative. Use zero perturbation at ±32, adaptive collocation and a 4,097-point mass integral. The two nonlinear cases compare with their own unstrained baselines. |
| E103–104 | bridge | Linear oscillator period and two local clocks at strain 0.6. The bending coefficient is 0.2 + 1.5κ². The period test allows 0.01% against the earlier time-domain estimates. The calculation leaves the equilibrium background unspecified. |
| E105–106 | bridge | Static exponential lapse and light speed compared with the isotropic Schwarzschild expressions. The agreement graph is evolved with first- and second-order time equations. |
| E107–108 | bridge | Historical lower-bound arithmetic with unsigned cube eigenvalues. The signed E010 alternative is recorded separately. The 2 × 2 pole family uses centered differences on its lower energy branch. |
| E109–111 | bridge | Diagonalize the 1D Hubbard pair in a fixed total-momentum block for 8, 16, 32 and 64 sites. Check contact residue, group speed, curvature mass, a scalar shift and hopping-dependent bandwidth clocks. The acceleration test uses the low-momentum curvature and the particle count. |
| E112–114 | bridge12, bridge13, bridge14 | Replays from the bridge packages. Compare the generated CSV and JSON data including the frozen control. For E114, ignore only newly emitted start angle 0 and tail 130 where the reference omitted them. |
| E115 | slab, dm | Embedded harmonic slab and independent checks. Eight free and pinned stiffness errors must each be below 2 × 10⁻⁵. |

**Two consistency issues.** With the printed wave number 0.1885 the E101 restoring coefficient is 0.017565263, which misses the printed 0.01756 by slightly more than half a last digit. A possible commensurate value 6π/100 gives 0.017564444. This sensitivity test was added after observing the mismatch. The original point still fails. E107's four quoted bounds assume eigenvalues −3, −1, 1, 3. With the E010 hopping signs the spectrum is ±√3 and the lower bounds become 1.476134 and 1.582817. The unsigned calculation cannot be transferred directly to that signed source.

## Dark matter

The [November crosswalk](../archive/audit/experiment-crosswalk.md) describes exactly which tests survived as independent controls. The [registry](../archive/ledger/gravity-research-ledger/EXPERIMENT_REGISTRY.md) records which observations were only reported. See the [comparison files](../results/README.md) for the new runs.

| IDs | Suite | Method and scope |
|---|---|---|
| E201, E206–207, E213, E215–217, E224, E226–228 and b/c, E230–232 | [dm](../instruments/replay.py) | Replay of selected independent controls. Includes stiffness, spectral slopes, contact and defect tests, static profiles and thin-wall scaling. Several checks use only limiting coefficients. Drag, driven transients, all original trajectories and astrophysical normalization remain outside scope. |
| E229 | dm | Alternative variational family from the November verification package. |
| E202–205 | [scaling](../instruments/scaling.py) | Translating-field energy integral, signed source example, required stiffness and exterior mass convergence. No original six-source comparison. |
| E208–212, E214 | scaling | Variational radius, agreement curvature, lattice heat-kernel resolvent, reduced directional energy, zero modes and static change of frame. No adaptive mesh replay or dynamical protection claim. |
| E218, E222–223, E225 | scaling | Gaussian dilation, stress contraction, positive spectral exchange, discrete Yukawa equation and a response-preserving elimination example. |
| E219–221 | [collisions](../instruments/collisions.py) | New collision realizations with incomplete historical inputs. They test charge balance and sensitivity. They cannot certify the original remnant selection. |

**E203.** The signed source is proportional in vacuum to |∇Φ|² Φₜₜ + 4 Φₜ ∇Φ·∇Φₜ. For point sources on the x-axis at ±1 with axial velocities, probe (0,y,0). The common and opposing cases have factors y²−2 and y²−14. Choosing y² = 5.5 and a common normalization to match the reported ratio yields +14 and −34. This is a fitted example. At y = 1 even the common-motion sign differs. The original location remains unknown.

**E219–221.** Evolve a complex field with acceleration Δχ − [(1−|χ|²)² + 2Φ]χ. Both incoming packets have amplitude 2.1, carrier 1, orthogonal complex polarizations, a compact cosine-squared envelope, and initial time derivative from the inward traveling carrier at frequency √2. The latter choices and the reuse of the 1D amplitude in 3D are assumptions. Use centered differences, leapfrog and dt = min(0.1, dx/5).

| Case | Domain | Separation and half-width | Spacings | Final time |
|---|---|---|---|---|
| 1D | 960 periodic | 48 and 12 | 0.2, 0.1 | 400 |
| 3D | 84 × 48 × 48 | 30 and 10, transverse Gaussian σ = 6 | 1.5, 1.2 | 60 |

The 3D wave field uses a six-unit damping layer on the periodic grid. The quasi-static potential uses a periodic FFT, a removed zero mode and density |χ|². Compare no gravity, −4πG/k² and that kernel multiplied by 1 + 0.517486145/|k|, using lattice momenta and an assumed G = 10⁻⁴. The collective expression is an interpolation of the reported infrared limit. This prescription omits propagation delay and a relativistic stress source.

Nine samples per trajectory report intrinsic energy, gravitational interaction, total charge, left-half charge and a left-half rest-energy ratio that **includes outgoing radiation**. The old candidate-window estimator, exact pulse, parameter scan and finest meshes are missing. Half-box charge changes sign with refinement in the 1D run. Neither the reported binding nor its negation follows.

## SSV-only work

| IDs | Suite | Evidence and remaining limits |
|---|---|---|
| E302, E304, E306–307 | [structure](../instruments/structure.py) | Alternative 41-site pulse, pinned 3³ scalar Green function, local energy continuity and exact flatness test. Three sites switch in this pulse example. The first trial ruled out a single-site interpretation. |
| E305, E335–337 | structure, waves | Tensor mode count, centered-difference zero, double-curl dispersion and three vector copies. These checks leave the original light-deflection and transport simulations open. |
| E311–314 | structure | Boosted unit kink, prescribed wall stress, integrated Skyrmion trial energy and winding on a six-site ring. The 3D topological instability is outside the ring control. |
| E315–317 | structure | Isolated five-point simplex with κ = 1, then the full 75-dimensional tangent Hessian of the five-cell state at κ = 0.4. Reuse the archived DM-32 routines in a private module namespace. A new evolution restricts each cell to one tetrahedral angle for 80 units. Impulses ±v on adjacent cells add 4v². The final column gives the fraction of the final 200 samples dominated by the right-hand neighbor. Full unrestricted mobility remains open. |
| E330–332 | structure, screen | Fourier equilibrium energy for the normalized width-1.25 Gaussian on 128³, a global-scale null direction and the recovered screen replay at N = 5, 7, 9. No whole-mesh E331 evolution. |
| E430, E434–439 | history | Replay of the surviving history scripts. These are distinct from the structural series with overlapping numbers. |
| E501–505 | circular, direction, field, steering, write | Original package scripts run on fresh data. Only machine-readable data and specified assertions are compared. A blank steering trial sheet is excluded. |

## Source history and reproducibility

The historical OPH checkout was used to recover conventions. Reference points are [transport](https://github.com/FloatingPragma/observer-patch-holography/blob/ee398b5889353ca087dc6e29e8fcfa00c5c1f78b/model/physical_space_time/README.md), [moving pair](https://github.com/FloatingPragma/observer-patch-holography/blob/ee398b5889353ca087dc6e29e8fcfa00c5c1f78b/model/moving_bound_pair/README.md), [band clock](https://github.com/FloatingPragma/observer-patch-holography/blob/ee398b5889353ca087dc6e29e8fcfa00c5c1f78b/model/band_clock/clock.py), [Interval Echo](https://github.com/FloatingPragma/observer-patch-holography/blob/6bf94c39e82f255cdcab6e01a8593a3ba70c69d3/model/candidate_laws/interval_echo/SPEC.md) and [spherical memory](https://github.com/FloatingPragma/observer-patch-holography/blob/6bf94c39e82f255cdcab6e01a8593a3ba70c69d3/model/candidate_laws/contrast_memory_spherical_v1/law.py). These are dated reference snapshots. Exact historical revisions remain uncertain except where a protocol identifies one.

The runner verifies the archive before executing. It copies surviving programs or extracts code blocks into fresh directories. In E020 the malformed duplicate coupling assignment is removed only after matching both the broken and valid lines. An obsolete absolute output prefix in the embedded code is removed. The mirror experiment changes one sign in its own copy. The DM checks only execute the part of the old comparison script that reads newly generated controls. No experiment rewrites an archived file.

For package data the recursive comparison requires matching keys and lengths. Numeric comparisons allow absolute error 10⁻⁸ or relative error 10⁻⁶. Other tests specify tolerances in their code, typically half the last displayed digit with a small numerical margin, or an explicit discretization threshold. These are retrospective reconstruction criteria. Checks used to infer conventions are not independent predictions. Boolean assertions about a failed model can pass when the expected failure is observed.
