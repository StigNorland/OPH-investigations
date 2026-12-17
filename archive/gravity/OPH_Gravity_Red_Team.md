# Red-team audit of all 22 OPH gravity investigations

**Prepared for Stig Norland — 10 November 2026**

## Verdict

Several numerical results survive independent reconstruction. The record does not establish emergent gravity, a universal responsive metric, or a complete interacting three-body continuum theory. Its strongest defensible contributions are narrower: counterexamples to particular readouts, finite-system response calculations, a useful contact-space reduction, and a bounded model exchange operator.

The audit found important missing premises and overinterpretations, rather than a wholesale numerical failure. In particular, the finite radial spectra, the sixth-order interaction contrast, some moving-pair eigenvalues, and the cutoff exchange norm were independently reproduced here. Other numerical tables remain unverified, not disproved.

**Most important changes before presentation:**

1. Treat the 22 items as distinct analytical tests and simulations on several source models, not as 22 independent confirmations of one gravity mechanism.
2. Resolve the state and clock conventions in Investigation 12 before presenting the centered and uncentered spectral conclusions together.
3. Specify the momentum-dependent phase convention and reference normalization in Investigation 20; otherwise its localized packet and echo are not reproducible from the stated prescription.
4. Present Investigation 22's numerical positivity as a statement about its explicitly written cutoff operator. Establish its derivation from the complete contact operator separately.
5. Restore missing definitions in Investigations 1, 10, 14–17. A remembered decimal with an undefined observable is not an auditable result.

## What was actually checked

The input was the attached `OPH_Gravity_Experiments_and_Results.md`, including its explicit limitations about reconstructed history. I read the three current primary source files listed below, rebuilt the radial one-body operator at three sizes, rebuilt the two- and three-fermion periodic-lattice hopping operators, evaluated selected moments and eigenvalues, and independently integrated the stated exchange kernel. The executable Python and numerical output are embedded at the end of this report.

The original simulation code for the 22 investigations was not supplied. This is therefore a complete claim-by-claim audit with targeted independent calculations, not a complete rerun of every historical simulation. Current repository files cannot establish which historical revision was used.

### Independent checks obtained in this audit

| Check | New result | Comparison with record |
|---|---:|---|
| Exact entropy expression | 2.422811832608 | Matches 2.422812 |
| 27-site radial origin weight | 0.999633833771 | Matches |
| 125-site radial origin weight | 0.999633856116 | Matches |
| 343-site radial origin weight | 0.999633856114 | Matches |
| Radial gaps, 27 / 125 / 343 sites | 63.39320308 / 63.37267074 / 63.37246953 | Match |
| Largest periodic two-body eigenvalue, hopping units | 3.324417683346 | Matches 3.324418 |
| Next periodic two-body eigenvalues | 3.188960983950, threefold in computed sample | Match stated next energy; momenta not independently assigned |
| Sixth moment, coupling 0.5 / 1 / 2 | 0.0625 / 0.25 / 1 | Matches `u²/4`; all lower moments cancel |
| Sixth moment, `u=1.14226676` | 0.326193337750254 | Matches `u²/4` to approximately 3×10⁻¹⁴ |
| Exchange norm, 8 quadrature nodes per axis | 0.002049573748 | Matches reported convergence |
| Cutoff inverse lower-bound arithmetic | 0.068850886564 | Matches |
| Claimed finite-spacing lower-bound arithmetic | 0.067386042814 | Matches arithmetic; prerequisites still required |

The moment calculation uses floating-point sparse arithmetic, including exactly representable entries for the dyadic-coupling controls. It corroborates the claimed polynomial; it is not a replacement for a symbolic proof at arbitrary coupling. The exchange quadrature reproduces the explicitly written kernel, not its claimed derivation from OPH.

## Per-investigation verdicts

| Investigation | Audit disposition |
|---|---|
| 1 | Arithmetic checks; entropy definition and admissible variation need restoration |
| 2 | Counting argument sound under the specified sampling rule |
| 3 | Sector-offset ambiguity sound under sector-preserving dynamics |
| 4 | Discrete-time generator ambiguity sound; continuous-time claim must be restricted |
| 5 | Valid restricted-readout counterexample; no universal gravity no-go |
| 6 | Entropy calculus sound; gravitational identification remains an assumption |
| 7 | Candidate-area diagnostic, not a determination or refutation of physical G |
| 8 | Metric-density algebra sound; missing dynamical and normalization assumptions |
| 9 | Conditional geometry and operator inequalities sound |
| 10 | Schur-complement logic sound; signed adjacency and physical interpretation need care |
| 11 | Moment inference sound; does not determine low-energy poles |
| 12 | Major state/clock consistency question; strongest theorem claims need their proofs |
| 13 | Local-density response plausible and scoped; spin-coherence assumptions needed |
| 14 | Plausible endpoint expansion; P and time conventions must be explicit |
| 15 | Reported memory evidence, numerically unverified here |
| 16 | Reported channel contrast, numerically unverified here; unequal response is not unequal geometry |
| 17 | Observable definitions incomplete; propagation-speed conclusions unsupported |
| 18 | One-body numerical result independently reproduced; full-response conclusions remain limited |
| 19 | Sixth-order contrast independently reproduced; finite scattering test survives |
| 20 | Some eigenvalues reproduced; packet and projection protocol underdefined |
| 21 | Contact reduction and reference kinematics survive; not interacting continuum convergence |
| 22 | Written cutoff operator reproduced; full source-to-continuum interpretation unestablished |

