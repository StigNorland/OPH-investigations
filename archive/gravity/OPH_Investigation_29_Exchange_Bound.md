# Investigation 29 — The positive exchange spectrum at the eight-valley threshold

## Result and scope

Fix total crystal momentum \(q=(\pi/2,\pi/2,\pi/2)\), infinite spatial volume, the original onsite contact, and reflected energy \(z=-\lambda\), with fixed \(\lambda>0\) and \(\gamma>0\). Let \(P=P_{a,\Lambda}\) keep spectator momenta at crystal distance at least \(a\Lambda\) from **each** of the eight upper-band valleys, retaining both helicities. Three results follow.

1. The spectator diagonal of \(a^{-3}D_a\) on \(P\) is bounded below by \(\sqrt2\,\Lambda/(3\pi^3)-\gamma/\pi\) for \(a\Lambda\le1\).
2. For the full, dimensionless critical exchange operator \(Y_*\) on the momentum torus, the **top of the essential spectrum** is exactly
   \[
   b=\frac{2}{\pi\sqrt3}-\frac13=0.034219263614528\ldots .
   \]
   The resonant p-wave attains this edge by spreading over logarithmic momentum shells. The other valleys and helicities enter a Hilbert–Schmidt remainder.
3. The uniform positive margin for the fixed-energy ultraviolet compression reduces to testing whether \(\sup\sigma(Y_*)<1\). For a uniform *inverse* estimate, it suffices to exclude an eigenvalue **at** 1. The calculation below leaves this discrete eigenvalue test open.

All momenta in the proof are crystal momenta unless a physical cutoff \(\Lambda\) appears explicitly. Integrals over the torus and local momentum charts use \(d^3k/(2\pi)^3\). The infinite-volume order of limits matters for comparison with the finite-box witnesses of Investigation 27.

## 1. Put the three-body problem on one torus

In units of \(a^{-2}\), define the reflected one-particle matrix \(j(k)=3I+\sqrt3\,\sigma\cdot\sin k\). Write \(e_+(k)=3-\sqrt3|\sin k|\) for the reflected energy of the original upper band and \(e_-(k)=3+\sqrt3|\sin k|\) for the other band. Set \(u_*=W_0/2\) and \(\eta=a^2\lambda\). The critical operator below sets the dimensionless energy shift and the dimensionless detuning to zero. This is an auxiliary operator on the original Brillouin torus.

Write the exact contact form as \(a^{-2}D_a=d_a-X_\eta\). For spectator \(i=(k,h)\),
\[
 d_a(i)=u_*-\frac{a\gamma}{\pi}-G_{q-k}\big(e_h(k)+\eta\big),\qquad
 d_*(i)=u_*-G_{q-k}\big(e_h(k)\big).
\]
\(G_K(s)\) is the normalized singlet matrix element of the free two-particle reflected resolvent at offset \(s\) from zero. Its threshold value at \(K=0,s=0\) is \(u_*\). This normalization follows from the [OPH moving bound-pair construction](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md).

