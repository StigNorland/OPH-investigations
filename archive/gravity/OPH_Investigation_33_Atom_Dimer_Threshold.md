# Investigation 33 — Approach to the atom–dimer threshold

## Result

Take the infinite-volume continuum generator $H$ from Investigation 32 at $q=(\pi/2,\pi/2,\pi/2)$. Write $\lambda=\gamma^2+\eta$, $E=-\lambda$, $\beta=3/4$, and approach the threshold with $\eta\downarrow0$. The bottom of the spectrum is exactly $-\gamma^2$. There is no normalizable three-body eigenstate at that energy. The physical resolvent has norm $1/\eta$.

For the two matched physical packets of Investigation 32, frozen at their original preparation $\gamma=1,\lambda_{\rm ref}=1.5$, the cross-configuration matrix element instead obeys
$$
 M(\eta)=M(0)-C\sqrt\eta+o(\sqrt\eta),\qquad C>0.
$$
The continuum integral calculation gives $M(0)\simeq0.53973276$ and $C\simeq0.99541659$ in model units. The law and strict positivity are analytic. The decimals are numerical estimates. For the normalized sum of the packets, the integrated spectral weight in the first $x$ energy units above the threshold is asymptotic to $4C x^{3/2}/(3\pi)$. For their normalized difference it vanishes throughout the interval from the atom–dimer edge up to the three-free-particle threshold.

## 1. The operator norm and absence of an edge eigenstate

From Investigations 31–32,
$$
 \mathcal R_\lambda=(H+\lambda)^{-1}=R^0_\lambda+
   \Gamma_\lambda \mathcal D_\lambda^{-1}\Gamma_\lambda^\dagger,\qquad
 \mathcal D_\lambda=d_\lambda+T_\lambda,\qquad
 d_\lambda(p)=\frac{\sqrt{\lambda+\beta |p|^2}-\gamma}{\pi}.
$$
The exchange kernel $T_\lambda(p,s)$ is $1/(\lambda+|p|^2+|s|^2+p\cdot s)$ with measure $\nu(ds)=d^3s/(2\pi)^3$. The form lower bound is $\mathcal D_\lambda\ge(23/27)d_\lambda$ for $\lambda\ge\gamma^2$. The physical generator has no spectrum below $-\gamma^2$ by existence of its resolvent at each such energy.

To see that the edge is attained in the spectrum, test the positive contact contribution with normalized contact functions $v$ supported on $|p|<\rho$. Its norm is at least
$$
 \frac{\|\Gamma_\lambda v\|^2}{\langle v,\mathcal D_\lambda v\rangle}.
$$
At fixed $\lambda>\gamma^2$ this tends to $d'_\lambda(0)/d_\lambda(0)$ as $\rho\to0$, where the prime denotes the $\lambda$ derivative. Indeed, $\Gamma_\lambda^\dagger\Gamma_\lambda=\partial_\lambda\mathcal D_\lambda$, and the two exchange kernels compressed to the ball are bounded pointwise and have norm $O(\rho^3)$. The ratio is $1/[2\sqrt\lambda(\sqrt\lambda-\gamma)]$, which diverges as $\eta\downarrow0$. This forces $-\gamma^2\in\sigma(H)$, and the spectral theorem now gives $\|\mathcal R_{\gamma^2+\eta}\|=1/\eta$ exactly.

For bounded compactly supported smooth physical packets $F$, $\Gamma_\lambda^\dagger F$ is bounded and compactly supported uniformly as $\lambda\downarrow\gamma^2>0$. The physical resolvent form on such packets is uniformly bounded by its free part plus $(27/23)\|d_\lambda^{-1/2}\Gamma_\lambda^\dagger F\|^2$. At threshold the only local singularity in the squared norm is $O(|p|^{-2})$, integrable in three dimensions. The spectral theorem identifies $\lim_{\eta\downarrow0}\eta\langle F,\mathcal R_{\gamma^2+\eta} F\rangle$ as the mass of that packet's spectral atom at the edge. It vanishes on a dense set, so the edge eigenprojection is zero.

## 2. Hold the physical preparations fixed

Take distinct configurations $i=\{000,001,110\}$ and $j=\{000,010,101\}$ with the phase alignment of Investigation 32. In each, the $000$ valley supplies the sole resonant spectator. Let $f(p)=\exp(-|p|^2/2)$ and
$$
 F_i=\Pi_i\Gamma_{\lambda_{\rm ref}}f/\sqrt N,\qquad
 N=\int\frac{|f(p)|^2}{8\pi\sqrt{\lambda_{\rm ref}+\beta|p|^2}}\nu(dp),
$$
and define $F_j$ in the same way. Evaluating at a new energy changes the contact attachment of the fixed packets. With $L=\lambda+\beta|p|^2$ and $L_r=\lambda_{\rm ref}+\beta|p|^2$ its unnormalized value is
$$
 h_\eta(p)=\frac{f(p)}{4\pi(\sqrt L+\sqrt{L_r})}.
