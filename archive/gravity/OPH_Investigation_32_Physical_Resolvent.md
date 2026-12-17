# Investigation 32 — The physical three-fermion resolvent below threshold

## The result

Fix the original OPH onsite interaction, infinite spatial volume, total crystal momentum $q=(\pi/2,\pi/2,\pi/2)$, and $\gamma>0$. Use the reflected three-particle generator $J_{a,3}=9/a^2-H_{a,3}$. For every fixed $\lambda>\gamma^2$ the **physical three-particle resolvent** at energy $-\lambda$ has the following generalized operator-norm limit:
$$
 \left\|(J_{a,3}+\lambda)^{-1}
       -W_a\,\mathcal R_\lambda\,W_a^\dagger\right\|\longrightarrow0 ,
 \qquad
 \mathcal R_\lambda=R_\lambda^0+
        \Gamma_\lambda\mathcal D_\lambda^{-1}\Gamma_\lambda^\dagger.
 \tag{1}
$$
Here $W_a$ places continuum wave functions into the upper-band lattice charts. The norm in (1) is on the **whole fixed-momentum lattice three-fermion space**, including the other helicities. The reverse, continuum-space comparison also converges in norm. Investigation 31 supplies convergence of the middle contact inverse. This note proves the free and attachment estimates, counts the physical valley configurations, and calculates a matrix element between distinct configurations.

## Physical coordinates, normalization, and the comparison map

Write $v_m=q+\pi m$ modulo $2\pi$ for the eight valleys, labeled by bit vectors $m$, and put $w=111$. Three upper-band valleys are compatible with total crystal momentum $q$ precisely when $m_1\mathbin{\oplus}m_2\mathbin{\oplus}m_3=w$. The continuum fiber consists of antisymmetric amplitudes on these ordered triples with $p_3=-p_1-p_2$. Use $\nu(dp)=d^3p/(2\pi)^3$ and the squared norm
$$
 \frac1{3!}\sum_{m_1,m_2,m_3}^{\rm compatible}
       \int |\Psi_{123}(p_1,p_2,p_3)|^2\,\nu(dp_1)\nu(dp_2).
$$
The lattice fiber has the same ordered-triple convention, with two independent torus momenta, a sum over helicities, and the same $1/3!$. Exchange permutes both labels and momenta. Repeated valley labels permit distinct one-particle momenta.

Use the cube $B_a=[-\pi/(2a),\pi/(2a))^3$. The partial isometry $W_a$ places an amplitude, multiplied by $a^{-3}$, at $k_i=v_{m_i}+ap_i$, for compatible triples with all three $p_i\in B_a$ and all three helicities in the original upper band. It is zero elsewhere. The scale compensates the two independent momentum Jacobians. The cube restriction on *all three* legs preserves antisymmetry. Its initial projection tends strongly to the identity. There are lattice configurations with a folded sum of chart momenta. Whenever $\max_i|p_i|\le T$ for fixed $T$ and $a$ small enough, momentum conservation forces compatibility and $p_1+p_2+p_3=0$: a nonzero reciprocal shift in the scaled sum has a component of magnitude at least $\pi/a$.

Set $E(p_1,p_2,p_3)=\sum_i |p_i|^2/2$. Then $R_\lambda^0$ multiplies by $(\lambda+E)^{-1}$. In the spinor convention of Investigation 29, let $d_{ij}=u_i^T i\sigma_2 u_j$ for the upper-band spinors at the valley centers. The dimensionally scaled lattice contact embedding from Investigation 31 retains the spectator $m=0$ in the limit. Its attachment to the physical space is
$$
 (\Gamma_\lambda f)_{123}
 =\frac{d_{23}\mathbf1_{m_1=0} f(p_1)
       -d_{13}\mathbf1_{m_2=0} f(p_2)
       +d_{12}\mathbf1_{m_3=0} f(p_3)}{\lambda+E(p_1,p_2,p_3)}.
 \tag{2}
$$
With the ordered norm above there is no extra square-root factorial. A simultaneous change of spinor phases gives equivalent operators in the corresponding coordinates.

## Proof of (1)

**Exact lattice identity.** Let $R^0_{a,\lambda}=(J^{(0)}_{a,3}+\lambda)^{-1}$, $C$ be the onsite pair-annihilation map, and $D_a=U_{\rm onsite}^{-1}I-C R^0_{a,\lambda} C^\dagger$. Since the reflected interaction is $-U_{\rm onsite}C^\dagger C$, multiplication by the original operator verifies the resolvent identity
$$
 R_{a,\lambda}=R^0_{a,\lambda}+
       R^0_{a,\lambda} C^\dagger D_a^{-1} C R^0_{a,\lambda}.
