# Investigation 31 — Joint elimination of the intermediate and ultraviolet contact channels

## Result

Work in infinite volume at total crystal momentum $q=(\pi/2,\pi/2,\pi/2)$, with the original OPH onsite contact, reflected energy $z=-\lambda$ and fixed $\gamma>0$. Set $A_a=a^{-3}D_a(q,-\lambda)$. The retained space is the single resonant upper-band spectator with physical momentum $|p|\le R$. Its complement includes *every* other contact label.

Three conclusions follow from the critical spectral certificate of Investigation 30.

1. **One inverse controls the whole complement.** Set $\delta=0.023$ and $c_0=\sqrt2/(3\pi^3)$. For $\lambda>0$, $aR\le1/2$ and $\mu_R=\delta c_0R-\gamma/\pi>0$, the compression of $A_a$ to this complement is at least $\mu_R I$. The estimate includes repeated transitions between intermediate and ultraviolet momenta.
2. **The exact Schur complement on the retained ball converges in operator norm** as $a\downarrow0$ with $R$ fixed as above. Its limit is the Schur complement of the continuum atom–dimer contact operator on the same ball. Virtual excursions outside the ball survive in the limiting formula.
3. **For every fixed $\lambda>\gamma^2$, the full scaled contact inverse converges in operator norm** after the valley momentum charts are identified explicitly. Its limit acts by the continuum contact inverse on the resonant channel and by zero on the fifteen detuned contact channels. The response at $\gamma=1,\lambda=1.5$ is included. This is a contact-space theorem at the specified total momentum. A comparison on the physical three-particle Hilbert space also needs the free propagation and contact-to-particle maps.

## 1. A single form inequality before any elimination

Use the dimensionless free three-particle generator $J^{(0)}=a^2J_{a,3}^{(0)}$, the contact map $C$, the threshold constant $u_*=W_0/2$ and $\eta=a^2\lambda$. On the fixed momentum torus,
$$
 A_a=\frac1a\left[u_*I-C(J^{(0)}+\eta)^{-1}C^\dagger\right]
              -\frac{\gamma}{\pi}I .
$$
At $\eta=0$ the contact sandwiched resolvent denotes its finite threshold form limit. Writing the threshold contact form as $d_*^{1/2}(I-Y_*)d_*^{1/2}$, the certified inequality $\sup\sigma(Y_*)<0.977$ gives
$$
 \boxed{\quad A_a\ \ge\ \frac{\delta}{a}d_*-\frac{\gamma}{\pi}I .\quad} \tag{1}
$$
Indeed, increasing $\eta$ decreases the free resolvent as a positive quadratic form. Sandwiching it with the *same* antisymmetric $C$ preserves that order, and its coefficient in $A_a$ is negative. This argument retains the entire exchange operator. It requires no order relation for the separated exchange kernels.

At $k=q+\pi m+x$, $|x_j|\le\pi/2$, the critical diagonal is
$$
 d_*(k,h)=G_0(0)-G_{q-k}(e_h(k)),\qquad
 e_\pm=3\mp\sqrt3\,|\cos x| .
$$
Use the following two consequences of Investigations 29 and 30.

- On the upper band, $e_+\ge2|x|^2/\pi^2$ and $d_*\ge\min(\sqrt{e_+},1)/(3\pi^2)$. Thus $d_*\ge c_0 aR$ when $|x|\ge aR$ and $aR\le1$.
- On the fifteen labels other than $(m,h)=(0,+)$, $d_*\ge g=3/343$ everywhere. For $e_h\ge1$ the preceding diagonal bound for either helicity gives $1/(3\pi^2)>g$. For $e_h<1$ on a detuned label, $m\ne0$, so $\sum_j(1-\cos((q-k)_j))\ge1$, where the cosine is applied coordinatewise. The six nearest Fourier modes give a contribution at least $2A_1(e_h)$. Keeping just the linear term of $\sinh$ in Investigation 30 gives $A_1(e)\ge3/[2(6+e)^3]$. This proves the stated gap.

Write $P_R$ for the retained resonant ball and $Q_R=I-P_R$. If $aR\le1/2$, then $c_0aR\le c_0/2<g$, so (1) gives
$$
 C_{a,R}:=Q_RA_aQ_R\ \ge\ \mu_R Q_R,\qquad
 \|C_{a,R}^{-1}\|\le\frac1{\mu_R}. \tag{2}
