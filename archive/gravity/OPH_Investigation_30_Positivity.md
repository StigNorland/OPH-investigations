# Investigation 30 — A certified upper bound on the full three-body exchange operator

## The positivity test

On the infinite lattice at total crystal momentum $q=(\pi/2,\pi/2,\pi/2)$, with the critical coupling and reflected clock of Investigation 29, the full weighted exchange operator obeys
$$
                      \sup\sigma(Y_*) < 0.977.
$$
In particular, every isolated eigenvalue lies below 1. The proof is computer-assisted. The number is a one-sided enclosure and carries no claim about the location of the largest true eigenvalue. Both helicities, all eight spectator valleys, and every crystal momentum enter the estimate.

For fixed $\lambda>0$, $\gamma>0$, sufficiently large physical cutoff $\Lambda$, and sufficiently small $a$ with $a\Lambda\le1$, Investigation 29 then gives
$$
 P(a^{-3}D_a(q,-\lambda))P
 \ \ge\ 0.0115\left(\frac{\sqrt2}{3\pi^3}\Lambda-\frac{\gamma}{\pi}\right)P.
 \tag{1}
$$
Here $P$ keeps both helicities outside crystal-radius $a\Lambda$ of every upper-band valley. The inverse on its range is $O(\Lambda^{-1})$. This closes the strictly ultraviolet positivity and inverse obligations at this momentum and negative energy. Coupling to the retained and intermediate sectors, a complete physical resolvent comparison, and positive-energy breakup require separate arguments.

## 1. Sum the valley amplitudes before taking an absolute value

Write a spectator momentum as $k=q+x+\pi m$ with $m\in\{0,1\}^3$, $x\in[-\pi/2,\pi/2]^3$. The fiber has eight equally weighted valley labels. Write $\chi_j(m)=(-1)^{m_j}$ and $\chi_0=1$. At either helicity the reflected energy is $e=3\pm\sqrt3|\cos x|$, independent of $m$. Use $s$ for the second spectator energy, $S=e+s$, $D=S(S+6)$, and $Z=\sum_j\sin^2(x_j+y_j)$.

For clarity, the signed exchange kernel before diagonal weighting is the one in Investigation 29:
$$
 X(i,j)=-\sum_{l}
 \frac{\overline{(u_j^T i\sigma_2 u_l)}(u_i^T i\sigma_2 u_l)}
      {e_i+e_j+e_l}, \qquad k_l=q-k_i-k_j .
$$
The two third-particle helicities can be summed exactly. The resulting spin matrix between conjugate external spinors has scalar coefficient
$$
 A=\frac{S+3}{D+3Z}.
$$
Its three Pauli coefficients have absolute values $\sqrt3|\cos(x_j+y_j)|/(D+3Z)$ and carry the valley character $\chi_j(m)\chi_j(n)$. For example, in the displayed spinor convention the intervening matrix before applying the exchange minus sign is the inverse of $(S+3)I+\sqrt3\sum_j\chi_j(m)\chi_j(n)\cos(x_j+y_j)\overline{\sigma_j}$. This follows directly from the determinant contraction and the two-by-two Pauli inverse.

Choose
$$
 R(S)=\tfrac12\left[\frac1{S+3}+\frac{S+3}{S(S+6)}\right].
$$
It is a positive linear combination of $1/(S+c)$ for $c=0,3,6$. The term $-R(e+s)$ times the external spinor Gram matrix is negative semidefinite, because $1/(e+s+c)=\int_0^\infty e^{-t(e+s+c)}dt$. Multiplication by the diagonal weights preserves this sign. One may first take test functions supported away from zero energy and extend the upper form estimate by density.

Since $A$ lies between the two expressions averaged in $R$, the remaining scalar coefficient satisfies $|A-R|\le9/[2(S+3)D]$. The residual kernel uses only four characters, $\chi_0,\ldots,\chi_3$. Let $d_m$ be the infinite-volume critical spectator diagonal at a fixed $x,h$. The norm of the weighted map to the four spinor coefficients is $v(x,h)$, where
$$
 v^2=\left\|d^{-1/2}Gd^{-1/2}\right\|,\qquad
 G_{mn}=\frac18\sum_{\alpha=0}^3\chi_\alpha(m)\chi_\alpha(n)\,
            \langle w_m,w_n\rangle .
$$
Here $w_m$ are the external spinors in the conjugate convention. The factor $1/8$ is the normalized valley measure. This map is the restriction of a normalized valley Fourier transform after embedding each scalar amplitude along a unit spinor. In particular $0\le G\le I$.

Sandwiching the four diagonal character blocks between these maps bounds the residual kernel norm by
$$
 v(x,h)v(y,h')\max\left\{\frac{9}{2(S+3)D},\,
                                     \frac{\sqrt3}{D+3Z}\right\}.
 \tag{2}
$$

## 2. Bound the spinor weights