## 1. Native entropy, seams, and fixed-volume stationarity

**What survives.** The exact logarithmic entropy evaluates to the stated decimal. Equal values for regions with 10 and 18 crossing seams defeat an exact proportionality between those two particular observables, provided both entropies use precisely the same convention. The displayed metric has unit spatial volume density and transverse area density `exp(-2z/3)`. The generalized-entropy derivative is negative if the claimed thermal derivative is negative.

**Attack.** “Edge entropy” requires the underlying algebra, distribution, and entropy prescription. Bare region entropy, algebraic edge entropy, crossing-read entropy, and renormalized generalized entropy are different quantities. Two equal entropies cannot exclude a leading area law with corrections. Nor is an arbitrary fixed-volume metric deformation necessarily among the admissible variations of the proposed equilibrium law. A coordinate box is not automatically a geodesic ball; a thermal cavity is not automatically the vacuum reference required by a small-ball argument.

There is also a useful diagnostic for the missing state-space definition: if `n0,n1` were binary and the symmetric joint distribution were fixed by the displayed `m,c`, then `p00=2/5`, `p10=p01=5/18`, and `p11=2/45`. Its Shannon derivative with respect to m would be `ln(36/25)`, not `ln(8/25)`. This does **not** establish an error in the native nonbinary model. It establishes that the formula cannot be checked from m and c alone without the actual distribution and degeneracies.

**Repair.** Restore the state space, entropy functional, allowed variations, boundary conditions, and thermal ensemble. Keep the result as a restricted counterexample until those are explicit.

## 2. Continuing native movement

**What survives.** For two distinct occupied ports among twelve, there are `C(12,2)=66` configurations. Exactly `2×10=20` have one occupied endpoint of a fixed seam. A fair resampling gives `5/33`. Under stationary uniform sampling, linearity of expectation gives `5N/33` without requiring independent successive moves.

**Attack.** State-dependent seam selection could bias that probability. A stationary distribution does not establish mixing, unique equilibrium, physical transport, or a physical time per update. Constant quadratic cost does not imply zero physical energy, and continuing activity does not establish a maintenance-energy cost.

**Repair.** Specify the scheduler and physical observable. Retain this as a Markov-chain activity calculation; its gravity relevance is presently conceptual.

## 3. Sector weights and energy

**What survives.** Both weight vectors normalize. Doubling the relative sector-1 weight changes its inferred Gibbs energy relative to sector 0 by `-ln(2)/beta`, with fixed degeneracies and temperature convention. Sector-preserving dynamics can leave sector weights unspecified.

**Attack.** Changing the equilibrium state is not a counterexample to a theory that independently specifies the Hamiltonian, chemical potentials, or preparation. Modular energy `-ln rho` is reference-dependent by construction. A relative-entropy increase with zero modular-energy increase can simply be an entropy decrease: `D=Delta<K>-Delta S`. It supplies no particle or mass criterion. The 1.8258612 control has insufficient state information to audit.

**Repair.** Name exactly which inputs are held fixed and whether the sector weights are supposed to be predictions. Preserve the non-identifiability result without promoting it to an energy inconsistency.

## 4. Protected memory and generator ambiguity

**What survives.** With `P-=(I-X)/2`, `exp[-i(2n+1)pi P-]=X`. The threefold gap example is correct. States with identical reduced density matrices are indistinguishable by observables confined to that reduced algebra.

**Attack.** These Hamiltonians agree at the specified stroboscopic times; they disagree at generic intermediate times. A known continuous one-parameter group fixes its generator, subject to an irrelevant identity term for observable evolution. The example demonstrates a missing continuous clock specification, not ambiguity after the full continuous dynamics has been supplied. Appending an unobserved protected factor demonstrates incompleteness of that readout, not necessarily of OPH's full physical algebra.

**Repair.** Replace any assertion of identical “dynamics” with identical sampled evolution, and identify the allowed observer algebra.

## 5. Geometry distinguishing energy from information

**What survives.** The modular-energy differences follow immediately from the two eigenvalues. For the coherent superpositions, the energy difference is `2 Re(exp(i phi)<A|H|B>)`; it equals 1 when the phase aligns a matrix element of magnitude 1/2. A readout depending only on the common origin parity cannot distinguish those states instantaneously.

**Attack.** A local parity measurement is not supposed to determine global energy in a generic local field theory. Two states with the same readout at one time may have different subsequent readout histories. A gravity argument would need the entire proposed geometric state and its dynamics to be identical, not only one instrument output. The superpositions also need not be stationary eigenstates or equal-momentum mass eigenstates.