$$
Inverses of compressions always act on their ranges. A sufficient radius is $R>910.287\,\gamma$. Its size reflects the conservative bound used on the whole torus. For example, with $\gamma=1$, $a=1/16384$, $R=2000$ gives $\mu_R>0.38105$ and an inverse-norm bound below $2.625$. This is an explicit check of (2), independent of any finite-box calculation. Later convergence statements do not assign a lattice spacing for a requested accuracy.

## 2. Compare the two contact spaces

Let $\nu(dp)=d^3p/(2\pi)^3$ and $\mathscr H=\bigoplus_{m,h}L^2(\mathbb R^3,\nu)$. The chart isometry $U_a$ sends a lattice amplitude to
$$
 (U_af)_{m,h}(p)=a^{3/2} f_h(q+\pi m+ap),\qquad
 p\in[-\pi/(2a),\pi/(2a)]^3 ,
$$
and zero outside that cube. Use a smooth helicity gauge near each valley and any measurable completion elsewhere. Write $J$ for the inclusion of a single continuum amplitude in the resonant component. Once the retained ball fits inside the cube, $P_R\mathscr H$ is the same space at every spacing. Operators on the embedded lattice are extended by zero when appropriate.

On the resonant component the continuum operator, specified by its form, is
$$
 (\mathcal D_\lambda f)(p)=d_\lambda(p)f(p)+
  \int\frac{f(s)}{\lambda+|p|^2+|s|^2+p\cdot s}\,\nu(ds),\qquad
 d_\lambda(p)=\frac{\sqrt{\lambda+3|p|^2/4}-\gamma}{\pi}. \tag{3}
$$
The plus sign in front of the integral comes from subtracting the signed fermionic exchange. The natural form domain is $L^2((1+|p|)\nu)$. The exchange form is bounded with this weight: after weighting by $|p|^{-1/2}$ on each side its absolute kernel is bounded by $2/[\sqrt{|p||s|}(|p|^2+|s|^2)]$. Schur's test with weight $|p|^{-3/2}$ uses $\int_0^\infty du/(r^2+u^2)=\pi/(2r)$. On compactly supported resonant tests, (1) also transfers to $\mathcal D_\lambda\ge\delta\alpha |p|-\gamma/\pi$, with $\alpha=\sqrt3/(2\pi)$, by the following local limits. Together these bounds give a closed semibounded form, including on the exterior of a ball.

Two convergence facts will be used:

- On each fixed resonant ball, the diagonal of $A_a$ converges uniformly to $d_\lambda$. The moving pair edge contributes $|p|^2/4$ and the spectator contributes $|p|^2/2$. The OPH exterior two-body estimate then gives an error $O_{\lambda,R}(a)$ in the scaled diagonal. At criticality $d_*(q+ap,+)/a\to\alpha |p|$ uniformly on bounded balls.
- After the change of variables the exchange kernel of $A_a$ has a factor $a^2$ in front of the dimensionless free denominators. Each spin determinant has magnitude at most one and there are two third-particle helicities. Consequently every chart-to-chart kernel satisfies
$$
 |K^a_{ij}(p,s)|\le
 \frac{2}{\lambda+(2/\pi^2)(|p|^2+|s|^2)} . \tag{4}
$$
  On bounded physical momenta the kernels have pointwise limits by expansion at the valley centers. On resonant-to-resonant legs this gives the kernel of (3). Other upper-band legs can have nonzero exchange limits. For one momentum restricted to a fixed ball, the square of (4) is integrable in both variables, even with the other momentum unrestricted. Thus the corresponding integral operators converge in Hilbert–Schmidt norm after the chart embedding. In particular $P_RA_aP_R\to P_R\mathcal D_\lambda P_R$ in norm, and $B_{a,R}=Q_RA_aP_R$ converges in Hilbert–Schmidt norm to a compact operator $B_R$ into all the exterior contact channels. Its resonant component is $Q_R^{\rm res}\mathcal D_\lambda P_R$. Here $Q_R^{\rm res}$ selects $|p|>R$ in the single continuum channel.

## 3. Identify the inverse in the feedback term

The exterior inverse need only converge weakly before it is sandwiched between the compact couplings. Fix $g\in\mathscr H$ and let $f_a$ be the embedded exterior solution with right-hand side the projection of $g$ onto the lattice exterior. Equations (1) and (2) give
$$
 \|f_a\|\le \mu_R^{-1}\|g\|,\qquad
 \delta\langle f_a,(d_*/a)f_a\rangle
 \le \|g\|\|f_a\|+\frac{\gamma}{\pi}\|f_a\|^2 . \tag{5}