Write $P_e=e(6-e)/3=\sum_j\sin^2 x_j$ and $\tau_e=\min(e,6-e)$. The unweighted matrix $G$ has diagonal $1/2$. Its off-diagonal entries vanish at Hamming distance two by summation of the characters, and at distance three by spinor orthogonality. In a row the three remaining entries have squared moduli $(1-n_j^2)/16$, $n_j=\cos x_j/|\cos x|$. Their sum is $1/8$. At the isolated spin degeneracies one can work almost everywhere.

Let $a_1$ bound $1/d_0$ at valley label $m=0$ and all other inverse diagonals as well, and let $b_1$ bound $1/d_m$ for each $m\ne0$, with $a_1\ge b_1$. Two elementary bounds give
$$
 v^2\le \min\left\{\frac{a_1+b_1}{2},\
 \frac{a_1/2+b_1+\sqrt{(a_1/2-b_1)^2+a_1b_1/2}}{2}\right\}.
 \tag{3}
$$
For the first bound use $d^{-1}\le b_1I+(a_1-b_1)|0\rangle\langle0|$ in the equivalent product with $G^{1/2}$. For the second, split off the $m=0$ row. The off-diagonal block has norm at most $\sqrt{a_1b_1/8}$ and the other diagonal block has norm at most $b_1$.

The lower bounds on the spectator diagonals use
$$
 d^{(0)}(e)=G_0(0)-G_0(e)
 =\sum_{h}\int\frac{e}{4v_h(k)(2v_h(k)+e)}\,\frac{d^3k}{(2\pi)^3},
$$
where $v_h$ is the one-particle energy in the pair loop. To quantify additional detuning, let $H_t(k)=\exp[-t(3I+\sqrt3\,\sigma\cdot\sin k)]$. The heat-kernel autocorrelation in Investigation 29 expresses $G_0(e)-G_K(e)$ as a sum of nonnegative Fourier weights times $1-\cos(n\cdot K)$. Retaining just the six $n=\pm\hat e_j$ gives
$$
 G_0(e)-G_K(e)\ge 2A_1(e)\sum_j(1-\cos K_j),\qquad
 A_1(e)=\frac19\int_0^\infty e^{-(6+e)t}
             \langle r\sinh(\sqrt3rt)\rangle^2\,dt,\quad r=|\sin k|.
$$
Each direction gives the same coefficient by permutation symmetry. The verifier takes the first 13 terms of the positive $\sinh$ series, squares them, and integrates exactly term by term. The coefficients use rational moments obtained from $\langle\sin^{2j}k_1\rangle=\binom{2j}{j}/4^j$.

Since $K=q-k$, one has $\cos K_j=\chi_j(m)\cos x_j$. Cauchy–Schwarz gives $3-\sum\cos x_j\ge\tau_e$ and $\min_j\cos x_j\ge\sqrt{(1-P_e)_+}$. Thus valid choices for the two inverse bounds in (3) are
$$
 a_1=\frac1{d^{(0)}(e)+2A_1(e)\tau_e},\qquad
 b_1=\frac1{a_1^{-1}+4A_1(e)\sqrt{(1-P_e)_+}}.
$$
Lower enclosures for the denominators are used in the actual calculation.

## 3. Integrate over the relative signs

Apply the positive-kernel Schur test to (2), with test function $v(x,h)F(e)$, where $F>0$ is specified below. For a fixed $x$, the eight sign choices of $y$ have equal measure; the weights and energy are independent of these signs. Conditional on coordinate magnitudes, the mean of $Z$ is
$$
 Z_0=\sum_j(u_j+v_j-2u_jv_j),\quad u_j=\sin^2 x_j,\quad v_j=\sin^2 y_j .
$$
In particular $0\le Z\le2Z_0$ and
$$
 Z_0\ge z=\max\{0,\ P_e+P_s-2P_eP_s,\ |P_e-P_s|\}.
$$
The first nontrivial term uses $\sum u_jv_j\le P_eP_s$; the second uses $u+v-2uv\ge|u-v|$ on $[0,1]$. The function of $Z$ inside (2) is convex. Its chord on $[0,2Z_0]$ upper-bounds its average by the mean of its two endpoint values. At zero the Pauli coefficient bound dominates. The resulting energy kernel is
$$
 L(e,s)=\frac{\sqrt3}{2}\left[
   \frac1D+\max\left\{\frac{9}{2\sqrt3(S+3)D},\,\frac1{D+6z}\right\}\right].
 \tag{4}
$$
Let $d\mu(s)$ be the pushforward of the normalized reduced cube measure, summed over the two helicities. Writing $V(s)$ for the right side of (3) with exact bounds, it suffices to prove
$$
 \sup_{0<e\le6}\frac1{F(e)}\int L(e,s)V(s)F(s)\,d\mu(s)<1 .
 \tag{5}
$$
The valley contribution has already been summed in (2). The total mass of $\mu$ is two. Both the row and column inequalities follow from symmetry. Bounding (5) establishes an upper form bound for $Y_*$, even if the negative spectrum has larger absolute magnitude.

## 4. Certified integration, including zero energy

