# Repairs to OPH Investigations 12, 20 and 22

10 November 2026. This document supersedes the corresponding claims in the experiment log where indicated. It contains a new finite three-body rerun, an exact clock identity, and a repaired cutoff-operator estimate. It does not claim that the full OPH three-body continuum or gravity has been derived.

## Repair 12: fix the state before comparing clocks

Let `[H,N]=0`, `K=H-mu N`, and use one specified density matrix rho for both responses. Define

`G^R_H(t)=-i theta(t) Tr rho {c_H(t),c†}`,

with Fourier convention `exp(i omega t)`. The number-charge commutator `[N,c]=-c` gives exactly

`c_K(t)=exp(i mu t)c_H(t)`,

and hence

`G^R_K(omega)=G^R_H(omega+mu)`.

This identity holds before taking a lattice or continuum limit. Centering translates the spectrum; it does not remove linewidths, satellite peaks, memory, or interaction effects in the same state. For mu=U/2 and a finite limiting U, an exactly free centered limit implies a frequency-shifted free uncentered limit **in that same limiting state**, provided the response convergence supports the translation. The earlier statement that one branch is free while the other has unresolved poles cannot be justified solely by changing H to K.

### Explicit interacting control

Take a single Hubbard site, `H=U n_up n_down`, and the fixed mixture

`rho=(|up><up|+|down><down|)/2`.

For an up-spin probe the resolvents are

`G_H(z)=1/(2z)+1/[2(z-U)]`,

`G_K(z)=1/[2(z+U/2)]+1/[2(z-U/2)]`.

They obey the translation identity exactly. Both retain two poles of weight 1/2 separated by U. The H mean is U/2, its second moment U²/2, and its variance U²/4. Centering makes the mean zero while preserving that variance. This is an analytical control, not a simulation of OPH's continuum.

### Ground-state comparison is a separate calculation

Within a fixed-N sector, subtracting mu N does not change eigenvectors or relative energies. Across sectors it can change the minimizing sector. Therefore:

- A same-state comparison uses the exact identity above.
- A comparison of independently chosen ground states must report their particle numbers, density matrices and limiting local correlations. It is a state-change calculation as well as a clock-change calculation.

The historical record does not supply enough information to identify those two ground-state families. Accordingly, the purported free-hierarchy theorem, its logarithmic coupling range, and a general CPT obstruction are **not certified by this repair**. Their earlier use as an established contrast is suspended pending their source theorem and state specification.

A nonzero spectral mean about an arbitrarily chosen chemical-potential origin does not alone establish CPT violation. The symmetry action on the generator and state must be specified. The zero-frequency atom bound Z0<=1/2 uses both controlled limiting moments, not the mean alone: Cauchy–Schwarz yields `(U/2)^2 <= (1-Z0)(U²/2)`.

**Repaired result:** an exact, consistent clock comparison; no claimed disappearance of interactions from centering alone. The actual distinct-ground-state continuum theorem remains open in this record.

## Repair 20: a fully specified finite bound-packet rerun

### Source and conventions

Use 27 sites `x in {0,1,2}³` with periodic boundary conditions, ordered lexicographically. Orbitals are `(x,up),(x,down)` in that order. Fock basis vectors have increasing occupied orbital indices. The one-body hopping in units of c is

`h[x,x+ej]=i sigma_j/2`, with the Hermitian reverse link.

The interaction is `u sum_x n_xup n_xdown`, using the explicitly supplied rounded coupling **u=1.14226676**. This makes the finite numerical problem reproducible; it does not claim exact evaluation of OPH's critical integral. Evolution uses `exp(+i tau H_N)`, the reflected convention with additive scalar clock offsets omitted consistently. Those offsets cancel between the three-body state and the pair-plus-spectator reference.

### Bound states and phase fixing

For every K with components `0,2pi/3,4pi/3`, construct the exact translation sector using fermionic translation signs, diagonalize the full two-body Hamiltonian in that sector, and select its largest eigenvalue.

Define the normalized contact vector

`|d_K>=sum_x exp(-i K.x)c†_xup c†_xdown|0>/sqrt(27)`.