$$
The inverses exist for sufficiently small $a$ by Investigation 31 at the specified energy. In its contact-chart notation let $U_a$ be the isometry on spectator amplitudes, $I_{\rm res}$ the injection into the one resonant component, and define
$$
 L_a=a^{-3/2}R^0_{a,\lambda} C^\dagger U_a^\dagger,\qquad
 G_a=U_a(a^{-3}D_a)^{-1}U_a^\dagger.
$$
The lattice correction is exactly $L_aG_aL_a^\dagger$. Investigation 31 gives $\|G_a-I_{\rm res}\mathcal D_\lambda^{-1}I_{\rm res}^\dagger\|\to0$.

**Free comparison.** In its nearest-valley cube the dimensionless upper-band energy obeys $e_+(v_m+ap)\ge(2/\pi^2)a^2|p|^2$ and $a^{-2}e_+(v_m+ap)=|p|^2/2+O(a^2T^4)$ for $|p|\le T$. Every lower-band leg has dimensionless energy at least 3. Thus a mixed-helicity free multiplier is at most $a^2/3$, and a free multiplier with $\max_i|p_i|>T$ is $O(T^{-2})$ on either side. On the remaining upper-band charts the multipliers converge uniformly at fixed $T$. Sending $a$ to zero and then $T$ to infinity proves $\|R^0_{a,\lambda}-W_a R_\lambda^0W_a^\dagger\|\to0$.

**Attachment bounds.** The Jacobians cancel the $a^{-3/2}$ in $L_a$: in physical output coordinates the lattice formula is the cyclic sum in (2), using the finite-spacing spin determinants, the input spectator channel and the exact free denominator. This cancellation follows from $a^3$ for the outgoing two-momentum chart and $a^{-3/2}$ for pulling back its one-momentum input. The formula applies on folded cells as well when the third momentum is assigned to its actual torus chart.

For a single spectator term, fix $p$ and integrate the squared denominator in one partner variable $s$. Both one-particle energies allow the bound with $c=2/\pi^2$,
$$
 \int_{\mathbb R^3}\frac{\nu(ds)}{[\lambda+c|p|^2+c|s|^2]^2}
  =\frac{1}{8\pi c^{3/2}\sqrt{\lambda+c|p|^2}} .
 \tag{3}
$$
All spin determinants have magnitude at most one. There are finitely many helicity and valley labels. On each lattice fiber either partner can serve as the integration variable because momentum conservation gives a torus translation and reflection with unit Jacobian. Equation (3), summed over the three terms, gives $\sup_a\|L_a\|<\infty$ and boundedness of $\Gamma_\lambda$.

For output with $\max_i |p_i|>T$, the squared attachment norm is $O_\lambda(1/T)$. If the spectator is large, (3) gives the bound. If a partner is large, integrate that partner over $|s|>T$, where the radial integral is bounded by a constant times $\int_T^\infty ds/s^2$. On mixed-helicity output the energy denominator also contains a gap of at least $3/a^2$. Averaging this lower bound with the quadratic one in (3) gives a squared attachment norm $O_\lambda(a)$. These estimates allow arbitrary unit-norm input, including input localized near a moving chart boundary.

For upper-band output with all $|p_i|\le T$, the spinors in a smooth valley gauge converge uniformly to their center values, and the free denominator converges uniformly at fixed $\lambda$. Since the partner momentum volume is bounded, the attachment error there tends to zero in operator norm. Applying the preceding tail estimates gives
$$
             \|L_a I_{\rm res}-W_a\Gamma_\lambda\|\longrightarrow0 .
$$
The detuned input columns need only the uniform bound (3): their middle inverse disappears in norm. Inserting these statements in the exact lattice identity proves (1). On the continuum side, the discarded part of $W_a^\dagger W_a$ has at least one momentum of order $1/a$; the same free and attachment tails give $\|W_a^\dagger R_{a,\lambda}W_a-\mathcal R_\lambda\|\to0$.

**One continuum generator.** These formulas for different $\lambda>\gamma^2$ satisfy the resolvent identity by passage from the lattice identity. The inserted chart projections can be removed in its products using the same tails. Each $\mathcal R_\lambda$ is bounded, self-adjoint and positive, and $\mathcal R_\lambda\ge R_\lambda^0$ implies trivial kernel and dense range. Its inverse minus $\lambda$ therefore defines a self-adjoint generator, independent of the chosen $\lambda$. This argument establishes a common below-threshold resolvent family without specifying an on-shell scattering matrix.

## Which valleys interact?

There are 64 ordered compatible triples. Of the unordered multisets, one has three equal labels, seven have exactly two equal labels, and seven have three distinct labels. Thus there are **15 physical valley configurations**. Four contain the resonant spectator $000$:

| Unordered labels | Contact terms for an ordering with $000$ first |
|---|---|
| $000,000,111$ | Two spectator terms with the relative Pauli minus sign |
| $000,001,110$ | One term |
| $000,010,101$ | One term |
| $000,011,100$ | One term |

