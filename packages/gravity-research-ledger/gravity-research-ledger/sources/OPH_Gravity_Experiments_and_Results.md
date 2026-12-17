# OPH gravity investigation — experiments and results

Extracted for Stig Norland · 10 November 2026

## Scope and evidence status

This document records the experiments, analytical tests, numerical calculations, controls, and results recoverable from the **Assess Gravity Progress** conversation and its continuation, through **Investigation 22 — The three-body exchange kernel**. It follows the OPH track and does not merge in the separate SSV experiment series.

**Coverage limitation:** the full early transcript was not available in the current conversation view. Investigations 1–17 were reconstructed from retrieved excerpts of earlier conversation messages; Investigation 18 was available as a substantial but opening-truncated message; Investigations 19–22 were available directly. All 22 numbered investigations are represented, but this is not a certified exhaustive transcription of every early subtest or table. Missing details are identified rather than supplied by inference. Some early headings below are descriptive labels, not verified original titles.

**Verification status:** this is an extraction of what the conversation reported. The original code, raw outputs, derivations, and repository versions were not independently rerun or audited while preparing this document. “Exact,” “controlled,” “proved,” and numerical error claims below describe their status in the conversation. They must not be read as fresh certification. In particular, the proposed three-body continuum results remain claims requiring examination of their normalization, channel structure, and ultraviolet control.

### Reading the record

- **Reported analytical result:** an identity, estimate, or counterexample presented in the conversation.
- **Reported numerical result:** a calculation described as executed in the conversation; executable evidence is not attached here.
- **Reference/source result:** an OPH theorem or construction used as input to a new test.
- **Open:** a proposed next step or unestablished inference, not a completed result.

Symbols are local to each investigation. In particular, the probability parameter \(q\), spectator momentum \(q\), lattice spacing \(a\), stiffness matrix \(a\), and covariance/projector \(P\) do not have a single meaning throughout.

## Overview of the sequence

| No. | Test or investigation | Main reported outcome |
|---|---|---|
| 1 | Entropy, seams, and fixed-volume stationarity | Native entropy equilibrium does not establish gravitational generalized-entropy stationarity. |
| 2 | Persistent native source movement | Movement probability \(5/33\); activity does not derive physical energy or mass. |
| 3 | Sector weights and energy identification | Identical repair admits different modular energy offsets. |
| 4 | Transported source and protected memory | Same discrete evolution admits different generator gaps; records miss protected charges. |
| 5 | Energy versus information in geometric readouts | Same native Gram geometry can accompany different physical energies. |
| 6 | Same-source entropy and response | Explicit entropy and native-response dependence; physical area remains missing. |
| 7 | Gram-derived area | A candidate area responds, but inferred coupling is not universal and area construction is ambiguous. |
| 8 | Action-derived physical metric | Spatial stiffness alone does not fix a spacetime metric or clock normalization. |
| 9 | Wave-action area and interacting kinetic response | Nonzero finite low-frequency renormalization; no universal metric derived. |
| 10 | Full retarded response | Spin channels have different self-energy and effective kinetic structure. |
| 11 | Real-frequency principal symbol | Interacting spectral variance is nonzero; physical pole structure remains unresolved. |
| 12 | Sharper Weyl-pole test | Centered bounded-contact continuum is free; uncentered branch remains problematic. |
| 13 | Localized matter perturbation | Local response contrast spreads under unchanged local dynamics. |
| 14 | Two-time inverse expansion | State-dependent memory appears; microscopic kinetic operator is unchanged. |
| 15 | Complete two-time kernel | Nonzero memory, spatial entries, and composition defects calculated. |
| 16 | Both spin channels in one localized state | Both channels respond, with unequal ground-subtracted memory. |
| 17 | Wave-packet propagation | Source changes coherent response and spreading; a probe blind spot is identified. |
| 18 | Larger radial source | Strongly localized zero modes and onsite response; no propagating low-energy band. |
| 19 | Moving pair plus independent source | Interaction-dependent three-particle transition coefficient is nonzero. |
| 20 | Three-particle bound-band test | Source-dependent phase, echo loss, and bound-channel leakage. |
| 21 | Controlled continuum reference and contact reduction | Reference channel controlled; complete three-body continuum remains open. |
| 22 | Selected continuum exchange kernel | Nonzero exchange and cutoff invertibility reported; full multivalley limit remains open. |

## Investigation 1 — Native entropy, seams, and fixed-volume stationarity

**Evidence:** partial earlier-conversation excerpts. Three subtests were recovered.

### A. Does native edge entropy track seam count?

Two regions were compared:

| Region | Crossing seams | Reported edge entropy, nats |
|---|---:|---:|
| \(\{0,1,5,7\}\) | 10 | 2.422812 |
| \(\{0,1,4,6\}\) | 18 | 2.422812 |

The reported exact entropy was

\[
S_{\rm edge}=\frac{2596}{1125}\ln2+\frac{476}{1125}\ln7.
\]

**Result:** these two native edge entropies do not distinguish the different crossing-seam counts. A universal area identification does not follow from this comparison.

### B. Fixed-moment entropy equilibrium

The reference moments were

\[
m=\langle n_0+n_1\rangle=\frac{29}{45},\qquad
c=\langle n_0n_1\rangle=\frac{2}{45}.
\]

The reported first variation was

\[
dS=\ln(8/25)\,dm+\ln(125/64)\,dc
\approx-1.1394\,dm+0.6694\,dc.
\]

**Result:** the entropy maximum is conditional on holding both moments fixed. Native-record equilibrium is not automatically equilibrium at fixed physical volume.

### C. Fixed-volume generalized entropy

The tested metric family was

\[
g(z)=\operatorname{diag}
(-e^{4z/3},e^{4z/3},e^{-2z/3},e^{-2z/3}).
\]

The reported volume and area were

\[
V(z)=1,\quad A(z)=e^{-2z/3},\quad V'(0)=0,\quad A'(0)=-2/3.
\]

With \(S_{\rm gen}=S_{\rm thermal}+A/(4G)\),

\[
\left.\frac{dS_{\rm gen}}{dz}\right|_0
=\left.\frac{dS_{\rm thermal}}{dz}\right|_0-\frac1{6G}<0
\quad(G>0),
\]

because the thermal entropy derivative was also negative.

**Result:** the tested family fails the required fixed-volume stationarity. This is a scoped obstruction, not a theorem against every renormalized generalized-entropy construction.

## Investigation 2 — Continuing movement in the native source