**Repair.** State the actual conclusion: this particular instantaneous parity-to-Gram map is not a complete encoding of total energy. Test the whole causal readout history before claiming a missing physical backreaction mechanism.

## 6. Same-source entropy and response

**What survives.** The entropy derivative and the stationarity condition are correct algebra. `S''=-1/[q(1-q)]`. The required area response is obtained by imposing generalized-entropy stationarity.

**Attack.** That imposed equation does not derive an area law. A family of statistical mixtures can change entropy without representing a family of equilibrium physical geometries. All other work terms and conserved quantities must be fixed consistently. Crossing density alone does not determine entropy per crossing, physical area normalization, or Newton's constant.

**Repair.** Specify the allowed state family and the independently derived geometric observable. Treat the displayed area derivative as a target, not a measured response.

## 7. Gram-derived physical area

**What survives.** The reported inferred-G values agree with their stated ratio within displayed precision. Evenness implies vanishing first derivatives. A normalized Gram matrix removes individual vector lengths and by itself does not fix absolute physical scale.

**Attack.** Flat chordal faces and spherical geodesic faces are different metric constructions. Their disagreement demonstrates missing interpolation choices; it does not refute a physical area prescription that selects one. The q-dependent inferred G also depends on that choice and on how fixed volume is imposed. No quadrature or finite-difference errors are supplied for the second derivative.

At `q=1/2`, the first-order ratio is 0/0, but the second-order test is available. Since `theta'=-6/25`, the displayed `A_V''(theta=0)=0.12235712` gives `A_qq≈0.00704777`. Since `S_qq=-4`, second-order stationarity would require `G≈0.000440486`. This is a conditional calculation from the reported curvature, not a derived Newton constant. Thus “undetermined” is correct at first order only.

**Repair.** Supply the embedding, faces, scale, volume-rescaling rule, convergence errors, and second-order comparison. Do not infer a universal physical coupling from an arbitrary reconstruction.

## 8. Action-derived metric

**What survives.** In four dimensions, for a nondegenerate symmetric Lorentzian density C, `det C=det g`, yielding the displayed metric formula. The frequency scales as `gamma^(-1/2)` when the temporal kinetic coefficient changes with spatial stiffness held fixed.

**Attack.** The formula assumes a local second-order scalar action with the stated density weight and signature. It does not establish that a memory kernel or first-order fermionic response belongs to that class. A field rescaling changes action normalization, and a conformal rescaling preserves the characteristic cone while changing area. Physical rods and clocks require a common calibration across probes.

The two-seam refinement bound is specific to its normalization and support scaling. Keeping a fixed physical-size source, scaling its coupling, or allowing a growing number of affected seams changes the limit.

**Repair.** Derive the full principal kinetic density and continuum identification maps, including units and probe normalization. Label the refinement result by its precise source scaling.

## 9. Area from action and temporal response

**What survives.** For positive mu and positive definite two-dimensional stiffness a, inversion gives the displayed area and volume densities. For positive B with `B<2I`, functional calculus gives `B^-2>I/4`; together with `W*W=I/4`, the `C1>I/16` bound follows.

**Attack.** A change in the coefficient of frequency is generally a wavefunction or quasiparticle normalization effect. Physical velocities require both temporal and spatial coefficients after consistent field normalization. The eight-site system does not provide a continuum principal symbol, and the metric ansatz does not follow from the matrix inequality.

**Repair.** Preserve the operator inequality. Compare poles or normalized dispersion derivatives rather than treating the temporal coefficient alone as a clock rate.

## 10. Full retarded response

**What survives.** Expanding the Schur complement at large and small frequency gives the reported signs. If `W*W=I/4`, write `V=2W` as an isometry. Compression of the positive operator `B^-1` implies `V*B^-2 V >= (V*B^-1 V)^2`, hence `C1>=4C0^2`.

**Attack.** The adjacency A must be specified. If it were the ordinary unsigned cube adjacency, its minimum eigenvalue -3 would give `lambda_min(C0)≈0.331579`, contradicting `C0>I/3`. A signed pi-flux/Clifford cube can instead have eigenvalues ±sqrt(3) and avoid this contradiction. The surrounding record mentions signed hopping, so this is a notation ambiguity to resolve, not a proven numerical error.

Also, `Z_eff=I+C1` is an inverse-propagator coefficient, not directly the conventional quasiparticle pole residue. The residue involves its inverse on the relevant eigenmode. An expansion around zero requires analyticity there and need not describe an actual propagating pole.

**Repair.** Publish A, B, W, the reference state and analyticity domain. Call the result channel-dependent effective response, reserving “geometry” for a derived common characteristic structure.

## 11. Real-frequency principal symbol

**What survives.** A positive scalar spectral measure with nonzero variance is not a single delta function. The free Weyl determinant has the stated form.

