# Experiment 15 — Long-range gravity from a layered screen

A local harmonic model gives an exact inverse-square field on its two-dimensional boundary in the infinite-depth limit. A finite depth produces a crossover. The field can persist while its source is stationary, and changes travel causally in the continuum model. Clock and light measurements additionally require a rule relating the deformation to a physical metric.

## Local model and boundary response

Let \(\mathbf x\in\mathbb R^2\) denote the visible coordinates and let \(s_n(\mathbf x)\) be a real deformation on layer \(n=0,1,\ldots\), with spacing \(a\). The index is a modeling assumption and can be regarded as an auxiliary coordinate. Take the quadratic action

\[
S=\frac A2\int dt\,d^2x\left[
a\sum_{n\ge0}w_n\left(c_s^{-2}\dot{s}_n^2-|\nabla_\parallel s_n|^2\right)
-\frac1a\sum_{n\ge0}(s_{n+1}-s_n)^2\right]
-g\int dt\,d^2x\,\sigma s_0,
\]
with \(A>0\), \(w_0=1/2\) and \(w_{n\ge1}=1\). The kinetic and elastic terms depend on derivatives and differences. The model deliberately omits an on-site restoring term. The imposed source term fixes the sign and profile of the response relative to the boundary condition at infinity.

At static in-plane wave number \(k=|\mathbf k|>0\), the interior equation is
\[
s_{n+1}-(2+a^2k^2)s_n+s_{n-1}=0.
\]
The decaying root is \(r=\exp[-2\,\operatorname{arsinh}(ak/2)]\). Substituting \(s_1=rs_0\) into the boundary equation yields the exact stiffness
\[
K_a(k)=A\left[\frac{1-r}{a}+\frac{ak^2}{2}\right]
=A k\sqrt{1+\frac{a^2k^2}{4}},
\qquad K_a(k)\widehat s_0=-g\widehat\sigma.
\]
The continuum boundary stiffness \(Ak\) is the square root of the planar Laplacian times \(A\). A single planar layer with ordinary gradient energy has stiffness proportional to \(k^2\).

Use the inverse Fourier convention \(\int d^2k/(2\pi)^2\,e^{i\mathbf k\cdot\mathbf x}\). For a boundary point source \(\sigma=Q\delta^{(2)}(\mathbf x)\), the continuum solution on the layer at depth \(z\) is
\[
s(\mathbf x,z)
=-\frac{gQ}{2\pi A}\int_0^\infty e^{-kz}J_0(kr)\,dk
=-\frac{gQ}{2\pi A\sqrt{r^2+z^2}},\quad r=|\mathbf x|.
\]
At \(z=0\) this gives \(s_0(r)=-gQ/(2\pi A r)\). The \(2\pi\) reflects the one-sided geometry, where the flux spreads into a hemisphere. A boundary-normalized source also gives \(\Phi=-GM/r\) if \(Q=M\) and the conversion from \(s_0\) to potential is chosen to match Newton's constant. Neither the source identification nor the conversion coefficient follows from the quadratic layer action.

## Finite depth and causality

In a continuum slab of depth \(H\), a free far boundary \(\partial_zs(H)=0\) gives \(K=A k\tanh(kH)\). A pinned boundary \(s(H)=0\) gives \(K=A k\coth(kH)\). The first case has \(K\sim AHk^2\) as \(kH\to0\), which gives two-dimensional logarithmic behavior for a point source with an infrared reference or regulator. The second case has \(K\sim A/H\) and a gap in its transverse spectrum. A finite slab supports the \(1/r\) approximation at distances between the microscopic layer spacing and the depth.

More generally, for a finite collection of linear fields with translationally invariant, finite-order local rotationally invariant static equations, polynomial entries in \(k^2\) give a rational response in \(k^2\) after elimination. The exact long-wavelength singularity \(1/|k|\) has a branch point and cannot arise that way with finitely many such fields. A continuum of contributions with arbitrarily small inverse lengths supplies one realization:
\[
\frac1k=\frac2\pi\int_0^\infty\frac{dm}{k^2+m^2}\qquad(k>0).
\]
This restriction concerns the stipulated quadratic local class. It leaves interacting two-dimensional models and other mechanisms that can produce nonanalytic response open. The layer construction provides a realization with an assumed depth and leaves its microscopic origin unresolved.