**Evidence:** recovered earlier-conversation excerpts.

**Setup:** a 12-port carrier with two occupation units. There are 66 separated binary configurations. For every separated configuration,

\[
V=\sum_i n_i^2=2.
\]

Twenty of the 66 configurations have exactly one occupied endpoint on the selected seam. Conditional resampling moves the occupation with probability one half:

\[
P(\text{movement})=\frac{20}{66}\frac12=\frac5{33},\qquad
\mathbb E[M_N]=\frac{5N}{33}.
\]

**Result:** native source activity can continue in the uniform stationary distribution, even when strict-descent repair has terminated. Stationarity of the distribution does not mean every configuration stops changing.

**Limit:** this activity selects no nontrivial physical Hamiltonian, temperature, heat, rest energy, or gravitational stress-energy. A maintenance-energy interpretation was not derived.

## Investigation 3 — Sector weights and the identification of energy

**Evidence:** partial earlier-conversation excerpts.

### A. Reweighting without changing native repair

| Sector | Original weight | Alternative weight |
|---|---:|---:|
| 0 | \(2/5\) | \(9/35\) |
| 1 | \(5/9\) | \(5/7\) |
| 2 | \(2/45\) | \(1/35\) |

The same native repair law admitted both distributions. In a Gibbs interpretation the relative energy changed by

\[
\Delta(E_1-E_0)=-\frac{\ln2}{\beta},
\]

or approximately \(-0.6931\) at \(\beta=1\).

**Result:** repair alone does not select the cross-sector energy offsets. A clock and sector-preserving operations do not remove that ambiguity; coherent cross-sector comparison can supply additional information.

### B. Localized coherence and energy

A localized coherence example had

\[
D(\rho\Vert\pi)>0,
\]

but exactly zero modular-energy excess. It was not established as a stable particle. A separate positive-energy control gave approximately **1.8258612**, without deriving rest mass or a stress source.

**Recovery gap:** the complete state definitions and normalization of the positive-energy control were not returned in the available excerpts.

## Investigation 4 — Transported source, protected memory, and clock ambiguity

**Evidence:** partial earlier-conversation excerpts.

### A. Transport does not remove sector reweighting

The transported source retained the sector-1 doubling ambiguity and

\[
\Delta(E_1-E_0)=-\ln2/\beta.
\]

### B. One discrete operation, different energy gaps

For protected memory

\[
Q=I_{66}\otimes X,
\]

the family

\[
H_n=\frac{(2n+1)\pi}{\tau}P_-
\]

implements the same \(X\) operation after time \(\tau\). In particular,

\[
H_0=\frac\pi\tau P_-,\qquad H_1=\frac{3\pi}\tau P_-.
\]

Their gaps differ by a factor of three despite the identical discrete operation.

### C. Indistinguishable records

The states

\[
\rho_\pm=\frac{I_{66}}{66}\otimes P_\pm
\]

have the same source marginals and classical records.

**Result:** a geometry that reads only those records cannot distinguish the protected charges. A unique physical generator, energy assignment, and universal energy-sensitive geometry do not follow from these data alone.

## Investigation 5 — Can OPH's geometry distinguish energy from information?

**Evidence:** recovered excerpts identifying this original title and two subtests.

### A. Protected-charge modular-energy ambiguity

\[
\rho_\alpha=\rho_*\otimes[\alpha P_++(1-\alpha)P_-],\qquad
\Delta K=\ln\frac\alpha{1-\alpha}.
\]

| \(\alpha\) | Modular-energy difference |
|---:|---:|
| \(1/4\) | \(-\ln3\) |
| \(1/2\) | 0 |
| \(3/4\) | \(+\ln3\) |

The sharp charges retain identical complete classical repair records. Record-only geometry cannot distinguish them.

### B. Same-source counterexample to energy-sensitive Gram geometry

The readout used

\[
D_0=(n_{0\uparrow}+n_{0\downarrow}-1)^2,\quad n=\langle D_0\rangle,
\]

and native response

\[
M_n=I-\frac1{64}\left[L+\frac3{25}(1-2n)
(D_{(0,1)}-D_{(0,5)})\right].
\]

On the 27-site interacting fermion lattice, choose

\[
|\psi_\pm\rangle=\frac{|A\rangle\pm e^{i\phi}|B\rangle}{\sqrt2},
\]

where the configurations differ by moving one up-spin fermion between \((1,1,0)\) and \((1,1,1)\); 26 spectators are identical and the origin remains singly occupied.

At \(a=v=1\),

\[
|\langle A|H|B\rangle|=\frac12,\qquad
\langle H\rangle_+-\langle H\rangle_-=1.
\]

Yet both states give

\[
\langle D_0\rangle=0,\quad P(0)=49/50,\quad P(1)=1/50,
\quad G(\psi_+)=G(\psi_-).
\]

**Result:** the same Hamiltonian and instrument yield different energies but identical scheduler/Gram readout. This disproves total-energy sensitivity for that parity-based readout. It does not establish a rest-mass counterexample or a no-go theorem for all OPH geometries.

## Investigation 6 — Same-source entropy and native geometric response

**Evidence:** recovered earlier-conversation excerpts.

For the tested radial-source probability family,

\[
S_{\rm bulk}(q)=\ln2-q\ln q-(1-q)\ln(1-q),
\]

\[
S'_{\rm bulk}(q)=\ln\frac{1-q}{q},\qquad
\theta(q)=\frac3{25}(1-2q).
\]

If fixed-volume generalized-entropy stationarity were imposed, it would require

\[
\frac{dA}{dq}=-4G\ln\frac{1-q}{q}.
\]

The crossing-read construction supplied

\[
\frac{N_{\rm cross}}A=\frac\pi4n^2a^4.
\]

**Result:** entropy and native response can be computed from the same source, making the required compensating area response explicit.

**Limit:** the physical area interpretation and Planck normalization were not derived by these expressions. Native response \(\theta\) cannot simply be substituted for physical area.

## Investigation 7 — Does the Gram response determine physical area?

**Evidence:** recovered excerpts and numerical table; original full construction not available.

The rank-three normalized Gram matrix was

\[
G_{ij}=\frac{(P_\theta)_{ij}}
{\sqrt{(P_\theta)_{ii}(P_\theta)_{jj}}}.
\]

A flat polyhedron was reconstructed from it. Symmetry gave

\[
A(-\theta)=A(\theta),\quad V(-\theta)=V(\theta),
\quad A'(0)=V'(0)=0.
\]

Reported reference values:

| Quantity | Value |
|---|---:|
| \(A(0)\) | 9.57454138 |
| \(V(0)\) | 2.53615071 |
| Fixed-volume \(A_V''(0)\) | 0.12235712 |

The inferred coupling was

\[
G_{\rm required}(q)=-\frac{dA_V/dq}{4\,dS_{\rm bulk}/dq}.
\]

| \(q\) | \(dA_V/dq\) | Inferred \(G\) |
|---:|---:|---:|
| 0.25 | −0.00176377 | 0.00040136 |
| approximately 1/3 | −0.00117517 | 0.00042385 |
| 0.40 | −0.00070489 | 0.00043462 |
| 0.50 | 0 | Undetermined |

A spherical/geodesic construction instead gave constant area \(4\pi\), hence zero first-order area response.

**Result:** the flat construction has a response of the compensating sign, but it does not produce one constant inferred \(G\). At \(q=1/2\), both first derivatives vanish. Different admissible area constructions disagree, so the Gram data do not yet select a unique physical area.

## Investigation 8 — The action-derived physical metric

**Evidence:** recovered earlier-conversation excerpts.

For a four-dimensional scalar kinetic density,

\[
C^{\mu\nu}=\sqrt{-g}\,g^{\mu\nu},\qquad
g_{\mu\nu}=\sqrt{-\det C}\,(C^{-1})_{\mu\nu}.
\]

The native spatial operator \(L_\theta\) fixes spatial stiffness but does not fix temporal normalization \(\gamma\) or the full action normalization.

**Clock control:** the same \(L_\theta\) with \(\gamma=1\) and \(\gamma=4\) gives respectively

\[
\omega=\sqrt{5-\sqrt5},\qquad
\omega=\frac12\sqrt{5-\sqrt5}.
\]

**Refinement test:** for the stated two-seam perturbation and smooth-probe assumptions,

\[
|\delta\mathcal E[f]|\le\frac{12}{25}|\delta q|K^2h^2\longrightarrow0.
\]

**Result:** a complete action density would determine a metric under the stated assumptions, but the native response has not supplied all its coefficients. A response on a fixed number of seams can disappear in a refinement limit; this is conditional on the tested scaling, not a general no-go result.

## Investigation 9 — Wave-action area and interacting kinetic response

**Evidence:** recovered excerpts; heading is descriptive.

### A. Does spatial stiffness change screen area?

For

\[
C=\mu\operatorname{diag}(-1,1,a),
\]

the reported induced measures were

\[
dA=\mu\,d^2x,\qquad
dV=\mu^{3/2}(\det a)^{1/4}\,dr\,d^2x.
\]

The control \(\mu=1\), \(a=\operatorname{diag}(e^\epsilon,e^{-\epsilon})\) changes stiffness while leaving these area and volume measures unchanged.

**Result:** the spatial stiffness matrix alone does not generate the required screen-area response.

### B. Does interaction alter the temporal response coefficient?

For the eight-site down-spin response,

\[
\mathcal G_\downarrow^{-1}(z)
=-M_1+C_0+z(I+C_1)+O(z^2),\qquad
C_1=W^\dagger B^{-2}W.
\]

With the reported bounds

\[
W^\dagger W=I/4,\qquad \delta I<B<2I,
\]

one obtains

\[
C_1\succ I/16,\qquad
\left.\frac{d\mathcal G_\downarrow^{-1}}{dz}\right|_0\succ17I/16.
\]

The up-spin derivative is exactly \(I\).

**Result:** a nonzero finite low-frequency kinetic-response correction exists in the interacting channel. This is a fermionic response/renormalization result, not yet a four-dimensional universal wave-action metric.

## Investigation 10 — The full retarded response reveals two different kinds of geometry

**Evidence:** recovered excerpts identifying the original title.

The exact finite response was represented as

\[
\mathcal G(z)=[zI-M_1-\Sigma(z)]^{-1},\qquad
\Sigma(z)=W^\dagger(z-B)^{-1}W.
\]

Here \(A\) is the cube adjacency operator in the source convention.

| Quantity | Up spin | Down spin |
|---|---|---|
| Microscopic \(h\) | \(A/16\) | \(A/16\) |
| \(M_1\) | \(h\) | \(h+I/2\) |
| \(W^\dagger W\) | 0 | \(I/4\) |

High-frequency inverse:

\[
\mathcal G_\uparrow^{-1}=zI-h,
\]

\[
\mathcal G_\downarrow^{-1}
=zI-h-I/2-\frac{I}{4z}+O(z^{-2}).
\]

Low-frequency quantities:

\[
H_{\rm eff}=M_1-C_0,\quad Z_{\rm eff}=I+C_1,
\]

\[
C_0\approx0.3633623064I+0.0105943755A,
\]

\[
C_0\succ I/3,\quad C_1\succeq4C_0^2,\quad
Z_{\rm eff}\succ13I/9.
\]

**Result:** microscopic kinetic geometry and low-frequency effective response are different objects. One spin channel is free while the other has nontrivial memory and renormalization. A single shared physical metric is not obtained by merely relabeling these channel-dependent coefficients.

**Recovery gap:** the full original spectral tables and derivation of \(B\) were not available in the returned excerpts.

## Investigation 11 — The real-frequency principal symbol

**Evidence:** recovered earlier-conversation excerpts.

For the infinite-lattice response, the reported exact moments were

\[
M_0=I,\quad M_1=h(k)+UrI,\quad
M_2-M_1^2=U^2r(1-r)I.
\]

At \(k=0\), the spectral variance obeyed

\[
\operatorname{Var}\ge7U^2/64.
\]

**Result:** the complete interacting spectral measure cannot be one sharp line. This does not exclude a pole carrying only part of the weight.

In the free limit,

\[
\det\mathcal K=\omega^2-v^2|p|^2,
\]

giving the usual Lorentzian Weyl cone.

**Open:** the interacting real-frequency pole, its residue, its principal symbol, and any matter-dependent gravitational modification were not determined.

## Investigation 12 — A sharper result on OPH's Weyl poles

**Evidence:** recovered earlier-conversation excerpts.

### A. Centered branch

With

\[
K=H-\frac U2N,\qquad c(a)=v/a,\qquad
0\le U(a)\le U_{\max},
\]

the reported continuum charged-field hierarchy was exactly the free eight-valley Weyl hierarchy:

\[
\mathcal G_b=(zI-h_b)^{-1},\quad \omega=\pm v|p|,
\]