**Attack.** A few spectral moments do not locate poles or determine the low-frequency principal symbol. Spectral weight can migrate to arbitrarily high frequencies while contributing a finite second moment. For example `(1-epsilon)delta_0+epsilon delta_(1/sqrt(epsilon))` tends weakly to a sharp line but retains asymptotic variance 1. Therefore finite-spacing moment variance alone cannot rule out a sharp continuum low-energy limit.

The scalar-density moment form additionally assumes the spin/state symmetries that remove matrix-valued local coherences.

**Repair.** State the convergence topology and frequency-tail bounds. Obtain a real-frequency resolvent estimate or spectral-measure convergence on the target energy window.

## 12. Centered and uncentered Weyl poles

**Major consistency test.** If `[H,N]=0`, `K=H-mu N`, and the same state is used, then for an annihilation field

`c_K(t)=exp(i mu t)c_H(t)`.

Consequently the retarded functions differ by an exact frequency translation: with the usual `exp(i omega t)` Fourier convention, `G_K(omega)=G_H(omega+mu)`. Centering by a number operator cannot by itself remove interacting broadening in the same state. If the centered limit is exactly free, the same-state uncentered response is the correspondingly shifted free response when the finite shift survives the limit.

**This is not an unconditional contradiction in the record.** H and K may select different grand-canonical ground states. If they do, the state change must be explicit and the limiting states compared; the frequency-translation argument cannot identify their distinct ground-state correlators. The excerpt does not establish which case applies. The claimed logarithmic coupling range also needs its actual theorem and convergence hypotheses.

**Residue bound.** Mean `U0/2` alone does not imply zero-atom weight at most 1/2. Using both limiting moments, mean `U0/2` and second moment `U0²/2`, Cauchy–Schwarz gives `mu² <= (1-Z0)m2`, yielding `Z0<=1/2`. Moment control in the limit is part of this argument.

**CPT qualification.** A finite-density or chemical-potential state need not have particle/antiparticle spectral symmetry about the arbitrarily selected zero frequency. Failure of that symmetry is not automatically a violation of a microscopic CPT theorem. Specify the antiunitary, its action on the generator and state, and the physical frequency origin.

**Repair priority: high.** Resolve the exact same-state identity first. Restate the continuum claims only after the state and chemical-potential conventions are fixed.

## 13. Localized change

**What survives.** A single hopping amplitude of magnitude 1/16 gives a neighboring-site probability `t²/256` at leading order for the stated initially empty spectator channel. The three-neighbor origin loss follows. An onsite Hubbard interaction produces a density-dependent first moment.

**Attack.** The displayed diagonal-spin Hartree moment is not valid for arbitrary spin-coherent states: local opposite-spin coherence can contribute off-diagonal entries. The state must have the asserted spin-number symmetries. The equality `gamma_0|G>=c†_0down|G>` requires `c_0down|G>=0`; normalization depends on that same premise.

A local fermion creation operator is odd under parity; its mathematical state preparation is legitimate in a sector calculation but an operational protocol needs a fermion reservoir or a parity-preserving preparation of system plus apparatus. Lieb–Robinson bounds constrain propagation tails, not an exact relativistic front.

**Repair.** Supply the ground-state occupation and spin symmetries. Keep the result as a localized interacting response, without interpreting a Hartree term as curvature.

## 14. Two-time expansion

**What survives.** The structure is consistent with an endpoint-time Taylor expansion and a density-variance memory term. If `P=diag(p_x)`, then `Tr(P-P²)=1-sum p_x²`; the preceding short-time probabilities give `3T²/128` as reported.

**Attack.** P cannot mean an arbitrary one-particle projector: a pure one-particle density matrix stays idempotent under free evolution and would give `P-P²=0`. It must be defined as the diagonal local-density object (or the precise alternative used). Endpoint time and Wigner center time have different derivative expansions; the `iU dot P` term and signs depend on which is meant.

The coincidence value does not determine the entire memory kernel. Local instantaneous hopping can coexist with a nonlocal effective inverse after other variables are eliminated.

**Repair.** Define F, P, the causal convolution and time convention, then derive the expansion directly from CAR commutators. Do not substitute a covariance slogan for that derivation.

## 15. Complete two-time kernel

**What survives provisionally.** Nonzero composition defects and a nonzero reconstructed memory kernel are compatible with an interacting projected response. The free control and Volterra residual are relevant checks.

**Attack.** Composition failure is expected for a projected correlator even though the full many-body propagator obeys exact composition. It identifies eliminated degrees of freedom, not fundamental non-Markovian dynamics or geometry. Sector dimensions do not specify their particle labels, basis signs, or Hamiltonians. A 0.04% residual can coexist with a large reconstruction error if the inverse problem is ill-conditioned.

**Repair.** Provide the defect norm, all sector labels, reconstruction equation, causal discretization and conditioning. Validate by forward reconstruction on independent time points and refinement, including spatial off-diagonal entries. Numerical values remain unverified in this audit.

## 16. Both channels in one state

**What survives provisionally.** Ground subtraction is necessary and the reported down-channel entry converges roughly quadratically with time-step halving. Both channel contrasts can be nonzero without being equal.