The Schur weight was chosen to give slack in (5). With $\epsilon=2^{-20}$ use $F(e)=e^{-1/2}$ below $\epsilon$ and
$$
 F(e)=\frac{e^{-1/2}+28}{1+7\sqrt e+(29/4)e}
$$
above it. Schur's test permits the jump. The upper branch of $F$ is decreasing.

For $0<s<s_0=1/8$, only the upper-band valley contributes to the reduced energy density. Set $u_j=\sin x_j$ in the positive octant and $|u|=\sqrt{P_s}$. The density is
$$
 \frac4{\pi^2}\sqrt{P_s}(1-s/3)\,
 \left\langle\prod_j(1-u_j^2)^{-1/2}\right\rangle_{\rm angles}.
$$
The angular factor is between 1 and $1/\sqrt{1-P_s}$. For a lower bound on $d^{(0)}(e)$ above, this gives the low-energy density bound $4\sqrt{2s}(1-s/2)/\pi^2$. Its integral against $e/[4s(2s+e)]$ is
$$
 C(e)=\frac{2}{\pi^2}\sqrt e(1+e/4)\arctan\sqrt{2s_0/e}
       -\frac{\sqrt2}{2\pi^2}e\sqrt{s_0}.
$$
The rest of $d^{(0)}$ is bounded from below with angular cells entirely inside $s\ge s_0$, evaluating the decreasing integrand at upper energy endpoints.

For $s<\epsilon$, $C(s)/\sqrt s$ has a uniform lower bound from $\arctan t\ge\pi/2-1/t$. Using this bound, (3), and the density upper bound gives $V(s)\,d\mu/ds<0.906$ throughout this interval. The verifier uses the looser rational bound $59/64$. With $L(e,s)\le\sqrt3/[6(e+s)]$, the origin integral reduces to
$$
 \int_0^\epsilon\frac{ds}{\sqrt{s}(e+s)}
          =\frac{2}{\sqrt e}\arctan\sqrt{\epsilon/e}.
$$
For output rows $0<e<\epsilon$, use 256 intervals in $\sqrt{e/\epsilon}$ and take the finite normalized limit down to zero. No low-energy cell is omitted.

For $s\ge s_0$, divide the ordered positive octant into angular boxes and include their exact permutation multiplicities. Enclose $\sum\sin^2x_j$ by integer endpoints on a $2^{-42}$ grid, then compare against exact rational values of $P_s$ on dyadic energy-bin endpoints. A box crossing $s_0$ is included in the upper sum and omitted from the lower sum there. Each upper-sum box is assigned once to its lower energy bin and the largest possible upper energy in the group is retained. Consequently moving an integration point inside its cell cannot invalidate the estimate. Between $\epsilon$ and $s_0$ the energy-density upper formula handles whole intervals directly. Equation (4) is upper-bounded on each product of energy enclosures.

The accompanying Python verifier uses rational arithmetic for the moment coefficients and energy cuts, interval evaluation for the trigonometric functions, and outward-rounded IEEE binary64 operations for the arrays. Positive sums include an explicit summation error allowance. It uses the standard round-to-nearest binary64 operations and correctly rounded square root. The angular lattice here partitions a continuous integral; no finite periodic box is substituted for the physical problem.

| Energy subdivisions per octave | Angular cells per axis | Regular energy intervals | Maximum regular-row upper bound | Maximum origin-row upper bound |
|---:|---:|---:|---:|---:|
| 128 | 384 | 2,880 | 0.9821870 | 0.8585589 |
| 256 | 512 | 5,760 | 0.9768495 | 0.8570517 |

Table entries are rounded upward. Each row independently suffices for positivity. The finer calculation gives the stated $0.977$ cap. Its largest certified regular-row ratio occurs on $[0.00112152099609375,0.001125335693359375]$. A row determining this enclosure need not be the support of a physical eigenfunction.

To reproduce the fine calculation, run `python oph30_verify.py`. To reproduce the first row, run `python oph30_verify.py 128 384`. The reported runs used Python 3.12.14, NumPy 2.3.5, and mpmath 1.3.0.

## 5. Return to fixed physical energy

Investigation 29 bounded the weighted finite-spacing comparison error by $C(\gamma/\Lambda+\lambda/\Lambda^2)$ in infinite volume. Choose $\Lambda$ sufficiently large that this error is at most $0.0115$, half of the conservative critical gap $1-0.977$. Since the compressed critical operator has the same upper bound, $I-Y_{a,\Lambda}\ge0.0115 I$. Applying the full diagonal lower bound from Investigation 29 proves (1). The estimate gives an asymptotic cutoff condition; the comparison constant has not been evaluated to give a particular numerical $\Lambda$ at finite spacing. Combining the inverse with the previously established $O(\Lambda^{-1/2})$ coupling from a fixed packet bounds its direct ultraviolet Schur feedback by $O(\Lambda^{-2})$.

[Investigation 29 — critical comparison and fixed-energy transfer](https://chatgpt.com/library?file_id=libfile_24bf5daa966881919015dc6560eeec20&account_id=personal) · [OPH two-body model and normalization](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md)