In the continuum half-space, Fourier transform in time with inverse \(e^{-i\omega t}\) and select the branch
\[
q=\sqrt{k^2-(\omega+i0)^2/c_s^2}
\]
from the upper half \(\omega\)-plane. The decaying or outgoing solution is \(s(z)=s_0e^{-qz}\), and its boundary response is \(\widehat s_0=-g\widehat\sigma/(Aq)\). This is the outgoing wave solution for Neumann driving of a half-space. Its boundary response to a point source of time-varying strength \(Q(t)\), with no incoming disturbance, is
\[
s_0(r,t)=-\frac{g}{2\pi A r}Q(t-r/c_s),\qquad r>0.
\]
A source which becomes constant leaves a stationary field after the front passes. The field speed \(c_s\) was supplied in the action. Its equality to the physical light speed requires a common microscopic propagation law.

## Clocks and light

For a weak static spherical field, use isotropic coordinates and write a candidate common metric as
\[
ds_{\rm phys}^2=-(1+2\Phi/c^2)c^2dt^2+(1-2\Psi/c^2)d\mathbf x^2.
\]
This is an assumed form of the metric in three physical dimensions. The layered response determines neither potential's coupling to physical rods, clocks, and waves. If \(\Phi\) is calibrated to \(-GM/r\), a static clock satisfies \(d\tau/dt\simeq1+\Phi/c^2\), relative to the time coordinate normalized at infinity. Null propagation has optical index \(n\simeq1-(\Phi+\Psi)/c^2\). For \(\Psi=\gamma\Phi\), the straight-ray integral in the weak-deflection approximation gives the bending toward the source
\[
\alpha=\frac{(1+\gamma)GM}{c^2}\int_{-\infty}^{\infty}
\frac{b\,d\ell}{(b^2+\ell^2)^{3/2}}
=\frac{2(1+\gamma)GM}{bc^2}.
\]

| Assumed metric response to the same \(\Phi\) | \(\gamma\) | Weak light deflection |
|---|---:|---:|
| Clock coefficient varies, spatial coefficient stays Euclidean | 0 | \(2GM/(bc^2)\) |
| Common conformal rescaling of the flat metric | −1 | 0 |
| General relativity in the static weak-field limit | 1 | \(4GM/(bc^2)\) |

All three examples have the same leading clock response for the same \(\Phi\). The derivation of a \(1/r\) field supplies its spatial profile. A physical gravity derivation still requires the energy source law and the common metric response, including the spatial coefficient \(\Psi\). The action supplies a scalar response in a prescribed layered geometry. It does not derive OPH's microscopic spectrum, three-dimensional physical geometry from the bare screen, or the tensor dynamics of general relativity.

## Independent static check

I solved the banded finite-layer equations directly with \(H=10\), \(N=1000\) intervals, \(a=H/N\) and \(A=1\). The boundary diagonal uses half the in-plane weight, as in the action.

| \(kH\) | Free \(K/(Ak)\) | Pinned \(K/(Ak)\) |
|---:|---:|---:|
| 0.01 | 0.00999967438 | 100.003333 |
| 0.1 | 0.0996679945 | 10.0333111 |
| 1 | 0.761594234 | 1.31303548 |
| 5 | 0.999912328 | 1.00009393 |

The maximum relative difference from the continuum slab formulas in these eight calculations was \(3.13\times10^{-6}\). Here is the complete calculation using NumPy and SciPy.

```python
import numpy as np
from scipy.linalg import solve_banded

depth, intervals = 10.0, 1000
spacing = depth / intervals
for scaled_k in (0.01, 0.1, 1.0, 5.0):
    k = scaled_k / depth
    for free in (True, False):
        size = intervals + int(free)
        band = np.zeros((3, size))
        band[0, 1:] = -1 / spacing
        band[2, :-1] = -1 / spacing
        band[1, :] = 2 / spacing + spacing * k**2
        band[1, 0] = 1 / spacing + spacing * k**2 / 2
        if free:
            band[1, -1] = band[1, 0]
        load = np.zeros(size)
        load[0] = 1.0
        layers = solve_banded((1, 1), band, load)
        stiffness = 1 / layers[0]
        factor = np.tanh(scaled_k)
        expected = k * (factor if free else 1 / factor)
        print(scaled_k, free, stiffness / k, abs(stiffness / expected - 1))
```

The boundary operator is the usual harmonic-extension construction. The weak-light-bending coefficient is the standard post-Newtonian comparison. [Caffarelli and Silvestre, *An extension problem related to the fractional Laplacian*](https://arxiv.org/abs/math/0608640) · [Will, *The Confrontation between General Relativity and Experiment*](https://arxiv.org/abs/1403.7377).