**Attack.** Different self-energies are not a violation of universal gravity: different probes can have different interactions, dispersive corrections and residues in the same metric. Conversely, any pair of nonzero responses is not evidence of a universal metric. Frobenius norms depend on basis normalization and dimension; compare physically matched quantities. Refinement at one entry does not certify the entire kernel.

**Repair.** Extract common on-shell principal coefficients after field normalization, and distinguish them from channel-specific terms. Restore the missing defect time labels and all source matrices. The reported kernel tables were not rerun here.

## 17. Wave-packet propagation

**What survives provisionally.** The stated blind-spot identity would be a useful selection-rule control if proved for the actual source. The normalized ratio R² is a coherent-response spreading measure.

**Attack.** `|F|²` for an anticommutator response is not generally a position probability for a prepared particle. Conditioning on surviving coherent amplitude can change R² without changing any signal velocity. The second diagnostic's definition and one table's time label are missing. That prevents quantitative interpretation, even if the decimals were copied correctly.

An eight-site system has no controlled long-wavelength propagation regime. Its spin-dependent intensity loss and spatial interference cannot establish a cone shift or time dilation.

**Repair.** Restore time labels and the exact diagnostic, verify the blind-spot identity algebraically, and formulate an operational preparation/detection probability. Avoid speed claims based on these tables.

## 18. Enlarged radial source

**Independent result.** Rebuilding the exact source's radial mass texture and Weyl hopping reproduced all three origin weights and gaps. The computed zero-space residuals were approximately `4.6e-14`, `6.1e-14`, and `1.3e-13` for 27, 125, and 343 sites. This numerical result survives the audit.

**What the primary source actually guarantees.** The two zero modes arise with a supplied radial mass profile. The interacting bound uses `||W||=UV/4`, which grows with volume; the proof explicitly does not give a fixed-U volume-uniform interacting gap. Its strong-mass condition does not provide a fixed-mass small-spacing limit.

**Attack.** Localization in a prescribed texture is not autonomous formation or self-gravitation. The first moment is onsite partly because the contact interaction is onsite; it does not exclude higher-order momentum-dependent self-energy. The first-moment test operator is a diagnostic, not a systematically bounded approximation to the complete retarded dynamics. Its probability difference below `1e-14` needs an absolute numerical error floor and a symmetry analysis before interpreting it as physical suppression.

**Repair.** Preserve the reproduced spectrum and distinguish four objects: prescribed source, low-state approximation, exact moment, and diagnostic one-body evolution. The later three-body conclusions cannot be imported back into this different radial model without a bridge.

## 19. Independent spectator and pair transfer

**Independent result.** I reconstructed the full 24,804-dimensional three-fermion hopping operator with `h_x,x+ej=i sigma_j/2` in hopping units, periodic L=3, and onsite contact. For the stated near/far preparation, interaction-subtracted moments through order five vanish. The sixth equals `u²/4` at u=0.5, 1, 2 and the quoted critical u. Multiplication by `(i tau)^6/6!` gives `-u² tau⁶/2880`. This finite-model coefficient survives.

**Attack.** This is an amplitude difference between postselected joint transitions, not a direct propagation speed or force. Periodic size three has short wraparound paths, so the order-six onset need not survive a larger box or another observable. The spectator is dynamical, not a static external field. The infinite-lattice two-body error bound does not bound this finite three-body calculation.

**Repair.** Present the coefficient as a finite-system interaction/exchange identity. Check larger periodic sizes or open boundaries if claiming spatial range or causal onset. The finite-time probability table was not independently rerun here.

## 20. Three-particle bound band

**Independent result.** The largest two-body eigenvalue and the next three computed eigenvalues match the first two reported energy levels. This confirms part of the finite spectral table, not all momentum labels or the dynamical tables.

**Major missing specification: phase gauge.** A normalized eigenvector is only defined up to `exp(i chi_K)`. Thus `sum_K |phi_K>/sqrt(27)` is not a specified localized packet until chi_K is fixed. Arbitrary eigensolver phases alter the real-space packet and near/far overlaps. The OPH moving-pair source explicitly fixes the bound vector by positive overlap with its contact vector. The finite simulation should state the corresponding convention and show its localization profile.

**Reference normalization.** Antisymmetrizing an independently evolved interacting pair with a spectator can have a time-dependent norm. Its norm must be tracked and the reference normalized at each time if `|A|²` is called an echo probability. The phase convention of the reference evolution must also be fixed; arbitrary time-dependent global phases would change the quoted phase shift.

**Projection issue.** For the 1,458 nonorthogonal generating vectors B, the projector is `B(B*B)^+B*`. Report its rank, singular values, cutoff sensitivity and idempotence. Wedge states with one bound pair are a useful channel trial space but are not an exact asymptotic atom–dimer projector in a tiny box. Free-control states at U=0 must be specified, since the interacting bound state does not remain an isolated free bound band.

**Interpretation.** The initially nonzero overlap already explains immediate contact-induced phase changes. Near and far are only one and sqrt(3) lattice spacings apart on this torus. Echo loss, leakage and phase shifts do not isolate geometry.