with unit helicity-band weight. The earlier message also reported a free limit for \(U(c)=o((\log c)^{3/2})\).

**Result:** this branch supplies a Lorentzian propagation cone, but no surviving interaction-induced cone modification, backreaction, or rest mass in the stated limit.

### B. Original uncentered branch

For fixed \(U_0>0\),

\[
r_a\to1/2,
\]

and the limiting node first moment retains \(U_0/2\). Any zero-frequency Weyl atom was bounded by

\[
Z_0\le1/2.
\]

This is a residue bound, not pole exclusion. Shifted or smaller-residue poles remain possible.

The stated CPT construction was obstructed if one retained the specified ground state and time evolution: its required charged-field/adjoint spectral symmetry conflicted with the nonzero signed-frequency first moment.

**Open:** the full interacting pole structure and stronger interaction scalings or other sectors.

## Investigation 13 — A localized change under the unchanged Hamiltonian

**Evidence:** recovered earlier-conversation excerpts.

**Setup:** an eight-site cube with

\[
H=d\Gamma(h)+U\sum_xn_{x\uparrow}n_{x\downarrow},
\quad U=1,
\]

and signed nearest-neighbor hopping magnitude \(1/16\). Prepare

\[
|\Psi\rangle=\gamma_0|G\rangle=c^\dagger_{0\downarrow}|G\rangle,
\quad \gamma_0=c_{0\downarrow}+c^\dagger_{0\downarrow}.
\]

The excitation energy was

\[
\Delta E=1/2.
\]

The exact first moment was reported as

\[
M_1^{(\rho)}=h+U\operatorname{diag}_x
(\langle n_{x\downarrow}\rangle,\langle n_{x\uparrow}\rangle),
\]

giving

\[
\Delta M_1=U|0,\uparrow\rangle\langle0,\uparrow|.
\]

For each of the three adjacent sites,

\[
p_j(t)=t^2/256+O(t^3),\qquad
p_0(t)=1-3t^2/256+O(t^3),
\]

and

\[
\Delta M_{1,\uparrow}(x,t)=Up_x(t).
\]

**Result:** the local excitation produces a local response change that propagates through the existing dynamics. Lieb–Robinson locality bounds its spread; such bounds allow tails and are not an exact relativistic light cone.

**Limit:** a response contrast is established; a physical metric or curvature response is not.

## Investigation 14 — The two-time inverse expansion

**Evidence:** recovered earlier-conversation excerpts.

For the evolving localized state, the reported short-relative-time moments were

\[
M_1=h+UP(T),
\]

\[
M_2=M_1^2+iU\dot P+U^2[P-P^2].
\]

The memory-kernel coincidence value was

\[
\Sigma^R(T^+,T)=-iU^2[P-P^2].
\]

At \(T=0\), the covariance term vanishes for the tested channel. It then grows as

\[
\operatorname{Tr}(P-P^2)=3T^2/128+O(T^3).
\]

**Result:** propagation generates a nonzero state-dependent memory contribution even when the initial contrast is an onsite term.

**Limit:** the microscopic \(i\partial_t-h\) operator is unchanged. The expansion does not demonstrate a common physical metric.

## Investigation 15 — Following the complete two-time kernel

**Evidence:** recovered excerpts, including the following controls.

The calculation retained three exact Fock sectors of dimensions **448, 560, 448**.

### A. Composition test

The reported composition defect compares the full two-time response with composition through an intermediate time; the exact norm convention was not recovered.

| Times \((s,u,t)\) | Composition defect |
|---|---:|
| (0, 0.5, 1) | 0.00060840 |
| (0, 1, 2) | 0.00858613 |
| (0, 1.5, 3) | 0.03515976 |

With \(U=0\), the defect at \((0,1,2)\) was below \(1.5\times10^{-15}\).

### B. Reconstructed memory

At \((t,s)=(2,1)\),

\[
\Sigma_{00}\approx-0.00632-0.01796i,\qquad
\Sigma_{01}\approx0.000428-0.000001i.
\]

Other reported quantities:

\[
p_0(2)\approx0.962764,\qquad
\Sigma_{00}(2^+,2)\approx-0.0358495i.
\]

Volterra residuals at tested intermediate times were reported below **0.04%**.

**Result:** the response has nontrivial time memory and spatially off-diagonal memory entries. A closed instantaneous one-body evolution does not capture the tested interacting response.

**Limit:** finite-system memory is not by itself a gravitational principal symbol or universal propagation geometry.

## Investigation 16 — Comparing both channels in the same localized state

**Evidence:** recovered earlier-conversation excerpts identifying the original title.

Exact source checks:

\[
E_G=-\sqrt3/4,\qquad \Delta E=1/2,\qquad
\operatorname{Var}(H)=67/256.
\]

Reported sector dimensions: **448, 1960, 70**.

### A. Composition and initial covariance

| Quantity | Up channel | Down channel |
|---|---:|---:|
| First recovered composition defect | 0.000608 | 0.172567 |
| Second recovered composition defect | 0.008586 | 0.640148 |
| Initial potential | Localized at origin | Uniform \(1/2\) |
| Initial covariance | 0 | \(I/4\) |

The exact time labels for this investigation's two recovered defect rows were not returned; they are not assigned here by analogy with Investigation 15.

### B. Complete kernels at \((t,s)=(2,1)\)

| Quantity | Up channel | Down channel |
|---|---:|---:|
| \(\Sigma_{00}\) | −0.006319 − 0.017959i | −0.131157 − 0.196103i |
| \(\Sigma_{01}\) | 0.000428 − 0.000001i | 0.002984 − 0.004402i |
| Reported kernel norm | 0.022072 | 0.696318 |

### C. Subtract the ground-state response

\[
\|\Delta\Sigma_\uparrow\|_F\approx0.022072,\qquad
\|\Delta\Sigma_\downarrow\|_F\approx0.054968.
\]

For the down channel,

\[
\Delta\Sigma_{00}\approx0.03208804-0.00866047i,
\]

\[
\Delta\Sigma_{01}\approx-0.00093588-0.00098779i.
\]

### D. Refinement control

| Time step | Down-channel \(\Sigma_{00}(2,1)\) |
|---:|---:|
| 0.0625 | −0.1311555 − 0.1960898i |
| 0.03125 | −0.1311571 − 0.1961003i |
| 0.015625 | −0.1311575 − 0.1961030i |

The \(U=0\) response agreed with free propagation to approximately \(10^{-15}\).

**Result:** both probe channels change in the same localized source state. Ground subtraction matters because the down-spin ground state already has substantial memory. The two source-induced contrasts are nonzero and unequal.