Here is the phase convention used for exchange. Denote by \(u_i\) the normalized spinor at label \(i\), and set \(d_{ij}=u_i^T(i\sigma_2)u_j\). Use the spectator coefficient convention in which the three-body contact amplitude for a triple is \(d_{jk} f_i-d_{ik}f_j+d_{ij}f_k\). Conjugating all the spinor factors gives the equivalent conjugate convention. For \(i=(k,h)\) and \(j=(k',h')\), let \(l\) run over the two helicities at momentum \(q-k-k'\). Expansion of the squared amplitude gives
\[
 X_\eta(i,j)=-\sum_l
 \frac{\overline{d_{jl}}\,d_{il}}{\eta+e_i+e_j+e_l}.
 \tag{1}
\]
The pair diagonal counts each unordered nonspectator pair once. The exchange kernel acts with the ordered integration in \(j\), so (1) has no additional factor of two. Equal-momentum coincidences have zero measure. Changes of local spinor phases amount to unitary changes of coordinates.

The weighted exchange operators are \(Y_*=d_*^{-1/2}X_0 d_*^{-1/2}\) on the full torus, and \(Y_{a,\Lambda}=P d_a^{-1/2}X_\eta d_a^{-1/2}P\) on the cutoff space wherever \(d_a>0\). The estimates below justify the bounded extension in the first definition. A positive exchange eigenvalue reduces the contact lower bound.

## 2. A diagonal bound on the entire ultraviolet region

Let \(H_t(k)=\exp[-t j(k)]\). Time reversal of the second spin in the singlet gives
\[
 G_K(s)=\int_0^\infty e^{-ts} F_t(K)\,dt,\qquad
 F_t(K)=\frac12\int\operatorname{tr}[H_t(v)H_t(v-K)]\,dv/(2\pi)^3.
\]
In particular \(0\le F_t(K)\le F_t(0)\) by Hilbert–Schmidt Cauchy–Schwarz. The exact loss is
\[
 F_t(0)-F_t(K)=\tfrac14\int\|H_t(v)-H_t(v-K)\|_{\rm HS}^2\,dv/(2\pi)^3 .
 \tag{2}
\]
For \(K\ne0\) on the torus and \(t>0\), equality would force \(j(v)=j(v-K)\) almost everywhere by the unique Hermitian logarithm. The three independent sine components exclude that translation. Thus \(G_K(0)<G_0(0)\) for every \(K\ne0\). The threshold integrals are finite. Indeed \(F_t(0)\le C(1+t)^{-3/2}\) by the dispersion bound below, and this also proves continuity in \((K,s)\) for \(s\ge0\) by dominated convergence. Only the upper spectator at \(k=q\) has \(d_*=0\).

Write \(r(k)=\operatorname{dist}(k,\mathcal V)\) for the distance to the eight-valley set. Rationalizing the upper-band dispersion and bounding each sine on the nearest-valley cube gives
\[
 \frac{2}{\pi^2}r(k)^2\le e_+(k)\le r(k)^2 .
\]
At \(K=0\), \(G_0(s)=\tfrac12\sum_{h=\pm}\int (2e_h(v)+s)^{-1}dv/(2\pi)^3\). To lower-bound \(G_0(0)-G_0(s)\), keep only the upper band on the eight disjoint balls \(r\le\min(\sqrt{s},1)\). There \(2e_+\le2r^2\) and \(2e_++s\le3s\). The integrand including the factor \(1/2\) is at least \(1/(12r^2)\). Integrating gives
\[
 G_0(0)-G_0(s)\ \ge\ \frac{\min(\sqrt{s},1)}{3\pi^2}.
 \tag{3}
\]
Since \(G_K(s)\le G_0(s)\), for either helicity on \(P\), \(a\Lambda\le1\),
\[
 a^{-1}d_a\ \ge\ c_0\Lambda-\gamma/\pi,\qquad c_0=\sqrt2/(3\pi^3).
 \tag{4}
\]
Here \(a^{-1}d_a\) is the diagonal of **\(a^{-3}D_a\)**. Exchange still has to be controlled.

## 3. Isolate the singular exchange kernel, retaining its sign

Choose a fixed small ball \(r<\rho_0\) around \(q\) and a smooth upper-band spinor gauge there and around \(-q\). Set \(k=q+x,\ k'=q+y\). Denote \(r=|x|,\ s=|y|\), and \(\alpha=\sqrt3/(2\pi)\).

For the resonant spectator, the pair total momentum is \(-x\). Its dimensionless exterior energy offset above the exact moving pair edge equals \(3r^2/4+O(r^4)\), because the spectator contributes \(r^2/2\) and the edge shift contributes \(r^2/4\). Equation (1) in the OPH moving bound-pair construction gives an error \(O(r^2)\) in the contact diagonal at this offset. Hence
\[
 d_*(q+x,+)=\alpha r+O(r^2).
 \tag{5}
\]
Every other valley-helicity diagonal is bounded below on sufficiently small fixed balls by continuity and (2).

The third momentum in (1) is \(-q-x-y\). At \(q\) and \(-q\) the upper-band spinors are orthogonal, so the product of singlet determinants in the upper third-particle channel equals \(+1\) at the centers. Spinor changes are \(O((r+s)^2)\) in the chosen gauge because the sine vectors are stationary there. The upper three-particle denominator is \(r^2+s^2+x\cdot y+O((r+s)^4)\); the lower third-particle denominator is bounded away from zero. Equations (1) and (5) give the following homogeneous kernel on the resonant channel:
\[
 H(x,y)=-\frac{1}{\alpha\sqrt{rs}\,(r^2+s^2+x\cdot y)} .
 \tag{6}
\]
Let \(H_B\) be this operator compressed to the ball \(r<\rho_0\), embedded by zero on all other contact channels. Then
\[
                    Y_* = H_B + R,\qquad R\text{ is Hilbert–Schmidt}.
 \tag{7}
\]

**Proof of the remainder estimate.** On the resonant product of balls, the difference kernel is bounded by
\[
 C\frac{r+s}{\sqrt{rs}(r^2+s^2)} .
\]
This follows from (5), the spinor estimate, and \(r^2+s^2+x\cdot y\ge(r^2+s^2)/2\). With one resonant spectator and one detuned spectator in valley balls, the exact weighted kernel is bounded by \(C/[\sqrt r(r^2+s^2)]\), taking \(r\) on the resonant leg. With both spectators detuned it is bounded by \(C/(r^2+s^2)\). These estimates hold also for lower helicities and follow from (1) using \(e_i+e_j\ge c(r^2+s^2)\). Each displayed bound has integrable square against \(r^2s^2\,dr\,ds\), as is seen by splitting at \(r=s\). If either spectator is outside all the balls, its energy has a positive lower bound, and the only possibly unbounded weight on the other leg is \(O(r^{-1/2})\), also square integrable. There are finitely many valley and spin labels. This proves (7) while allowing all intervalley matrix elements.

## 4. The exact upper essential edge

Rotational invariance of (6) allows decomposition into spherical harmonics of degree \(\ell\). On each radial sector put \(u=\log r\) and absorb the radial measure with \(f(r)\mapsto r^{3/2} f(r)\). Before compression, the convolution kernel for \(Y\) in that sector is
\[
 L_\ell(u)=-\frac{1}{2\pi\sqrt3}
            \int_{-1}^{1}\frac{P_\ell(t)}{2\cosh u+t}\,dt .
 \tag{8}
\]
The prefactor is \(1/(4\pi^2\alpha)\) from the azimuthal integral and normalized momentum measure.

To determine the sign in Fourier space expand \((2\cosh u+t)^{-1}\) in powers of \(-t/(2\cosh u)\). The moments \(M_{n\ell}=\int_{-1}^1 t^nP_\ell(t)\,dt\) vanish unless \(n\ge\ell\) and \(n-\ell\) is even. In the surviving cases they equal \(2n!/[(n-\ell)!!(n+\ell+1)!!]\), by Rodrigues' formula. The Fourier transform of \((2\cosh u)^{-m}\) is nonnegative, as follows by \(v=e^{2u}\) from \(|\Gamma((m+i\xi)/2)|^2/[2\Gamma(m)]\). The series converges in \(L^1(du)\). All even \(\ell\) therefore give nonpositive quadratic forms. For odd \(\ell\), \(L_\ell\ge0\) pointwise, so its maximum Fourier multiplier occurs at zero frequency. The moments decrease with \(\ell\) in steps of two, with ratio \((n-\ell)/(n+\ell+3)\). The largest positive multiplier is thus the \(\ell=1\) value at zero frequency.

Using \(\int_{\mathbb R}du/(2\cosh u+t)=2\arccos(t/2)/\sqrt{4-t^2}\),
\[
 \int_{\mathbb R}L_1(u)\,du
  =-\frac{1}{2\pi\sqrt3}\int_{-1}^{1}
    \frac{2t\,\arccos(t/2)}{\sqrt{4-t^2}}\,dt
  =\frac{2}{\pi\sqrt3}-\frac13=b.
 \tag{9}
\]
The last integral uses \(t=2\sin\theta\). The s-wave zero-frequency multiplier, with the same normalization, is \(-\pi/(6\sqrt3)\). Keeping only absolute values would lose this sign.

Compression to a radial ball preserves the upper form bound \(H_B\le bI\). Conversely take normalized p-wave radial functions constant in \(u\) over intervals of length tending to infinity, translated so their right endpoints tend to \(-\infty\). They converge weakly to zero. Their full-line Fourier densities concentrate at zero, so \(\|(H_B-b)f_n\|\to0\) by (8) and compression. The compact operator \(R\) sends these weakly null packets to zero in norm. Weyl's criterion and (7) now give
\[
                      \sup\sigma_{\rm ess}(Y_*)=b.
 \tag{10}
\]
Equivalently, if \(S_\rho\) keeps both helicities on the union of *all* eight balls of radius \(\rho\), then \(\sup\sigma(S_\rho Y_* S_\rho)\to b\) on its range as \(\rho\downarrow0\): \(S_\rho\to0\) strongly and \(R\) is compact. Only finitely many eigenvalues of \(Y_*\), counted with multiplicity, can lie at or above \(1\).

## 5. Transfer to fixed physical energy and shrinking lattice spacing

The auxiliary critical torus controls the original family uniformly. For \(a\Lambda\le1\) and \(\Lambda\) sufficiently large at fixed \((\lambda,\gamma)\),
\[
 \|Y_{a,\Lambda}-P Y_*P\|\ \le\
 C\left(\frac{\gamma}{\Lambda}+\frac{\lambda}{\Lambda^2}\right).
 \tag{11}
\]
Both sides act on the range of \(P\). The constant is independent of \(a,\Lambda\).

To see this, (2) and \(F_t(0)\le C(1+t)^{-3/2}\) give
\[
 0\le G_K(e)-G_K(e+\eta)\le C\eta/\sqrt e,\qquad 0<e\le6,
\]
by \(1-e^{-t\eta}\le t\eta\). On \(P\), \(e\ge c(a\Lambda)^2\), and (3) gives \(d_*\ge c\min(\sqrt e,1)\). Thus \(d_a/d_*=1+O(\gamma/\Lambda+\lambda/\Lambda^2)\) uniformly. In (1), changing the free denominator from \(E=e_i+e_j+e_l\) to \(E+\eta\) has relative error at most \(C\lambda/\Lambda^2\).

For this last kernel estimate one needs a *bounded operator majorant*. Partition the two torus variables into nearest-valley cells. After weighting with \(d_*^{-1/2}\), the sum of the absolute spin contractions divided by \(E\) in each cell pair is at most
\[
                  \frac{C}{\sqrt{rs}\,(r^2+s^2)}.
\]
This kernel is bounded on \(L^2(d^3x)\). Schur's test with weight \(r^{-3/2}\) reduces its radial integral to \(\int_0^\infty ds/(r^2+s^2)=\pi/(2r)\). This absolute majorant controls the *error* in (11); the spectral coefficient in (9) uses the signed operator. Applying both relative bounds proves (11).

For fixed \(\Lambda\), \(P_{a,\Lambda}\to I\) strongly as \(a\to0\). Hence the Rayleigh supremum of \(P Y_*P\) on its range tends to \(\sup\sigma(Y_*)\). In particular
\[
 \lim_{\Lambda\to\infty}\limsup_{a\to0}\sup\sigma(Y_{a,\Lambda})
  =\sup\sigma(Y_*),
 \tag{12}
\]
and the same equality holds with the inner limit inferior. Equations (4) and (11) show that \(\sup\sigma(Y_*)<1\) would give the desired positive lower bound of order \(\Lambda\) for the full ultraviolet compression of \(a^{-3}D_a\). A spectral supremum of \(1\) or greater would preclude a uniform strict margin for the *weighted* exchange.

## 6. Which discrete test is necessary for the inverse?

Define \(B=I-H_B\ge(1-b)I\) and the self-adjoint Hilbert–Schmidt operator \(T=B^{-1/2}R B^{-1/2}\). The identity
\[
                    I-Y_* = B^{1/2}(I-T)B^{1/2}
\]
makes the distinction precise. Strict positivity requires \(\sup\sigma(T)<1\). Invertibility only requires that \(1\) is not an eigenvalue of \(T\).

The latter condition suffices even after the momentum compression. Extend compressed operators by zero and write \(B_P=I-PH_BP\) on the full torus. Then \(B_P\ge(1-b)I\) and \(B_P^{-1/2}\to B^{-1/2}\) strongly for fixed \(\Lambda\). Compactness of \(R\) implies
\[
 B_P^{-1/2}P R P B_P^{-1/2}\ \longrightarrow\ T
 \quad\text{in norm}.
\]
Hence if \(1\) is excluded, \(I-PY_*P\) has a bounded inverse for sufficiently small \(a\), with a bound depending on \(B,T\) that can be chosen independent of fixed \(\Lambda\) once \(a\Lambda\) is small enough. Equation (11) transfers this gap to \(I-Y_{a,\Lambda}\) for large \(\Lambda\). Finally (4) supplies the outer weights in the inverse:
\[
 \left\|\big[P(a^{-3}D_a)P\big]^{-1}\right\|
 \ \le\ \frac{C'}{c_0\Lambda-\gamma/\pi}=O(\Lambda^{-1}).
\]
This last display is **conditional** on the discrete test. An eigenvalue strictly above \(1\) would spoil positivity but would not, on its own, refute the inverse estimate.

For a rigorous certificate, a finite-rank approximation \(T_N\) with a proved error \(\|T-T_N\|\le\epsilon_N\) would suffice. Compare \(\sup\sigma(T_N)+\epsilon_N\) with \(1\) for positivity, or compare \(\operatorname{dist}(1,\sigma(T_N))\) with \(\epsilon_N\) for invertibility. Raw finite-box eigenvalues do not provide \(\epsilon_N\). No such numerical enclosure is asserted here. The proof concerns the strictly ultraviolet three-body contact compression on the infinite lattice. Further sector matching would still be required for the complete microscopic resolvent limit.

## Model sources

- [OPH moving bound-pair construction](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md) gives the Weyl hopping, critical tuning, all-valley pair normalization and the moving exterior contact estimate used in (5).
- [OPH moving contact scattering](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_contact_scattering/PROOF.md) gives the reflected additive generator and its fixed-particle-number interpretation.