**Repair priority: high.** Reproduce the tables with a documented contact-overlap gauge, normalized reference and stable projector. Until then the spectral finding is stronger than the dynamical claims.

## 21. Three-body continuum reference and contact reduction

**What survives.** Expanding the displayed spectator energy gives `q²/2`; the center-of-mass algebra gives `Ptotal²/6+3ell²/4-gamma²`. A conservative `a²|q|⁴/3` error is consistent with sine and square-root remainder bounds on the stated compact domain. Combining independently identified pair/spectator reference evolutions gives a reference-channel estimate, not a three-body interaction estimate.

The projector statement `D²=D` is correct for exactly three fermions and two spin modes per site. The resolvent formula has the correct sign for `J=J0-U C*C`, whenever the displayed inverses exist. The contact dimensions are correct: `2V(V-1)=1404`, and 52 per momentum at V=27.

**Required qualifications.** The contact coefficient space must exclude the forbidden same-site spectator direction or retain its redundant coordinates with the correct metric. The identity operator cannot be silently moved between these representations. Poles outside the free spectrum and scattering inside continuous spectrum require different arguments; the finite resolvent identity does not establish limiting absorption or scattering completeness.

At gamma=1 the atom–dimer threshold at zero total momentum is -1. The reference example E=-0.75 is below the free three-particle threshold but **above the atom–dimer threshold**. It is not a bound-state-energy region for the complete interacting problem. Reference-denominator control there does not ensure invertibility of the full three-body inverse.

The box estimate L>=102944 is correct for resolving a nonzero momentum below one in the stated units. It is not a sufficient convergence criterion, and analytic/momentum-space methods are not constrained to building that box.

**Repair.** Establish the correctly normalized contact operator and its domain before taking the continuum limit. Keep “controlled” attached to the reference channel only.

## 22. Continuum exchange kernel

**What survives independently.** The displayed overlap matrix `I-|1><1|/V` has rank V-1 per spin, consistent with the contact dimension. The quadratic denominator is the sum of three spectator-compatible kinetic energies. On the specified finite window and at E=-1.5 it is bounded below by 1.5. The Schur bound and the symmetric weighted quadrature reproduce the reported operator norm. Together with the stipulated diagonal d, the positivity inequality is valid for that written operator.

**Attack 1: source normalization is a separate theorem.** The audit reproduces an integral kernel once it is defined. It does not certify the prefactor, sign, spinor factors, measure, or consistency with the eight-valley diagonal denominator. These must follow from C R0 C* after the same a^-3 normalization, with an explicit isometry between lattice and continuum coefficient spaces. A selected exchange matrix element is not automatically a closed physical channel. No demonstrated factor-of-two or factor-of-eight error was found here; the missing derivation prevents ruling one out.

**Attack 2: a compressed inverse is not the effective inverse.** If P selects the window/channel and Q its complement, the effective inverse, when defined, is

`D_eff = P D P - P D Q (Q D Q)^(-1) Q D P`.

The second term is omitted by simple compression. Positive P D P does not imply positivity or invertibility of D_eff or the full operator. The original log acknowledges omitted channels, but the result must not be promoted beyond the compression.

**Attack 3: ultraviolet control.** Compact-window convergence does not imply convergence as the window expands. The diagonal grows roughly as momentum magnitude, while exchange integration has competing ultraviolet scaling. One needs a weighted operator estimate or a proper resolvent limit. A small norm on a cube of volume one is partly a cutoff-volume effect.

**Attack 4: finite-spacing positivity.** Subtracting only 24a from the limiting diagonal does not, by itself, bound the finite-spacing exchange. The claimed number is arithmetically correct. It can potentially be repaired directly: if the exact finite-spacing numerator has modulus at most one, the pulled-back measure is the stated one, and all retained reflected one-body energies are nonnegative, the same Schur bound 1/[1.5(2pi)^3] holds at finite a. Prove those premises with the actual normalization; otherwise include an explicit exchange error allowance.

**Attack 5: scope of “no pole.”** The calculation excludes a zero at one energy in a chosen compressed operator. It does not exclude a trimer elsewhere or establish atom–dimer scattering. At E=-1.5 the calculation is off shell below the reference atom–dimer threshold; an on-shell scattering phase requires a different boundary-value analysis.

**Repair priority: high.** Retain the checked mathematical kernel as a comparison calculation. Derive the full valley/spin matrix and complement estimates before calling it a controlled OPH three-body response.

## Cross-cutting corrections

### These investigations are not one continuous model validation

The native repair process, signed finite cube, massive radial defect, bounded-contact Weyl scaling, and critically tuned moving-pair scaling have different states, parameters, clocks and limits. For example `c~1/a` with bounded U and `c~1/a²` with critically scaled U are different continuum families. Results in one do not automatically close premises in another. A source-by-source dependency table is needed before assembling any gravity argument.

### Unequal matter responses neither prove nor disprove universal geometry

