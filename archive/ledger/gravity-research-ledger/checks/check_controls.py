"""Limited independent checks; not a rerun of historical simulations."""
import numpy as np
from scipy.linalg import solve_banded
from scipy.spatial.distance import cdist

# DM-28b: exact icosahedral port graph construction
phi = (1 + np.sqrt(5)) / 2
verts = np.array([(0,s,t*phi) for s in (-1,1) for t in (-1,1)] + [(s,t*phi,0) for s in (-1,1) for t in (-1,1)] + [(s*phi,0,t) for s in (-1,1) for t in (-1,1)])
dist = cdist(verts,verts)
edges = np.argwhere(np.triu(np.isclose(dist,2),1))
D = np.zeros((len(edges),len(verts)))
for e,(i,j) in enumerate(edges): D[e,i],D[e,j]=-1,1
L=D.T@D
P=np.eye(len(edges))-D@np.linalg.pinv(L)@D.T
b=np.eye(len(edges))[0]
r=P@b
expected=np.sort([0]+[5-np.sqrt(5)]*3+[6]*5+[5+np.sqrt(5)]*3)
assert np.allclose(np.linalg.eigvalsh(L),expected)
assert len(edges)==30 and np.linalg.matrix_rank(D)==11
assert np.isclose(r@r/2,19/60)
print('DM-28b graph control: vertices',len(verts),'edges',len(edges),'cycle rank',len(edges)-np.linalg.matrix_rank(D))
print('Laplacian eigenvalues',np.round(np.linalg.eigvalsh(L),10))
print('unit-edge residual energy',r@r/2,'nonzero edges',np.count_nonzero(abs(r)>1e-10))
print('divergence error',np.linalg.norm(D.T@r))
# SSV–OPH bridge 15: recovered banded solver, reimplemented as documented
H,N=10.,1000
h=H/N
errs=[]
for kh in (0.01,.1,1.,5.):
    k=kh/H
    for free in (True,False):
        size=N+int(free)
        band=np.zeros((3,size))
        band[0,1:]=band[2,:-1]=-1/h
        band[1,:]=2/h+h*k*k
        band[1,0]=1/h+h*k*k/2
        if free: band[1,-1]=band[1,0]
        load=np.zeros(size);load[0]=1
        stiffness=1/solve_banded((1,1),band,load)[0]
        target=k*(np.tanh(kh) if free else 1/np.tanh(kh))
        err=abs(stiffness/target-1);errs.append(err)
        print('slab',kh,'free' if free else 'pinned',f'K/k={stiffness/k:.10g}',f'error={err:.4g}')
assert max(errs)<1e-5
print('maximum slab relative error',max(errs))
# DM-27 cumulative agreement minimum
for n in (2,8,1000):
    r=np.full(n,1/n); assert np.isclose(r@r/2,1/(2*n))
print('DM-27 fixed-sum uniform residual control: passed')
# DM-30 analytic exterior-state distinction (formula, not phase eigenvalues)
form=lambda x,b:30*np.exp(-x)/x*3*(b*np.cosh(b)-np.sinh(b))/b**3
for x in (2.1,4.,6.): print('DM-30 at x',x,'u_compact',form(x,.25),'u_extended',form(x,2.))
print('DM-30 ratio extended/compact',form(4,2)/form(4,.25))
print('Scope: no dynamic repair, defect Hessian, phase formation, tensor or physical gravity simulation rerun.')