$$
This is the integral of $f(p)/[(|k|^2+L)(|k|^2+L_r)]$ over the pair relative momentum with measure $\nu(dk)$. The two attachments agree for every $\eta$, and the free operator has zero cross term. Hence
$$
 M(\eta)=\langle F_j,\mathcal R_\lambda F_i\rangle
       =\langle h_\eta,\mathcal D_\lambda^{-1}h_\eta\rangle/N.
$$

## 3. Threshold form and the square-root coefficient

A subscript $0$ below means $\eta=0$, or $\lambda=\gamma^2$. In the s-wave define
$$
 B_\eta=d_\lambda^{-1/2}T_\lambda d_\lambda^{-1/2},\quad
 y_\eta=(I+B_\eta)^{-1}d_\lambda^{-1/2}h_\eta,\quad
 u_\eta=d_\lambda^{-1/2}y_\eta .
$$
$B_\eta$ is positive in this angular sector by the even-channel Laplace expansion in Investigation 31. These normalized operators are bounded uniformly down to threshold. On two small balls their absolute kernel is bounded by a constant times $1/(|p||s|)$ and is square integrable. With one momentum small and the other large it is bounded by a constant times $|p|^{-1}|s|^{-5/2}$ and is again square integrable. For both momenta large the homogeneous majorant $C/[\sqrt{|p||s|}(|p|^2+|s|^2)]$ is bounded by Schur's test with weight $|p|^{-3/2}$. Constants may depend on fixed $\gamma>0$. Dominated convergence on compactly supported inputs, followed by density and the uniform bound, gives strong convergence $B_\eta\to B_0$. The inverses of $I+B_\eta$ are contractions; the inverse identity then gives strong convergence of the inverses. The normalized sources converge in $L^2$ by domination, hence $y_\eta\to y_0$ in norm. This defines the finite $M(0)$ as a weighted form value. No bounded inverse of $\mathcal D_{\gamma^2}$ on unweighted $L^2$ is assumed.

Define the effective numerator
$$
 b_\eta(p)=h_\eta(p)-(T_\lambda u_\eta)(p),\qquad
 u_\eta(p)=b_\eta(p)/d_\lambda(p)\quad(\eta>0).
$$
$b_\eta(p)\to b_0(0)$ jointly as $(\eta,p)\to(0,0)$. In fact $T_\lambda(p,s)d_\lambda(s)^{-1/2}$ converges in $L^2(\nu(ds))$ there: an integrable-square majorant behaves as $1/|s|$ near zero and $|s|^{-5/2}$ at infinity. Pair this with the strongly convergent $y_\eta$.

Differentiate the response at $\eta>0$:
$$
 N M'(\eta)=2\,{\rm Re}\langle h_\eta',u_\eta\rangle
       -\langle u_\eta,T'_\lambda u_\eta\rangle
       -\int |b_\eta(p)|^2\, d'_\lambda(p)/d_\lambda(p)^2\,\nu(dp).
$$
These derivatives follow from the inverse identity at positive gap; the operator differences of the diagonal and exchange are bounded there. The first two terms stay bounded at the edge. The weighted source derivative is square integrable uniformly, and the absolute kernel for the weighted exchange derivative is bounded by the same majorants as above times $1/\gamma^2$. Outside any fixed ball about zero the last integral is also bounded, since $d'_\lambda/d_\lambda$ is bounded there and $\|y_\eta\|$ stays bounded.