A universal metric can coexist with species-dependent mass, interactions, dispersion, attenuation and wavefunction normalization. Testing universality requires the appropriate common characteristic or eikonal structure in a controlled regime. Conversely, a response to local matter is expected in an interacting Hamiltonian; it is not evidence for gravitational geometry unless ordinary scattering explanations are separated by a predictive calculation.

### The vacuum obstruction has a precise scope

The primary moving-contact source proves that the additive reflected Fock generator has no empty ground vacuum at the stated small spacing. It also explicitly gives bounded fixed-number sectors and a lower bound linear in particle number at fixed a. This is not a proof of dynamical collapse at fixed N. Negative molecular energies and unrestricted particle number make an empty vacuum unsuitable; the result does not by itself rule out a different finite-density representation. That unresolved vacuum choice matters for a complete physical theory, but does not invalidate fixed-three-particle scattering calculations.

### Reproducibility is the immediate bottleneck

For each retained numerical result, publish the source revision, complete matrix/basis conventions, state preparation, normalization, observable, tolerance and error estimate. Retain raw complex amplitudes as well as derived phases. Numerical residuals certify a computed eigenpair or discretized equation, not the correctness of the physical interpretation or continuum limit.

## Recommended status for presenting this work

**Defensible now:** the independently reproduced radial spectra; the finite three-body sixth-order interaction contrast; the verified portion of the finite pair spectrum; the explicitly defined cutoff exchange operator and its norm bound; the elementary algebraic counterexamples with their assumptions clearly stated.

**Needs reconstruction:** early entropy models and allowed variations; signed-cube response matrices; full two-time numerical kernels; packet phase/reference conventions; the complete bound-channel projector and evolution tables.

**Still unestablished:** an interacting three-body continuum limit, a universal source-dependent propagation metric, emergent gravitational dynamics, or a new observational prediction.

The best next step is to make the existing three-body calculation reproducible and derive its complete multivalley contact operator. Advancing the investigation number without those controls would accumulate claims faster than evidence.

## Primary sources consulted

Current repository content was read through the GitHub connector. These are **blob identifiers**, not asserted historical commit pins:

- [Moving bound pair](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md), blob `f2c146f1d215537ca1899fc2af03a55cbc1e6002`. Provides the exact source h(k), critical tuning, bound-state phase convention, dispersion and isometric comparison map. Its explicit limits support the narrow reading used in Investigations 19–21.
- [Moving contact scattering](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_contact_scattering/PROOF.md), blob `e50ac3c1e87ec1b576e455219c75c53c5419f99e`. Provides eight-valley normalization, the reflected scattering convention, fixed-number bounds and the empty-vacuum obstruction.
- [Radial interacting core](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/radial_interacting_core/PROOF.md), blob `f9a7f4e8a5cc5d406a470f6a0594ac49b85aae45`. Provides the mass texture used in the independent reconstruction, zero-frame identities and finite-volume interaction estimates.

These sources support specific inputs. They do not certify the separate historical numerical calculations or the proposed three-body kernel. Generic browser retrieval failed; the GitHub connector successfully supplied the file contents above.

## Appendix A — Independently executed checks

The following complete script was executed during this audit with Python, NumPy and SciPy. Its sole purpose is the listed checks; it does not rerun all 22 investigations. In particular it does not reconstruct Investigation 20's packet evolution or Investigation 22's spinor prefactor.