**Limit:** unequal finite response kernels do not establish a universal effective metric; the full frequency/momentum propagation reduction remains necessary.

## Investigation 17 — Does localized matter change wave-packet propagation?

**Evidence:** recovered excerpts identifying the original title; one timing ambiguity remains.

**Setup:** the full two-spin eight-site cube, \(U=1\), hopping magnitude \(1/16\), and localized down-spin excitation at the origin. For delayed probing, the source evolved for one model-time unit before a probe was launched from adjacent site 1.

The response diagnostics were

\[
I_\sigma=\sum_x|F_{\sigma,xy}|^2,\qquad
R_\sigma^2=\frac{\sum_xd^2|F_{\sigma,xy}|^2}{I_\sigma}.
\]

### A. Exact probe blind spot

For a down-spin probe launched at the source origin at the initial time,

\[
F^\Psi_{\downarrow,x0}(t,0)=F^G_{\downarrow,x0}(t,0).
\]

**Result:** that particular launch configuration cannot detect the localized-state contrast. A null result with this probe would be misleading as a general test of response.

### B. Delayed, adjacent-site probe

The retrieved table contained total coherent response intensity and a spreading diagnostic. The excerpt did not preserve the exact scaling of the second column relative to \(R^2\), so it is retained under a neutral label.

| Delay \(\tau\) | Channel | Intensity, ground → localized | Reported spreading diagnostic, ground → localized |
|---:|---|---:|---:|
| 2 | Up | 1.0000 → 0.9617 | 0.10741 → 0.10349 |
| 2 | Down | 0.3104 → 0.3062 | 0.14315 → 0.14447 |
| 4 | Up | 1.0000 → 0.8764 | 0.10490 → 0.09524 |
| 4 | Down | 0.2545 → 0.1572 | 0.04469 → 0.05477 |

Recovered nearest-neighbor intensity contrasts:

| Channel | Ground | Localized state |
|---|---:|---:|
| Up | 0.17607 | 0.12088 |
| Down | 0.00813 | 0.00736 |

**Recovery ambiguity:** returned excerpts disagree on whether this last nearest-neighbor table belongs to \(\tau=2\) or \(\tau=4\). Its time is deliberately left unassigned pending the original transcript.

**Result:** the localized state changes coherent propagation diagnostics, with different behavior in the two channels. The response is more than a static readout contrast.

**Limit:** coherent response intensity is not automatically a normalized particle-position probability. An eight-site cube cannot determine a continuum group velocity, relativistic cone, or universal gravitational time dilation.

## Investigation 18 — Enlarging the radial source

**Evidence:** substantial directly visible message, with its opening/title truncated. Number 18 follows its position immediately before Investigation 19.

**Setup:** OPH's radial interacting source, with its specified radial mass texture and centered contact interaction,

\[
U\sum_x(n_{x\uparrow}-1/2)(n_{x\downarrow}-1/2),
\quad a=v=1,\quad m=64,\quad U=1/65536.
\]

The complete radial texture formula was not visible and is not reconstructed here. The 27-site source was OPH's retained model; larger boxes extended the same one-body operator.

### A. Zero-mode localization and volume control

| Lattice | One-body modes | One zero mode's origin weight | Gap to bulk |
|---|---:|---:|---:|
| \(3^3=27\) | 54 | 99.963383% | 63.3932 |
| \(5^3=125\) | 250 | 99.963386% | 63.3727 |
| \(7^3=343\) | 686 | 99.963386% | 63.3725 |

**Result:** two zero-energy modes remain strongly localized as volume increases. The localization profile stabilizes rapidly.

### B. Charged-state first response moment

With zero-mode spatial weight \(\rho_x\), normalized by \(\sum_x\rho_x=1\), the leading positive-charge contrast relative to the ground-state mixture was

\[
\Delta M_{1,xy}=\delta_{xy}\frac{U\rho_x}{2}I_2
+O(Ut_{\rm mix}).
\]

The source theorem supplied \(t_{\rm mix}\approx1.66124\times10^{-6}\), and the stated trace-distance estimate bounded the local contrast error by approximately \(5.07\times10^{-11}\) per diagonal spin component.

| Leading contrast per spin component | Value |
|---|---:|
| Origin | \(7.62660\times10^{-6}\) |
| Sum over all other sites | \(2.79363\times10^{-9}\) |

**Result:** the derived leading contrast is onsite, proportional to \(\delta_{xy}\), rather than a modification of neighboring-site hopping.

### C. Static first-moment comparison operator

The diagnostic operator was

\[
h_{\rm test}=h+\operatorname{diag}_x(U\rho_xI_2/2).
\]

| Lattice | Shift of the two low eigenvalues |
|---|---:|
| 27 sites | \(7.62380848\times10^{-6}\) |
| 125 sites | \(7.62380881\times10^{-6}\) |
| 343 sites | \(7.62380881\times10^{-6}\) |

**Result:** a stable localized excitation-energy shift, not a derived dispersive low-energy band. This diagnostic is not the full interacting retarded inverse.

### D. Origin-state propagation control

For an initial origin up-spin state under unperturbed one-body evolution:

| Lattice | Probability outside origin at \(T=2\) |
|---|---:|
| 27 sites | 0.00101644 |
| 125 sites | 0.00101853 |
| 343 sites | 0.00101853 |

Under \(h_{\rm test}\), at \(T=4\), the additional dominant phase was about \(3.05\times10^{-5}\) radians; the outside-origin probability contrast was below \(10^{-14}\).

**Limit:** this is specific to that preparation, time, and parameters. It is not a theorem that onsite perturbations cannot change transport. Increasing box size at fixed spacing is a volume limit, not continuum refinement. The larger boxes were not new certified full-Fock calculations.

**Decision:** retain the radial defect as localized matter, but use a source with an actual moving band to investigate propagation.

## Investigation 19 — Can a moving OPH pair respond to a separate matter source?

**Evidence:** directly visible complete message.

### A. Controlled two-body input

OPH's moving-bound-pair result gives

\[
\epsilon(P)=|P|^2/4-\gamma^2,\qquad v_g(P)=P/2,
\]

with the reported uniform energy bound

\[
|\epsilon_a(P)-\epsilon(P)|
\le\frac{a^2P_{\max}^4}{4}
+\frac{22}{7}a\gamma(132\gamma^2+9P_{\max}^2).
\]

This theorem is two-body. Adding an independent spectator requires a new three-body analysis.