$$
The total norm in the fifteen detuned components is $O(\sqrt a)\|g\|$ by the gap $g_{\rm det}=3/343$. On the resonant chart $d_*/a\ge c|p|$ for a constant independent of $a$: use $|ap|\le\sqrt3\pi/2$ in the diagonal lower bound of section 1. Hence any weakly convergent subsequence has a resonant limit $f$ in the exterior form domain.

Test the exterior equation against a smooth resonant $\phi$ compactly supported in $|p|>R$. The resonant component of $Q_RA_a\phi$ converges in $L^2$ to $Q_R^{\rm res}\mathcal D_\lambda\phi$ by the local diagonal limit and (4). Its detuned components are uniformly bounded in norm and pair to zero with $f_a$ by (5). Thus $f$ solves the continuum exterior equation with the exterior resonant component of $g$ as source. These tests are dense in the exterior form norm. The continuum exterior form inherits (2) on them, and therefore has a unique solution. This identifies every weakly convergent subsequence and proves weak operator convergence of the embedded exterior inverses to
$$
 T_R=JQ_R^{\rm res}
     (Q_R^{\rm res}\mathcal D_\lambda Q_R^{\rm res})^{-1}
                         Q_R^{\rm res}J^\dagger . \tag{6}
$$
The upper-band exchange into a detuned channel can be finite even though the solution in that channel vanishes. The large inverse-contact diagonal in (5) is what permits its elimination.

## 4. Convergence of the exact Schur complement

Use the same retained space on both sides. Combining the previous bounds gives
$$
 \boxed{\quad
 S_{a,R}=P_RA_aP_R-B_{a,R}^\dagger C_{a,R}^{-1}B_{a,R}
 \ \longrightarrow\
 S_R=P_R\mathcal D_\lambda P_R-B_R^\dagger T_R B_R
 \quad\text{in operator norm.}\quad} \tag{7}
$$
Indeed, first replace $B_{a,R}$ by $B_R$ by norm convergence and (2). Approximate $B_R$ in norm by a finite-rank operator. On its finite-dimensional range, the matrix elements of the middle inverse converge by (6), so the entire sandwich converges in norm. Uniform boundedness in (2) controls the finite-rank approximation error on both sides.

Equation (7) holds for every fixed $\lambda>0$ under the stated sufficient radius and spacing conditions, without assuming the retained Schur operator itself is invertible. The term $B_R^\dagger T_R B_R$ includes all repeated exterior exchanges. It is generally nonzero at fixed $R$. This is the limiting object needed when the microscopic elimination is performed before taking $a\downarrow0$.

## 5. Inverting the result below the atom–dimer threshold

A one-sided continuum bound covers the entire open energy range $\lambda>\gamma^2$. With $d_\lambda$ as in (3),
$$
                   \mathcal D_\lambda\ge\frac{23}{27}\,d_\lambda .
                   \tag{8}
$$

To see this, put $r=|p|$, $s=|p'|$, $A=\lambda+r^2+s^2$, $b=rs$. With radial measure $s^2 ds$ the degree-$\ell$ exchange kernel is
$$
 T_\ell(r,s)=\frac1{4\pi^2}\int_{-1}^1\frac{P_\ell(t)}{A+bt}\,dt .
$$
Expand in $-bt/A$; $b/A\le1/2$. For even $\ell$, all surviving angular moments are nonnegative and the powers have positive sign. Each radial term is a positive form, since $A^{-n-1}$ is a Laplace integral of separated positive factors and $r^ns^n$ also separates. For odd $\ell$, the surviving moments are bounded by $2/3$. This follows from the exact Rodrigues moments $2n!/[(n-\ell)!!(n+\ell+1)!!]$, which decrease in steps of two from $M_{n,1}=2/(n+2)$. Summing the geometric series of odd powers gives
$$
 |T_\ell(r,s)|\le\frac{2}{9\pi^2}\frac{rs}{A^2}.
$$
For $\lambda\ge\gamma^2$, rationalizing the difference of square roots gives $d_\lambda(r)\ge3r^2/[8\pi\sqrt{\lambda+r^2}]$. After dividing the odd kernel by $\sqrt{d_\lambda(r)d_\lambda(s)}$, its absolute value is at most
$$
 \frac{16}{27\pi}\frac{(\lambda+r^2)^{1/4}(\lambda+s^2)^{1/4}}
                          {(\lambda+r^2+s^2)^2}.
$$
Schur's test with $h(r)=(\lambda+r^2)^{-1/4}$ uses
$\int_0^\infty s^2 ds/(\lambda+r^2+s^2)^2=\pi/[4\sqrt{\lambda+r^2}]$.
The relative odd-channel norm is at most $4/27$, proving (8). Thus for $\lambda>\gamma^2$ the full continuum lower bound is $m_\lambda=23(\sqrt\lambda-\gamma)/(27\pi)>0$. At $\lambda=\gamma^2$ this constant vanishes.