```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from itertools import product,combinations
import json,math
out={}
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
for R in [1,2,3]:
 xs=list(product(range(-R,R+1),repeat=3)); idx={x:i for i,x in enumerate(xs)}; h=np.zeros((2*len(xs),)*2,complex)
 for x,i in idx.items():
  norm=np.linalg.norm(x)
  if norm:h[2*i:2*i+2,2*i:2*i+2]=64*sum(((-1.)**x[j])*x[j]/norm*pauli[j] for j in range(3))
  for j in range(3):
   y=list(x);y[j]+=1;y=tuple(y)
   if y in idx:
    k=idx[y];v=1j*pauli[j]/2;h[2*i:2*i+2,2*k:2*k+2]=v;h[2*k:2*k+2,2*i:2*i+2]=v.conj().T
 e,w=np.linalg.eigh(h);order=np.argsort(abs(e));z=w[:,order[:2]];rho=np.sum(abs(z.reshape(len(xs),2,2))**2,axis=(1,2))/2
 out['radial_'+str(R)]={'origin_weight':float(rho[idx[(0,0,0)]]),'gap':float(abs(e[order[2]])),'zero_residual':float(np.linalg.norm(h@z))}
# Symmetric weighted quadrature of explicitly written cutoff kernel
out['exchange_norms']={}
for n in [3,4,5,6,8]:
 q,w=np.polynomial.legendre.leggauss(n);q=q/2;w=w/2
 pts=np.array(list(product(q,repeat=3)));ws=np.array([np.prod(x)/(2*np.pi)**3 for x in product(w,repeat=3)])
 d=1.5+np.sum(pts**2,1)[:,None]+np.sum(pts**2,1)[None,:]+pts@pts.T
 mat=-np.sqrt(ws[:,None]*ws[None,:])/d
 out['exchange_norms'][n]=float(np.max(abs(np.linalg.eigvalsh(mat))))
# Full L=3 Weyl hopping, same normalized c=1 source.
xs=list(product(range(3),repeat=3));idx={x:i for i,x in enumerate(xs)};h=np.zeros((54,54),complex)
for x,i in idx.items():
 for j in range(3):
  y=list(x);y[j]=(y[j]+1)%3;k=idx[tuple(y)];v=1j*pauli[j]/2
  h[2*i:2*i+2,2*k:2*k+2]+=v;h[2*k:2*k+2,2*i:2*i+2]+=v.conj().T

def sector(N):
 states=[sum(1<<i for i in a) for a in combinations(range(54),N)]; ix={b:i for i,b in enumerate(states)}
 rows=[];cols=[];vals=[];dd=[]
 for k,b in enumerate(states):
  dd.append(sum(((b>>(2*x))&3)==3 for x in range(27)))
  for j in range(54):
   if not ((b>>j)&1):continue
   b1=b^(1<<j); s1=(-1)**((b&((1<<j)-1)).bit_count())
   for i in np.flatnonzero(h[:,j]):
    i=int(i)
    if (b1>>i)&1:continue
    s2=(-1)**((b1&((1<<i)-1)).bit_count());rows.append(ix[b1|(1<<i)]);cols.append(k);vals.append(s1*s2*h[i,j])
 return sp.csr_matrix((vals,(rows,cols)),shape=(len(states),len(states))),np.array(dd),ix
u=1.14226676
H2,d2,ix2=sector(2)
out['two_body_top']=sorted(eigsh(H2+sp.diags(u*d2),k=4,which='LA',return_eigenvectors=False).tolist(),reverse=True)
H3,d3,ix3=sector(3)
near=(1,1,0);far=(1,1,1);origin=idx[(0,0,0)];target=idx[(1,0,0)]
def moment(y,U):
 si=2*idx[y];b=(1<<(2*origin))|(1<<(2*origin+1))|(1<<si);bf=(1<<(2*target))|(1<<(2*target+1))|(1<<si)
 v=np.zeros(len(ix3),complex);v[ix3[b]]=1;ans=[v[ix3[bf]]]
 for m in range(6):v=H3@v+U*d3*v;ans.append(v[ix3[bf]])
 return np.array(ans)
out['sixth_moment']={}
for U in [0.5,1.,2.,u]:
 z=moment(near,U)-moment(far,U)-moment(near,0)+moment(far,0)
 out['sixth_moment'][U]={'real':z.real.tolist(),'imag_max':float(np.max(abs(z.imag))),'expected':U*U/4}
out['arithmetic']={'entropy':2596/1125*np.log(2)+476/1125*np.log(7),'cutoff_lower':(np.sqrt(1.5)-1)/np.pi-1/(1.5*(2*np.pi)**3),'finite_claim':(np.sqrt(1.5)-1)/np.pi-1/(1.5*(2*np.pi)**3)-24/16384}
print(json.dumps(out,indent=2));open('/workspace/scratch/1ae93c7503a8/redteam_results.json','w').write(json.dumps(out,indent=2))
```

## Appendix B — Numerical output

```json
{
  "radial_1": {
    "origin_weight": 0.9996338337714386,
    "gap": 63.39320307988644,
    "zero_residual": 4.56046417410899e-14
  },
  "radial_2": {
    "origin_weight": 0.9996338561158151,
    "gap": 63.372670737003574,
    "zero_residual": 6.0799589228748e-14
  },
  "radial_3": {
    "origin_weight": 0.9996338561144537,
    "gap": 63.372469526411024,
    "zero_residual": 1.2882356802644836e-13
  },
  "exchange_norms": {
    "3": 0.0020505386232013813,
    "4": 0.002049538625558113,
    "5": 0.002049574957241727,
    "6": 0.0020495737085282897,
    "8": 0.0020495737481142913
  },
  "two_body_top": [
    3.324417683346459,
    3.188960983949742,
    3.188960983949717,
    3.1889609839497144
  ],
  "sixth_moment": {
    "0.5": {
      "real": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0625
      ],
      "imag_max": 0.0,
      "expected": 0.0625
    },
    "1.0": {
      "real": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.25
      ],
      "imag_max": 0.0,
      "expected": 0.25
    },
    "2.0": {
      "real": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        1.0
      ],
      "imag_max": 0.0,
      "expected": 1.0
    },
    "1.14226676": {
      "real": [
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.0,
        0.3261933377502544
      ],
      "imag_max": 0.0,
      "expected": 0.3261933377502244
    }
  },
  "arithmetic": {
    "entropy": 2.422811832607953,
    "cutoff_lower": 0.06885088656361406,
    "finite_claim": 0.06738604281361406
  }
}
```

## Audited input identity

SHA-256 of the attached Markdown bytes: `ec64af8a5cf70fc7b22a7733378a28ae2f9d530e3ebff0bec398970c54aa7ab2`.
