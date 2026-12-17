"""Independent DM-29 trial-function check in cylindrical coordinates, a=GM=1.
Integration covers 0 <= rho,z <= 6, exploiting axial and reflection symmetry.
The omitted Gaussian tail is negligible at the displayed precision.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize

def make(n,scale,h):
    nodes,weights=roots_legendre(n)
    rho=3*(1+nodes[:,None]); z=3*(1+nodes[None,:])
    measure=rho*weights[:,None]*weights[None,:]
    a,b,cross,azimuth=0.,0.,0.,0.
    for offset in (-1.,1.):
        dz=z-offset
        r2=rho*rho+dz*dz
        inv=r2**-1.5
        a+=inv*(1-3*rho*rho/r2)
        b+=inv*(1-3*dz*dz/r2)
        cross+=inv*(-3*rho*dz/r2)
        azimuth+=inv
    i2=a*a+b*b+azimuth*azimuth+2*cross*cross
    i3=3*azimuth*(a*b-cross*cross)
    trigger=(1-6*i3*i3/i2**3)*i2/(i2+h*h)
    def quotient(p):
        mu,sx,sz=p
        if min(sx,sz)<=0:return 2.
        e1=np.exp(-.5*((rho-mu)/sx)**2-.5*(z/sz)**2)
        e2=np.exp(-.5*((rho+mu)/sx)**2-.5*(z/sz)**2)
        wave=e1+e2
        dr=-((rho-mu)*e1+(rho+mu)*e2)/sx**2
        dz=-z*wave/sz**2
        return np.sum(measure*((dr*dr+dz*dz)/scale**2+(1-2*trigger)*wave**2))/np.sum(measure*wave**2)
    return quotient
if __name__=='__main__':
    for s,h in [(5,0),(5,.1),(20,1)]:
        f=make(100,s,h)
        sol=minimize(f,[.8,.24,.4],method='Nelder-Mead',options={'xatol':1e-9})
        print(s,h,sol.x,sol.fun,make(180,s,h)(sol.x))
