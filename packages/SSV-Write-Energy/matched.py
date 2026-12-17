"""Stricter control. Select two independent zero-impulse rate patterns at the same
energy, also matching all five smoothed probes and the initial force slope.
One profile is the width-3 reference. The other is a reflection in a subspace.
"""
from test_write import *
def twin(f):
    base=f.profile(3.)
    basis=[]
    for a in (3.,1.5,5.):
        x=f.profile(a)
        for b in basis:
            x=x-b*(.5*(f.w@(b.conj()*x)).real)
        basis.append(x/np.sqrt(.5*(f.w@(abs(x)**2))))
    # All fields are odd in y, even in x, so there is one independent
    # measurement of the rate on the central five-probe cross. The other
    # constraint matches dF_y/dt. Use null direction to reflect coefficient.
    A=np.array([[(f.probes[3]@b).real for b in basis],[f.force(b)[1] for b in basis]])
    A/=np.linalg.norm(A,axis=1)[:,None]
    n=np.cross(*A)
    n/=np.linalg.norm(n)
    other=base-2*n[0]*sum(i*b for i,b in zip(n,basis))
    assert abs(.5*f.w@abs(other)**2-1)<1e-10
    assert np.linalg.norm((f.probes@(other-base)).real)<1e-12
    assert np.linalg.norm(f.force(other-base))<1.e-12
    return other