Choose the phase of each selected eigenvector phi_K so `<d_K|phi_K>` is positive real. This is the finite counterpart of OPH's positive-contact-overlap convention. Then

`Phi=sum_K phi_K/sqrt(27)`

is a specified packet, rather than a sum with arbitrary eigensolver phases.

### Reference and full evolution

For y=(1,0,0) or (1,1,1), prepare and normalize `c†_yup Phi`. Evolve the full three-body Hamiltonian. Independently evolve Phi with H2 and the orbital at y with h, take their fermionic wedge, and **renormalize that reference at every time**. Its phase is fixed by these evolutions; no additional time-dependent phase is applied.

The reference norm is genuinely time-dependent. In the near case it changes from 0.9650527593 initially to 0.9599607173 at tau=2. The far values are 0.9960248690 and 0.9960908540. Keeping the initial normalization alone would be a different observable.

### Channel projector

Let B contain every `c†_j phi_K`, in a fixed j,K ordering. The projector is

`P_B=B(B†B)^(-1)B†`.

In this rerun all 1,458 columns are independent: the Gram spectrum runs from **0.01266607752** to **2.60608035024**, condition number approximately 206. There is no numerical null-space cutoff ambiguity: thresholds from 1e-12 through 1e-6 retain the same full rank. The computation uses the Gram eigendecomposition rather than assuming orthogonal generating vectors.

### Results and comparison

The near-source results reproduce the historical table. The far-source results do not. The newly specified results below should be used for this protocol; the historical far table remains unreproduced. This does not identify whether the historical difference came from hopping conventions, preparation, implementation, or transcription.

| tau | Near phase | Far phase | Near echo | Far echo | Near channel weight | Far channel weight |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | -0.00000000 | 0.00000000 | 1.00000000 | 1.00000000 | 1.00000000 | 1.00000000 |
| 0.5 | 0.04024840 | 0.00485287 | 0.98114752 | 0.99755562 | 0.98813466 | 0.99826456 |
| 1 | 0.07694675 | 0.01129158 | 0.94471467 | 0.99083481 | 0.96629937 | 0.99364397 |
| 2 | 0.14328388 | 0.02662219 | 0.87921596 | 0.96905131 | 0.92967126 | 0.97914090 |
| 3 | 0.20097526 | 0.04206712 | 0.78758436 | 0.94194852 | 0.88671843 | 0.96362183 |

At tau=2, the new near-minus-far phase is **0.11666169 rad** (historical value 0.11389). The channel-weight contrast is **4.94696466 percentage points** (historical value about 4.79).

Controls: maximum two-body eigenvector residual 3.45e-15; bound-band orthogonality residual 4.24e-15; free evolution vector errors [3.36225470086866e-15, 3.725075714946969e-15]; channel projection orthogonality residuals at tau=2 [5.402295509719551e-15, 5.363227240309011e-15]. Exact-state norms stay within approximately 1e-15 of one. The free control retains the same initial interacting packet but evolves both sides using the free generators.

## Repair 22: prove the cutoff bound with explicit assumptions

Set Omega=[-1/2,1/2]³, use measure `dp/(2pi)³`, E=-3/2, and gamma=1. The following is a repaired statement about a specified scalar comparison channel. It is not the complete multivalley OPH inverse.

### Continuum operator

Define

`X(p,p')=-1/[3/2+p²+p'²+p.p']`,

`d(p)=[sqrt(3p²/4+3/2)-1]/pi`, and `D=d-X`.

The quadratic form `p²+p'²+p.p'` is nonnegative. Schur's test gives

`||X|| <= 1/[(3/2)(2pi)³] = 0.00268762786943`.

Since `d >= (sqrt(3/2)-1)/pi = 0.07153851443305`,

`D >= 0.06885088656361 I`.

This is a genuine coercivity proof on the stated Hilbert space and excludes a zero of this operator at this energy. It does not depend on quadrature. The numerical norm 0.002049573748 from the independent audit is a cross-check.

### Finite-spacing exchange: replace the missing error estimate by a direct bound