In the ball, rationalization gives
$$
 \frac{d'_\lambda(p)}{d_\lambda(p)^2}
 =\frac{\pi(\sqrt L+\gamma)^2}{2\sqrt L\,(\eta+\beta|p|^2)^2}.
$$
The numerator factor tends to $2\pi\gamma$ at the origin. Using the joint continuity above and the rescaling $p=\sqrt{\eta/\beta}\,t$ gives
$$
 -\sqrt\eta\,M'(\eta)\ \longrightarrow\
 \frac{\gamma |b_0(0)|^2}{4\beta^{3/2}N}.
$$
Here $\int(\eta+\beta|p|^2)^{-2}\nu(dp)=1/(8\pi\beta^{3/2}\sqrt\eta)$. Integrating up from $\eta=0$ proves the stated cusp with
$$
             C=\frac{\gamma |b_0(0)|^2}{2\beta^{3/2}N}.
$$

**Strict coupling for these packets.** For $\gamma=1$, $0<h_0(p)\le h_0(0)\exp(-|p|^2/2)$. The contraction estimate on $y_0$ and Cauchy–Schwarz bound $|(T_0u_0)(0)|/h_0(0)$ by the product of the weighted $L^2$ norms of $(1+|p|^2)^{-1}$ and $\exp(-|p|^2/2)$, both with weight $d_0^{-1}$. Here $T_0$ denotes threshold exchange. Use $d_0^{-1}\le\pi(2+\sqrt\beta\,|p|)/(\beta|p|^2)$ in these two radial integrals. The resulting bound is
$$
 \frac{\sqrt{(\sqrt\pi+\sqrt\beta/2)(\pi/2+\sqrt\beta/2)}}{2\pi\beta}
 <0.447.
$$
Thus $b_0(0)>0.553\,h_0(0)>0$. The leading cusp cannot cancel for this preparation.

## 4. Fixed-packet numerical results

| Gap $\eta$ below the edge | Cross response $M(\eta)$ | $(M(0)-M(\eta))/\sqrt\eta$ |
|---:|---:|---:|
| 0.5 | 0.162980815 | 0.532808 |
| 0.1 | 0.306500897 | 0.737544 |
| 0.01 | 0.449399165 | 0.903336 |
| 0.001 | 0.509208427 | 0.965264 |
| 0.0001 | 0.529874930 | 0.985783 |
| 0.000001 | 0.538738307 | 0.994449 |
| 0.00000001 | 0.539633224 | 0.995320 |
| 0 (weighted limit) | 0.539732756 | — |

The last column approaches the coefficient obtained independently from the zero-momentum numerator. The first row reproduces the preparation-energy value of Investigation 32.

| Momentum cutoff | Gauss nodes per subinterval | $M(0)$ | $b_0(0)$, unnormalized | $C$ from $b_0(0)$ |
|---:|---:|---:|---:|---:|
| 128 | 24 | 0.539732463 | 0.027201572 | 0.995416002 |
| 512 | 32 | 0.539732746 | 0.027201580 | 0.995416568 |
| 2048 | 44 | 0.539732756 | 0.027201580 | 0.995416590 |

**Reproduction.** Use the radial s-wave kernel $T(p,s)=\operatorname{atanh}(ps/(\lambda+p^2+s^2))/(2\pi^2ps)$ with measure $s^2ds$. Use subinterval endpoints $0,.001,.01,.1,1,4,16,64$, then 256 if below the cutoff, and the cutoff. At positive gap also insert $\sqrt{\eta/\beta}$ and four times that value if in range. Sort and remove duplicate endpoints. With radial quadrature weights $w_i$ including $p_i^2$, put $a_i=\sqrt{w_i/d_\lambda(p_i)}$. Solve $(I+aTa)y=ah_\eta$. The response is $(ah_\eta)^Ty/N_{\rm rad}$, where $N_{\rm rad}=2\pi^2N\simeq0.01129513036$. Obtain the effective numerator at zero by subtracting $\sum_i a_i y_i/[2\pi^2(\lambda+p_i^2)]$ from $h_\eta(0)$. In the coefficient formula use $N=N_{\rm rad}/(2\pi^2)$. At the endpoint evaluate $d_\lambda$ in rationalized form. The two finer cutoffs agree to about $1.1\times10^{-8}$ on $M(0)$; this difference is a refinement check, without a certified truncation error.

## 5. Spectral weight just above the edge

Let $F_\pm=(F_i\pm F_j)/\sqrt2$ and denote their spectral measures in excess energy $s=E+\gamma^2$ by $\mu_\pm$. Equal contact attachments imply that the resolvent expectation of $F_-$ equals its free expectation for every $\lambda>\gamma^2$. Uniqueness of the Stieltjes transform therefore gives zero spectral weight for $F_-$ at energies $-\gamma^2\le E<0$.

For $F_+$ the contact contribution is $2M(\eta)$ and the free part is analytic at the edge. Its Stieltjes transform $m_+(\eta)$ satisfies $m_+(0)-m_+(\eta)\sim K\sqrt\eta$ with $K=2C$. For clarity, write $d\tau(s)=d\mu_+(s)/s$; it has finite total mass $m_+(0)$. The difference of the two Stieltjes transforms gives
$$
 \int\frac{d\tau(s)}{s+\eta}\sim K/\sqrt\eta.
$$
The Stieltjes Tauberian theorem at zero gives $\tau([0,x])\sim 2K\sqrt x/\pi$. Equivalently the measures $\tau(x\,dt)/\sqrt x$ have Stieltjes transforms tending to $K/\sqrt y$ at each $y>0$, the transform of $K t^{-1/2}dt/\pi$. To see the local measure convergence, weight by $1/(1+t)$ to get bounded measures on the one-point compactification. The transforms identify every subsequential limit: a mass at infinity contributes a constant, which vanishes by taking $y\to\infty$, and the remaining Stieltjes transform is unique. Integration of $s\,d\tau(s)$ now yields
$$
 \boxed{\mu_+([0,x])\sim\frac{4C}{3\pi}x^{3/2}
                 \simeq 0.422468\,x^{3/2}.}
$$
This is an integrated onset law for one fixed physical superposition. It requires no assumption of a pointwise density or outgoing boundary value. The next distinct calculation would be that outgoing matrix element inside the open atom–dimer channel.

## Inputs and limits

[Investigation 31](https://chatgpt.com/library?file_id=libfile_e72f2703e46c819193e177ec5d84f337&account_id=personal) supplies contact coercivity; [Investigation 32](https://chatgpt.com/library?file_id=libfile_6fe446685d988191b32192a58f170d20&account_id=personal) supplies the physical resolvent and packet preparation. For the general Stieltjes method see [Langer and Woracek, Karamata’s theorem for regularized Cauchy transforms](https://arxiv.org/abs/2307.12249). All threshold conclusions here take the lattice continuum limit first. The estimates give neither a simultaneous spacing-and-gap convergence rate nor a regulator-free lattice scattering matrix.