### B. Full finite three-particle calculation

**Setup:** periodic \(3\times3\times3\) lattice, unchanged Weyl hopping/contact interaction, \(\gamma=1\), \(a=1/16384\), reflected-clock convention. In hopping units,

\[
u=U_a/c_a\approx1.14226676.
\]

| Sector | Dimension |
|---|---:|
| Two fermions | 1,431 |
| Three fermions | 24,804 |

Reported source-theorem controls: unit-time pair propagation error at most **0.02704730**, moving-contact scattering error below **0.205637**. These are infinite-lattice two-body bounds, not certification of the small-box three-body test.

The pair began at \((0,0,0)\), with target \((1,0,0)\). The spectator was at \((1,1,0)\) for the near case and \((1,1,1)\) for the far case. The observable was the joint transition in which the pair reaches its target and the spectator returns to its original site. Full three-body evolution retained all final channels.

| Time \(\tau\) | Coupling | Near probability | Far probability |
|---:|---|---:|---:|
| 1 | \(U=0\) | 0.00184374 | 0.00195030 |
| 1 | OPH critical \(U\) | 0.00176489 | 0.00182188 |
| 2 | \(U=0\) | 0.00014781 | 0.00007138 |
| 2 | OPH critical \(U\) | 0.00175268 | 0.00192111 |

**Control:** source-location contrasts already occur at \(U=0\), through fermionic antisymmetry. They cannot all be attributed to interaction backreaction.

### C. Exact short-time interaction subtraction

Define the amplitude contrast

\[
D(\tau)=[A_{\rm near}(\tau;U)-A_{\rm far}(\tau;U)]
-[A_{\rm near}(\tau;0)-A_{\rm far}(\tau;0)].
\]

The first six Hamiltonian moments were reported calculated with integer polynomial arithmetic using Gaussian half-integer hopping entries. The first five cancel; the sixth-order moment difference is \(u^2/4\). Consequently,

\[
D(\tau)=-\frac{u^2}{2880}\tau^6+O(\tau^7)
\approx-0.0004530463\,\tau^6+O(\tau^7).
\]

**Result:** a nonzero interaction-dependent source-location effect under the unchanged Hamiltonian.

**Limits:** the starting pair is a local doublon, not the normalized continuum bound packet. The box does not resolve the continuum momentum window. Contact scattering, exchange, and finite-volume interference already explain candidate effects without geometry. The pair's quadratic continuum branch cannot be converted into a full exact Lorentz mass shell by a fixed affine clock/momentum identification.

The additive reflected-clock extension is unbounded below across particle number; a fixed-number calculation does not establish a stable empty many-body vacuum.

## Investigation 20 — Three-particle bound-band test

**Evidence:** directly visible complete message.

**Setup:** same periodic 27-site model, \(\gamma=1\), \(a=1/16384\), \(u\approx1.14226676\), reflected time. Full two- and three-particle dimensions are 1,431 and 24,804.

### A. Construct the actual finite bound band

The complete two-body Hamiltonian was diagonalized separately at all 27 total momenta. The selected upper bound eigenstates were normalized and mutually orthogonal; residual norms were below \(5\times10^{-15}\).

| Representative pair momentum | \(E/c_a\) | Gap above its free edge |
|---|---:|---:|
| \((0,0,0)\) | 3.324418 | 0.324418 |
| \((2\pi/3,0,0)\) | 3.188961 | 0.188961 |
| \((2\pi/3,2\pi/3,0)\) | 3.054960 | 0.054960 |
| \((2\pi/3,2\pi/3,2\pi/3)\) | 2.756230 | 0.031485 |

Other momenta were related by lattice symmetry.

### B. Localized packet plus spectator

\[
|\Phi\rangle=\frac1{\sqrt{27}}\sum_K|\phi_K\rangle,\qquad
|\Psi_y\rangle=
\frac{c^\dagger_{y\uparrow}|\Phi\rangle}
{\|c^\dagger_{y\uparrow}|\Phi\rangle\|}.
\]

Here the near spectator is at **(1,0,0)** and far spectator at **(1,1,1)**. The near location differs from Investigation 19.

Full three-particle evolution was compared with independently evolving the pair and spectator, followed by antisymmetrization. No source potential or interaction was added.

### C. Coherent reference overlap

\[
\mathcal A_y(t)=\langle\Psi_y^{\rm reference}(t)
|\Psi_y^{\rm exact}(t)\rangle.
\]

Time is in \(1/c_a\), phase in radians.

| Time | Near phase | Far phase | Near echo \(|\mathcal A|^2\) | Far echo \(|\mathcal A|^2\) |
|---:|---:|---:|---:|---:|
| 0.5 | 0.04025 | 0.00505 | 0.98115 | 0.99746 |
| 1 | 0.07695 | 0.01189 | 0.94471 | 0.99033 |
| 2 | 0.14328 | 0.02940 | 0.87922 | 0.96593 |
| 3 | 0.20098 | 0.05194 | 0.78758 | 0.92971 |

Additional phase points retained in the conversation's plotted data:

| Time | Near phase | Far phase |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0.5 | 0.0402484 | 0.00504774 |
| 1 | 0.07694675 | 0.01189119 |
| 1.5 | 0.10943005 | 0.02017228 |
| 2 | 0.14328388 | 0.02939757 |
| 3 | 0.20097526 | 0.05193956 |

At \(t=2\), the source-location phase contrast is approximately **0.11389 radians**.

### D. Bound-channel projection

The channel space was the span of all \(c^\dagger_j|\phi_K\rangle\), with 27 pair momenta and 54 spectator orbitals: 1,458 generally nonorthogonal generating vectors. An orthogonal projection onto their span was used.

| Time | Near bound-channel weight | Far bound-channel weight |
|---:|---:|---:|
| 0 | 100% | 100% |
| 0.5 | 98.81% | 99.82% |
| 1 | 96.63% | 99.34% |
| 2 | 92.97% | 97.76% |
| 3 | 88.67% | 95.67% |

At \(t=2\), near-source leakage exceeds far-source leakage by about **4.79 percentage points**. These are weights in a chosen pair-plus-spectator subspace, not probabilities of uniquely identifying a particular pair.

### E. Independent controls

- **Free evolution:** at \(U=0\), exact three-body evolution and independently evolved antisymmetrized reference agree with echo error below \(10^{-14}\).
- **Translation symmetry:** a single \(K=0\) bound eigenstate gives the same result for both spectator positions to numerical precision.
- **Initial phase derivative:** near **0.08109274**, far **0.00906822**.
- **Initial one-spin occupation at source sites:** near approximately **0.06867**, far **0.00793**.