Specify the finite-spacing comparison kernel by

`X_a(p,p')=-N_a(p,p')/[3/2+eps_a(p)+eps_a(p')+eps_a(-p-p')]`,

where eps_a is the exact nonnegative reflected upper-band energy from the experiment log. Require the explicitly retained normalized spinor contraction to satisfy `|N_a|<=1` and Hermitian symmetry. For a single product of overlaps of normalized vectors, the modulus bound follows from Cauchy–Schwarz. A sum of valley or exchange contractions does not inherit this bound without its own coefficients.

For this defined kernel, the denominator is at least 3/2 at every spacing. The **same Schur bound holds directly for X_a**. There is no need to estimate `X_a-X` just to establish this positivity bound.

### Finite-spacing diagonal

Let delta_edge,a(p)=6/a²-B_a(-ap), and put

`z_a(p)=3/2+eps_a(p)+delta_edge,a(p)`.

This is the pair exterior energy offset after retaining the spectator's exact dispersion. It must not be replaced by its limit before applying the two-body estimate.

For |p_j|<=1/2, the source's moving-pair exterior estimate with Pmax=1/2 gives diagonal error relative to `[sqrt(z_a)-1]/pi` at most

`a(11 z_a+3/4)`.

The spectator error bound and the moving-edge bound give

`|z_a-(3/2+3p²/4)| <= (13/64)a²`.

Indeed |p|⁴/3<=3/16 and the edge error is <=a²/64. Since z_a>=3/2, the square-root difference contributes at most `(13/64)a²/[2pi sqrt(3/2)]`. Consequently, for 0<a<=1/16384, the total diagonal error is strictly below **24a**. The source domain restrictions are satisfied in this range.

Combining this diagonal estimate with the **direct finite-a exchange bound** yields

`D_a >= [0.06885088656361-24a] I`.

At a=1/16384 this is **0.06738604281361 I**. This repairs the missing logical step in the old finite-spacing calculation for the stated comparison kernel.

### What this repair does not identify

To call this the compressed OPH contact inverse, one must still derive the actual N_a, its prefactor, its lattice-to-continuum measure, and its compatibility with the all-valley diagonal. The old record does not provide that derivation. The theorem above is therefore explicitly conditional on that identification; the full OPH claim is not silently promoted to a theorem.

Even a correctly identified compression is not the result of integrating out omitted channels. If P selects it and Q selects the complement, the effective inverse contains

`D_eff=PDP-PDQ(QDQ)^(-1)QDP`.

Full continuum convergence, ultraviolet control, and the multivalley Schur term remain unresolved. The correct next physical calculation is the complete normalized valley/spin contact matrix, followed by complement control. The finite-window proof is now sound as a comparison calculation; it is not a solution of that remaining problem.

## Status after these repairs

| Investigation | Completed here | Remaining limitation |
|---|---|---|
| 12 | Exact same-state clock identity, interacting analytical control, corrected interpretation | Distinct ground-state continuum claims require their actual states and theorem |
| 20 | New full finite-sector run with explicit eigenvector phases, time-normalized reference, and stable channel projector | Far-source historical table not reproduced; no continuum or gravity claim |
| 22 | Continuum coercivity and conditional finite-spacing coercivity proof, including exchange bound | Identification with full OPH operator and omitted-channel control remain open |

## Source convention