For completeness, the upgrade from (7) to a full inverse is in operator norm on $\mathscr H$:
$$
 \boxed{\quad
 \|U_a A_a^{-1}U_a^\dagger-J\mathcal D_\lambda^{-1}J^\dagger\|
                 \longrightarrow0,\qquad \lambda>\gamma^2.\quad} \tag{9}
$$

**Uniform inverse bound.** Fix one admissible radius $R$. The variational formula for the Schur form and (8) give $S_R\ge m_\lambda I$. Hence (7) gives $S_{a,R}\ge m_\lambda I/2$ for small $a$. In the full block factorization the triangular change of variables is $(x,y)\mapsto(x,y+C_{a,R}^{-1}B_{a,R}x)$. It and its inverse have bounded norms independently of $a$ by (2) and (4). With the positive diagonal blocks $S_{a,R}$ and $C_{a,R}$ this gives $A_a\ge b_\lambda I$ uniformly for sufficiently small $a$. A convex combination with (1) gives $A_a\ge c_\lambda(I+d_*/a)$ for some $c_\lambda>0$ independent of $a$.

**Remove the final observation cutoff.** Let $G_a=U_aA_a^{-1}U_a^\dagger$ and $G=J\mathcal D_\lambda^{-1}J^\dagger$. For any fixed admissible $T$, their compressions to the resonant ball of radius $T$ converge in norm by (7) and the identity $P_TG_aP_T=S_{a,T}^{-1}$. On its complement $Q_T$, the weighted bound just obtained gives $\|Q_TG_aQ_T\|\le C_\lambda/(1+c_0T)$ once $aT\le1/2$. The continuum has the same $O(1/T)$ tail by (8). For a positive operator, $\|P_TG_aQ_T\|\le\sqrt{\|G_a\|\|Q_TG_aQ_T\|}$; the same holds for $G$. The complement and cross terms can therefore be made simultaneously small by taking $T$ large and then $a$ small. This proves (9). Auxiliary components outside the expanding chart cubes have zero embedded inverse throughout. The argument provides an $a\to0$ limit without a finite-spacing convergence rate.

## 6. A check on the response used in the earlier experiments

For $\gamma=1,\lambda=1.5$, take the source $f_\ell(p)=|p|^\ell e^{-|p|^2/2}Y_{\ell m}(\hat p)$ and compare $\langle f_\ell,\mathcal D_\lambda^{-1}f_\ell\rangle$ with $\langle f_\ell,d_\lambda^{-1}f_\ell\rangle$. Direct radial quadrature, with 48 angular Gauss–Legendre nodes, gives:

| Upper physical momentum | Total radial nodes | s-wave ratio | p-wave ratio |
|---:|---:|---:|---:|
| 32 | 148 | 0.887214015 | 1.016331594 |
| 128 | 155 | 0.887227607 | 1.016331609 |
| 128 | 225 | 0.887227607 | 1.016331609 |
| 512 | 234 | 0.887228106 | 1.016331609 |

The radial subinterval endpoints are $0,1,4$, followed by the members of $16,64,256$ below the chosen cutoff, and the cutoff itself. Each subinterval has the same number of Gauss–Legendre nodes. Angular integration uses pairs of opposite cosines to avoid cancellation in the p-wave. The table is a numerical check of (3), with no certified decimal error bar. Equation (9) gives the contact-space connection to the microscopic lattice for these fixed sources. These ratios describe Gaussian contact responses below threshold.

## Sources and scope

- [Investigation 29](https://chatgpt.com/library?file_id=libfile_24bf5daa966881919015dc6560eeec20&account_id=personal) gives the contact kernel, threshold diagonal, and chart normalization.
- [Investigation 30](https://chatgpt.com/library?file_id=libfile_88a4d810e3148191b51a1b42c3b6f1be&account_id=personal) supplies the computer-assisted critical spectral certificate. This investigation uses it as an input.
- [OPH moving bound-pair construction](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md) gives the exact source conventions and the compact-window two-body estimate used in section 2.
- [Dusson, Sigal and Stamm, The Feshbach–Schur map and perturbation theory](https://arxiv.org/abs/2105.02058) is a reference for the block reduction. The momentum estimates above are specific to the present model.

The next physical comparison is the fixed-$q$ three-particle resolvent below threshold, with explicit maps for the free three-particle configurations and the contact attachments. On-shell scattering and breakup at positive reflected energy require further boundary-value control.