**Result:** source-dependent phase, loss of reference coherence, and leakage from the selected bound channel all occur. The first-order contrast is consistent with pre-existing spatial overlap and ordinary contact scattering.

**Limits:** this finite bound band is not a controlled sample of OPH's tiny physical momentum window. The minimum nonzero crystal momentum is \(2\pi/3\), whereas the theorem requires \(K=aP\) with bounded \(P\). A phase contrast with echo loss cannot be identified as pure time dilation. Quadratic dispersion and reflected-clock vacuum instability remain.

## Investigation 21 — Toward a controlled three-particle continuum response

**Evidence:** directly visible complete message.

### A. Pair-plus-spectator reference channel

Use the reflected clock

\[
J_{a,N}=3N/a^2-H_{a,N}.
\]

Prepare the spectator near an upper-band extremum, with components of \(k_0\) equal to \(\pm\pi/2\), and \(k=k_0+aq\). Its exact reflected one-body energy is

\[
\epsilon_{{\rm spectator},a}(q)
=\frac3{a^2}-\frac{\sqrt3}{a^2}
\sqrt{\sum_j\cos^2(aq_j)}
\longrightarrow |q|^2/2.
\]

Together with the pair,

\[
E_{\rm reference}(P,q)=|P|^2/4+|q|^2/2-\gamma^2.
\]

For \(\mathcal P=P+q\) and \(\ell=q-\mathcal P/3\),

\[
E_{\rm reference}(\mathcal P,\ell)
=|\mathcal P|^2/6+3|\ell|^2/4-\gamma^2.
\]

**Result:** a controlled independently propagating reference channel, not yet the fully antisymmetric interacting scattering solution.

### B. Uniform reference error estimate

For \(|aq_j|\le1/2\),

\[
\left|\epsilon_{{\rm spectator},a}(q)-|q|^2/2\right|
\le a^2|q|^4/3.
\]

With the two-body theorem,

\[
\|\Delta E\|\le E_a^{\rm pair}+a^2Q_{\max}^4/3.
\]

At \(\gamma=P_{\max}=Q_{\max}=1\), \(a=1/16384\), the reported bound is **0.027047296**. Unit-time reference evolution has the same upper error bound.

### C. Exact contact-space reduction

For three fermions, at most one site can be doubly occupied. Hence

\[
D=\sum_xn_{x\uparrow}n_{x\downarrow},\qquad D^2=D.
\]

Let \(C\) annihilate a local up/down pair and retain the spectator, so \(C^\dagger C=D\). Define

\[
J_3=J_{3,0}-U_aC^\dagger C,\qquad
R_0(z)=(J_{3,0}-z)^{-1}.
\]

The reported exact identity is

\[
R_3(z)=R_0(z)+R_0(z)C^\dagger
[U_a^{-1}I-CR_0(z)C^\dagger]^{-1}CR_0(z).
\]

At fixed total momentum,

\[
\mathcal D_a(Q,z)=U_a^{-1}I-CR_{0,Q}(z)C^\dagger.
\]

| Space on the 27-site torus | Dimension |
|---|---:|
| Full three-body Fock sector | 24,804 |
| Contact pair plus spectator | 1,404 |
| Contact space at one total momentum | 52 |

**Result:** a substantial exact reduction; no extra three-body force was added. It does not itself prove continuum convergence.

### D. Exchange is present microscopically

For adjacent sites along the third axis, hopping a down-spin fermion from a pair into an up-spin spectator's site exchanges which site hosts the pair:

\[
|\langle d_y,\uparrow_x|J_{3,0}|d_x,\uparrow_y\rangle|
=c_a/2,\qquad c_a=\sqrt3/a^2.
\]

Therefore

\[
a^2|\langle f|J_{3,0}|i\rangle|=\sqrt3/2\approx0.8660254.
\]

**Result:** exchange cannot be discarded merely because the isolated pair is solved. This matrix element alone does not establish a finite continuum scattering amplitude after critical cancellation.

### E. Controlled reference denominator

At spectator valley \(k_0=(\pi/2,\pi/2,\pi/2)\), pair momentum \(K=0\), reflected three-body energy \(z=-3/4\), the two-body argument is \(6/a^2+3/4\).

\[
d_a^{\rm ref}=a^{-3}[U_a^{-1}-g_0(6/a^2+3/4)].
\]

The reported source estimate gives

\[
\left|d_a^{\rm ref}-\frac{\sqrt{3/4}-1}{\pi}\right|
\le a(11\cdot3/4+3).
\]

At \(a=1/16384\),

\[
d_a^{\rm ref}=-0.04264544\ \pm\ 0.00068665.
\]

This is a reference denominator, not the complete exchange-coupled inverse.

### F. Why a larger Fock box is not the continuum calculation

To resolve one nonzero momentum with \(K=aP\), \(|P|\le1\), a periodic box needs

\[
L\ge2\pi/a\approx102944
\]

sites per direction at the selected spacing: more than \(10^{15}\) spatial sites.

**Open:** full multivalley exchange-kernel convergence, ultraviolet control, scattering boundary values, possible three-body pole/residue, and whether two-body tuning uniquely fixes the three-body theory. No new counterterm was supplied.

## Investigation 22 — The three-body exchange kernel

**Evidence:** directly visible complete message. The message reports a selected low-energy channel calculation, not the complete three-body continuum theory.

### A. Contact-state overlap and exchange

With the unchanged Hamiltonian and reflected clock \(J_{a,3}=9/a^2-H_{a,3}\), use

\[
|p,\sigma;Q\rangle=\Delta^\dagger_{Q-p}c^\dagger_{p\sigma}|0\rangle.
\]

On a \(V\)-site periodic lattice, the reported exact overlap is