The positive-contact-overlap phase convention is stated in [OPH moving bound pair](https://github.com/FloatingPragma/observer-patch-holography/blob/main/model/moving_bound_pair/README.md), read during this repair (blob f2c146f1d215537ca1899fc2af03a55cbc1e6002). Its exterior Green-function and edge bounds are the source inputs to the diagonal estimate above. These source results concern the two-body sector and do not supply the missing three-body channel theorem.

## Reproducible standalone finite-sector code

Save this block as a Python file and run with NumPy and SciPy. It writes repair20_results.json.

```python
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from itertools import product,combinations
import json,math
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
from scipy.sparse.linalg import expm_multiply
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
u=1.14226676')])
u=1.14226676
H2,d2,ix2=sector(2);H3,d3,ix3=sector(3);H=H2+sp.diags(u*d2);J=H3+sp.diags(u*d3)
bs=list(ix2); translations=[]
for t in xs:
 perm=[2*idx[tuple((np.array(x)+t)%3)]+spin for x in xs for spin in [0,1]]
 dest=[];sign=[]
 for b in bs:
  occ=[i for i in range(54) if b>>i&1];a,c=[perm[i] for i in occ];dest.append(ix2[(1<<a)|(1<<c)]);sign.append(1 if a<c else -1)
 translations.append((np.array(dest),np.array(sign)))
seen=set();reps=[]
for i in range(len(bs)):
 if i not in seen:reps.append(i);seen.update(d[i] for d,sg in translations)
phis=[];energies=[];res=[]
for kv in xs:
 K=2*np.pi*np.array(kv)/3;cols=[]
 for i in reps:
  v=np.zeros(len(bs),complex)
  for t,(d,sg) in zip(xs,translations):v[d[i]]+=np.exp(-1j*K@t)*sg[i]
  norm=np.linalg.norm(v)
  if norm>1e-10:cols.append(v/norm)
 Q=np.array(cols).T;e,w=np.linalg.eigh(Q.conj().T@(H@Q));v=Q@w[:,-1]
 contact=np.zeros(len(bs),complex)
 for x in xs:contact[ix2[3<<(2*idx[x])]]=np.exp(-1j*K@x)/np.sqrt(27)
 overlap=np.vdot(contact,v);v*=np.exp(-1j*np.angle(overlap));phis.append(v);energies.append(e[-1]);res.append(np.linalg.norm(H@v-e[-1]*v))
phis=np.array(phis).T;energies=np.array(energies);Phi=phis.sum(axis=1)/np.sqrt(27)
# creation maps include exact fermion signs
maps=[]
for j in range(54):
 src=[];dst=[];sg=[]
 for b,i in ix2.items():
  if not(b>>j&1):src.append(i);dst.append(ix3[b|(1<<j)]);sg.append((-1)**((b&((1<<j)-1)).bit_count()))
 maps.append((np.array(src),np.array(dst),np.array(sg)))
def wedge(pair,one):
 v=np.zeros(len(ix3),complex)
 for j,(src,dst,sg) in enumerate(maps):v[dst]+=one[j]*sg*pair[src]
 return v
B=np.zeros((len(ix3),1458),complex)
for j,(src,dst,sg) in enumerate(maps):B[dst,j*27:(j+1)*27]=sg[:,None]*phis[src,:]
gram=B.conj().T@B;g,V=np.linalg.eigh(gram);keep=g>1e-10
out={'max_eigen_residual':max(res),'orthogonality':float(np.linalg.norm(phis.conj().T@phis-np.eye(27))),'channel_rank':int(keep.sum()),'gram_min':float(g[0]),'gram_min_kept':float(g[keep][0]),'gram_max':float(g[-1]),'rows':[],'free_errors':[],'projection_residuals':[]}
for y in [(1,0,0),(1,1,1)]:
 one=np.eye(54,dtype=complex)[:,2*idx[y]];v0=wedge(Phi,one);v0/=np.linalg.norm(v0)
 for t in [0,.5,1,2,3]:
  actual=expm_multiply(1j*t*J,v0);pair=phis@(np.exp(1j*t*energies)/np.sqrt(27));single=expm_multiply(1j*t*h,one)
  ref=wedge(pair,single);rn=np.linalg.norm(ref);ref/=rn;A=np.vdot(ref,actual)
  coeff=V[:,keep].conj().T@(B.conj().T@actual);weight=np.sum(abs(coeff)**2/g[keep])
  if t==2:
   projected=B@(V[:,keep]@(coeff/g[keep]));out['projection_residuals'].append(float(np.linalg.norm(B.conj().T@(actual-projected))))
  out['rows'].append({'y':y,'t':t,'phase':float(np.angle(A)),'echo':float(abs(A)**2),'bound_weight':float(weight),'reference_raw_norm':float(rn),'exact_norm':float(np.linalg.norm(actual))})
 t=2.;free=expm_multiply(1j*t*H3,v0);rf=wedge(expm_multiply(1j*t*H2,Phi),expm_multiply(1j*t*h,one));rf/=np.linalg.norm(rf);out['free_errors'].append(float(np.linalg.norm(free-rf)))
print(json.dumps(out,indent=2));open('repair20_results.json','w').write(json.dumps(out,indent=2))

```

## Full rerun output

```json
{
  "max_eigen_residual": 3.4521091219424877e-15,
  "orthogonality": 4.242687007183307e-15,
  "channel_rank": 1458,
  "gram_min": 0.01266607751536651,
  "gram_min_kept": 0.01266607751536651,
  "gram_max": 2.6060803502440764,
  "rows": [
    {
      "y": [
        1,
        0,
        0
      ],
      "t": 0,
      "phase": -1.474514954580285e-17,
      "echo": 1.0000000000000013,
      "bound_weight": 1.0000000000000002,
      "reference_raw_norm": 0.9650527592795656,
      "exact_norm": 1.0000000000000004
    },
    {
      "y": [
        1,
        0,
        0
      ],
      "t": 0.5,
      "phase": 0.04024839902597774,
      "echo": 0.9811475179027108,
      "bound_weight": 0.9881346631446203,
      "reference_raw_norm": 0.9619869850749716,
      "exact_norm": 1.000000000000001
    },
    {
      "y": [
        1,
        0,
        0
      ],
      "t": 1,
      "phase": 0.07694674548560239,
      "echo": 0.9447146728170019,
      "bound_weight": 0.9662993664696977,
      "reference_raw_norm": 0.9570346460315207,
      "exact_norm": 1.0000000000000009
    },
    {
      "y": [
        1,
        0,
        0
      ],
      "t": 2,
      "phase": 0.14328388173001907,
      "echo": 0.879215958900116,
      "bound_weight": 0.9296712573887919,
      "reference_raw_norm": 0.9599607173452002,
      "exact_norm": 0.9999999999999999
    },
    {
      "y": [
        1,
        0,
        0
      ],
      "t": 3,
      "phase": 0.2009752593356424,
      "echo": 0.7875843648235741,
      "bound_weight": 0.8867184282452557,
      "reference_raw_norm": 0.9615464816180649,
      "exact_norm": 1.0000000000000004
    },
    {
      "y": [
        1,
        1,
        1
      ],
      "t": 0,
      "phase": 0.0,
      "echo": 1.0,
      "bound_weight": 1.0,
      "reference_raw_norm": 0.9960248689509197,
      "exact_norm": 0.9999999999999996
    },
    {
      "y": [
        1,
        1,
        1
      ],
      "t": 0.5,
      "phase": 0.004852866454306569,
      "echo": 0.9975556158326948,
      "bound_weight": 0.9982645634086715,
      "reference_raw_norm": 0.996024521898006,
      "exact_norm": 1.0000000000000002
    },
    {
      "y": [
        1,
        1,
        1
      ],
      "t": 1,
      "phase": 0.011291575425840089,
      "echo": 0.9908348119605892,
      "bound_weight": 0.9936439690108121,
      "reference_raw_norm": 0.9960432247643779,
      "exact_norm": 0.9999999999999998
    },
    {
      "y": [
        1,
        1,
        1
      ],
      "t": 2,
      "phase": 0.026622187163903844,
      "echo": 0.9690513112367569,
      "bound_weight": 0.979140903988926,
      "reference_raw_norm": 0.9960908540310356,
      "exact_norm": 1.0000000000000002
    },
    {
      "y": [
        1,
        1,
        1
      ],
      "t": 3,
      "phase": 0.042067118561058006,
      "echo": 0.941948521327617,
      "bound_weight": 0.9636218290962005,
      "reference_raw_norm": 0.9959842345821494,
      "exact_norm": 1.0000000000000004
    }
  ],
  "free_errors": [
    3.36225470086866e-15,
    3.725075714946969e-15
  ],
  "projection_residuals": [
    5.402295509719551e-15,
    5.363227240309011e-15
  ]
}
```