In each of the last three rows the pair occupies opposite valleys and the singlet determinant has unit modulus. The eleven remaining configurations have zero attachment and the limiting resolvent acts on them by free multiplication. Their free propagation remains part of (1). This counting concerns the physical upper-band three-particle states; the sixteen spectator contact components in Investigation 31 are different labels.

An independent normalization check uses $\Gamma_\lambda^\dagger\Gamma_\lambda$. With spectator momentum $p$ and pair relative momentum $r$, $E=3|p|^2/4+|r|^2$. The spectator-diagonal coefficient is four unordered opposite-valley pairs times
$$
 \int\frac{\nu(dr)}{(\lambda+3|p|^2/4+|r|^2)^2}
    =\frac1{8\pi\sqrt{\lambda+3|p|^2/4}} .
$$
The repeated-spectator row gives the cross term with the Pauli minus sign. Together these give $\Gamma_\lambda^\dagger\Gamma_\lambda=\partial_\lambda\mathcal D_\lambda$: the diagonal derivative is $1/(2\pi\sqrt{\lambda+3|p|^2/4})$, and the exchange derivative has kernel $-(\lambda+|p|^2+|s|^2+p\cdot s)^{-2}$.

## A physical off-diagonal matrix element

Take $\gamma=1$, $\lambda=1.5$, $f(p)=\exp(-|p|^2/2)$, and two distinct rows with three different labels, e.g. $i=\{000,001,110\}$ and $j=\{000,010,101\}$. Let $\Pi_i$ project onto the physical configuration and take normalized, phase-aligned sources
$$
 F_i=\Pi_i\Gamma_\lambda f/\sqrt N,\qquad
 N=\langle f,m f\rangle,\qquad
 m(p)=[8\pi\sqrt{\lambda+3|p|^2/4}]^{-1}.
$$
The ordered-triple permutations cancel the $1/3!$ for these distinct labels. The two sources are orthogonal. Their free off-diagonal response vanishes, while
$$
 \langle F_j,\mathcal R_\lambda F_i\rangle
      =\frac{\langle mf,\mathcal D_\lambda^{-1}mf\rangle}{N}>0.
$$
Positivity is exact because $mf\ne0$ and the continuum contact inverse is strictly positive as a quadratic form. For comparison $\langle F_i,R_\lambda^0F_i\rangle=\langle f,m[4(\lambda+3|p|^2/4)]^{-1} f\rangle/N$.

| Radial cutoff | Radial nodes | Cross-configuration response | Free diagonal response |
|---:|---:|---:|---:|
| 32 | 144 | 0.162978790 | 0.109203044 |
| 128 | 180 | 0.162980741 | 0.109203044 |
| 128 | 260 | 0.162980741 | 0.109203044 |
| 512 | 264 | 0.162980812 | 0.109203044 |

For reproduction use radial measure $p^2dp$ in the s-wave. The angular exchange kernel is $\operatorname{atanh}(ps/A)/(2\pi^2ps)$ with $A=\lambda+p^2+s^2$. Use equal-order Gauss–Legendre rules on subintervals with endpoints $0,1,4$, the members of $16,64,256$ below cutoff, and the cutoff. For weights $w_i$ including $p_i^2$, set $b_i=\sqrt{w_i/d_\lambda(p_i)}$, solve $(I+bTb)y=bmf$, and divide $(bmf)^Ty$ by $\sum_i w_i m_i f_i^2$. Here $b$ denotes diagonal multiplication and $d_\lambda=(\sqrt{\lambda+3p^2/4}-\gamma)/\pi$. Common angular and Fourier normalization factors cancel in the normalized matrix element. The table gives quadrature diagnostics, without a certified decimal error. The value depends on the chosen sources and has inverse-energy units in model coordinates.

For the same two matched sources the normalized difference $(F_i-F_j)/\sqrt2$ has zero contact attachment, since $\Gamma_\lambda^\dagger F_i=\Gamma_\lambda^\dagger F_j$. Its response is exactly free at this energy. This cancellation and the nonzero transfer between individually prepared configurations follow from the same single resonant contact channel.

## Scope and inputs

This establishes the fixed-$q$ three-particle matter resolvent for energies strictly below the atom–dimer threshold, using [Investigation 31](https://chatgpt.com/library?file_id=libfile_e72f2703e46c819193e177ec5d84f337&account_id=personal) and the [OPH Hamiltonian and reflected-clock conventions](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md). A natural next test follows the physical resolvent toward $E=-\gamma^2$ and examines the atom–dimer singularity between explicitly chosen sources. The bounds here are for fixed $\lambda>\gamma^2$ and give no uniform rate at that threshold. Neither an outgoing scattering amplitude nor a gravitational metric has been derived.