\[
\langle p,\sigma;Q|p',\tau;Q\rangle
=\delta_{\sigma\tau}(\delta_{pp'}-1/V).
\]

The states are overcomplete: there are \(2(V-1)\) independent contact states per total momentum. The negative off-diagonal overlap is fermionic exchange.

### B. Selected upper-helicity continuum channel

Choose

\[
k_0=(\pi/2,\pi/2,\pi/2),\quad
k=k_0+ap,\quad k'=k_0+ap',\quad Q=k_0,
\]

so the third momentum is \(-k_0-a(p+p')\). The reported limiting denominator and exchange kernel are

\[
D(p,p';E)=p^2+p'^2+p\cdot p'-E,
\]

\[
X_0(p,p';E)=-\frac1{p^2+p'^2+p\cdot p'-E}.
\]

This is a selected upper-helicity, valley-exchange matrix element in a fixed spinor phase convention. It does not include the complete eight-valley channel matrix.

### C. Finite-spacing comparison

The lattice energy was retained as

\[
\varepsilon_a(p)=
\frac{\sum_j\sin^2(ap_j)}
{a^2[1+\sqrt{1-\frac13\sum_j\sin^2(ap_j)}]}.
\]

Upper-band spinors supplied singlet and spectator-helicity factors, reported to approach one in the chosen channel.

At \(E=-0.75\):

| Spacing | \(p=0,\ p'=(0.5,0,0)\) | \(p=(0.25,0,0),\ p'=(0,0.5,0)\) |
|---:|---:|---:|
| 1/4 | −1.00097394 | −0.94202042 |
| 1/16 | −1.00006103 | −0.94122940 |
| 1/64 | −1.00000382 | −0.94117978 |
| 1/256 | −1.00000024 | −0.94117668 |
| 1/16384 | −1.00000000 | −0.94117647 |
| Continuum expression | −1 | −0.94117647 |

**Reported result:** convergence consistent with \(O(a^2)\). On a fixed compact momentum window below the free threshold, smooth projector convergence, dispersion convergence, and a denominator bounded away from zero were offered as an analytical justification.

### D. Integrated exchange strength on a fixed window

Choose \(\Omega=[-0.5,0.5]^3\), \(E=-1.5\), and

\[
(\mathsf Xf)(p)=-\int_\Omega
\frac{f(p')}{1.5+p^2+p'^2+p\cdot p'}
\frac{d^3p'}{(2\pi)^3}.
\]

Analytical bound:

\[
\|\mathsf X\|\le\frac1{1.5(2\pi)^3}\approx0.00268763.
\]

Gauss–Legendre quadrature:

| Nodes per axis | Matrix size | Estimated \(\|\mathsf X\|\) |
|---:|---:|---:|
| 3 | 27 | 0.00205054 |
| 4 | 64 | 0.00204954 |
| 5 | 125 | 0.00204957 |
| 6 | 216 | 0.00204957 |

**Reported result:** a nonzero bounded cutoff continuum exchange operator, with numerical norm approximately **0.00204957**. Its size is window-dependent, not a universal coupling constant.

### E. Restricted inverse below threshold

Using the stated diagonal limit

\[
d(p;E)=\frac{\sqrt{3p^2/4-E}-\gamma}{\pi},
\]

at \(E=-1.5\), \(\gamma=1\),

\[
d(p;-1.5)\ge\frac{\sqrt{1.5}-1}{\pi}\approx0.07153851.
\]

For \(\mathsf D=d-\mathsf X\), the reported lower bound is

\[
\mathsf D\ge0.06885089I>0.
\]

Allowing a conservative \(24a\) diagonal correction at \(a=1/16384\), the message further reported

\[
\mathsf D_a\ge0.06738604I>0
\]

for the corresponding projected finite-spacing comparison.

**Result as scoped in the conversation:** no pole at \(E=-1.5\) in the isolated single-valley momentum-cutoff operator.

**Limits:** this does not exclude poles at other energies or poles induced by coupling to omitted momenta and valleys. The finite-spacing claim requires the exchange correction to be controlled as well as the stated diagonal correction; the underlying proof was not rechecked during extraction. Neither this calculation nor pointwise kernel convergence establishes convergence of the complete uncut operator.

## Overall result of the conversation

The record moved from entropy/repair and geometric-readout tests to action-based propagation, retarded response, localized perturbations, moving composites, and a proposed continuum exchange calculation.

The reported positive matter-physics results include persistent native activity, explicit local response contrasts, nontrivial two-time memory, source-dependent coherent propagation, a finite bound band, and phase/leakage effects in a full three-particle finite sector.

The strongest repeated negative finding is narrower than “OPH fails”: native repair or a geometric readout does not by itself establish physical energy, physical area, a causal physical clock, or a universal responsive metric. Ordinary interaction effects remain available explanations of the measured source-dependent propagation.

At the end of Investigation 22, a full interacting three-particle continuum response was **not established**, and no new gravitational prediction or derived universal gravitational propagation geometry had been obtained.

## Open calculations retained at the endpoint

These are pending work, not completed experiments:

1. Derive the complete multivalley exchange matrix, including spinor factors and momentum-selection rules among all eight valleys.
2. Control high-momentum and complementary helicity channels rather than relying only on a compact low-momentum compression.
3. Establish convergence of the complete continuum contact inverse, preserving antisymmetry and the original coupling.
4. Determine whether two-body tuning fixes the three-body response uniquely, or whether an additional boundary condition/parameter is required.
5. Obtain the full atom–dimer scattering response, poles, residues, and real-frequency boundary values.
6. Reduce the source-dependent response to a propagation operator and distinguish scattering, binding changes, and attenuation from changes in principal kinetic coefficients.
7. Test universality across probes and resolve the reflected-clock many-body vacuum problem before treating the branch as a complete physical gravitational source.

The explicit next calculation proposed in Investigation 22 was item 1: the **multivalley exchange matrix**.

## Provenance and reproducibility gaps

| Material | Available basis for this extraction | Remaining gap |
|---|---|---|
| Investigations 1–17 | Retrieved excerpts of earlier assistant messages | Full original messages, some definitions, subtests, norm conventions, and tables |
| Investigation 17 nearest-neighbor table | Numerical entries recovered | Conflicting recovered time labels |
| Investigation 18 | Substantial direct message | Opening/title and full radial texture expression |
| Investigations 19–22 | Direct complete messages | Underlying scripts, raw output, and independent derivation audit |
| OPH source references | URLs cited in the conversation | Exact commits/release snapshots used in each calculation |

No missing raw data, executable scripts, or unrecovered equations have been invented. For a publication or presentation, attach the original scripts and outputs and verify the mathematical claims against the precise OPH source version before upgrading this conversation record to a validated research report.

## Source links retained from the conversation

- [OPH repository](https://github.com/FloatingPragma/observer-patch-holography)
- [Radial interacting core proof](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/radial_interacting_core/PROOF.md)
- [Moving bound pair](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md)
- [Moving contact scattering proof](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_contact_scattering/PROOF.md)

These links are provenance references copied from the conversation; their current contents were not used to replace or silently update historical results in this extraction.
