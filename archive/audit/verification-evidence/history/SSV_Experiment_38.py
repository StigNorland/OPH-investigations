import numpy as np
from math import sin, cos, pi, log2, sqrt
def binary_entropy(p):
    return 0 if p<=0 or p>=1 else -p*np.log2(p)-(1-p)*np.log2(1-p)
def helstrom(delta):
    overlap=abs(cos(delta))
    pe=(1-np.sqrt(max(0,1-overlap**2)))/2
    return overlap,pe,1-binary_entropy(pe)
for d in [0,0.01,0.05,0.1,0.2,0.5,pi/4,pi/2]:
    ov,pe, info=helstrom(d)
    print(f'delta={d:.8g} |overlap|={ov:.12g}, optimal_error={pe:.12g}, decision_info={info:.12g}')
kB=1.380649e-23
for T in [300, 1, .01]:
    print('T',T,'Landauer limit joules', kB*T*np.log(2))
# construct permutation matrix dimension 8 |b p m>
def basis(b,p,m):
    v=np.zeros(8,complex)
    v[4*b+2*p+m]=1
    return v
U=np.zeros((8,8),complex)
for b in (0,1):
    for p in (0,1):
        for m in (0,1):
            U[:,4*b+2*p+m] = basis(p,b,1-m)
print('U†U-I',np.max(np.abs(U.conj().T@U-np.eye(8))))
psi0=U@basis(0,0,0)
psi1=U@basis(1,0,0)
print('out0',np.flatnonzero(abs(psi0)>0),'out1',np.flatnonzero(abs(psi1)>0),'overlap',np.vdot(psi0,psi1))
def rho_pure(v):
    return np.outer(v,np.conj(v))
def vonneumann(rho):
    ev=np.linalg.eigvalsh(rho)
    return float(-sum(float(v)*np.log2(float(v)) for v in ev if v>1e-12))
mixture_initial=.5*(rho_pure(basis(0,0,0))+rho_pure(basis(1,0,0)))
mixture_end=.5*(rho_pure(psi0)+rho_pure(psi1))
print('mixture global entropy',vonneumann(mixture_initial),vonneumann(mixture_end))
# erasure map on 8 states with output b0,p0,m1, all incoming states b,p,m on intended input subspace:
erased_out=basis(0,0,1)
mix_irrev=rho_pure(erased_out)
print('full-reset entropy',vonneumann(mix_irrev))
print('phase encoding vectors two-mode +/-',np.array([1,1])/sqrt(2),np.array([1,-1])/sqrt(2))

import numpy as np
from math import log2
def basis(b,p,m):
    v=np.zeros(8,dtype=complex)
    v[b*4+p*2+m]=1
    return v
K=[]
for b in [0,1]:
    for m in [0,1]:
        z=np.zeros((8,8),complex)
        for p in [0,1]:
            z += np.outer(basis(0,p,1),basis(b,p,m).conj())
        K.append(z)
identity=sum((k.conj().T@k for k in K), np.zeros((8,8),complex))
print('kraus sum K†K - I',np.max(np.abs(identity-np.eye(8))))
def apply_channel(rho):
    return sum((k@rho@k.conj().T for k in K),np.zeros((8,8),complex))
def entropy_from_probs(vals):
    return -sum(p*log2(p) for p in vals if p>0)
def vonneumann(rho):
    ev=np.linalg.eigvalsh(rho)
    return entropy_from_probs([max(0,float(v)) for v in ev])
rin=.5*sum((np.outer(basis(b,0,0),basis(b,0,0).conj()) for b in [0,1]))
rout=apply_channel(rin)
print('b mixed initial entropy',vonneumann(rin),'reset entropy',vonneumann(rout))
print('two erasure outputs identical norm',np.linalg.norm(apply_channel(np.outer(basis(0,0,0),basis(0,0,0).conj()))-apply_channel(np.outer(basis(1,0,0),basis(1,0,0).conj()))))
print('final 3? outgoing distinct microstates from event+b')
from collections import Counter
data=[]
for e in (0,1):
    for b in (0,1):
        state=(b,0,0) if e==0 else (0,0,1)
        data.append((e,b,state))
print(data)
print('Initial Shannon 2, final entropy',entropy_from_probs([count/4 for count in Counter(z for e,b,z in data).values()]))
print('marker entropy',entropy_from_probs([.5,.5]),'b info after erasure event',0)
# state dependent phase weak, pair overlaps
for d in [0.01,0.1,np.pi/4,np.pi/2]:
    psi0=np.array([1,np.exp(-1j*d)])/np.sqrt(2)
    psi1=np.array([1,np.exp(+1j*d)])/np.sqrt(2)
    print('phase diff',2*d,'mean E',np.vdot(psi0,psi0).real,np.vdot(psi1,psi1).real,'inner',abs(np.vdot(psi0,psi1)))

