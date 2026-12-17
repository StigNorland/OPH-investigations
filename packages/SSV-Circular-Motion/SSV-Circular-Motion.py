"""A prescribed-motion test of the Exp 13 field. Requires Python 3 and numpy.
Run with python SSV-Circular-Motion.py to write circular-results.csv.
All values are in model units. No bare mass is included in the measured force.

Start in the exact straight coasting state at speed 0.12. Smoothly ramp the
heading rate up to sign*v/R over T, then sample a full constant-speed circle.
Use the original Experiment 13 Gaussian source and scalar field. Propagate
each Fourier oscillator exactly per straight midpoint segment. The actual
path is driven. Only the field's force on the source is computed, not the
external force or the coordinate centrifugal term in a rotating frame.
m is steady field momentum divided by speed, computed before steering.
expected = m*v*v/R. ratio = measured mean outward force / expected.
Tangential measures use the signed velocity direction. RMS includes any
transients. Box size L, Fourier cutoff, step and ramp time are varied together.
The last case reverses the turn. A small drag estimate over a finite interval
does not establish exactly zero radiation or dissipation in the continuum.
"""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
from pathlib import Path
import csv
G, WIDTH, v = .85, 2., .12

import math
from concurrent.futures import ProcessPoolExecutor

class Modes:
    def __init__(self, length, kmax=2.8):
        # Real fields: retain one half of a circular Fourier grid plus the origin.
        step = 2*np.pi/length
        ks = step*np.arange(-int(kmax/step), int(kmax/step)+1)
        x, y = np.meshgrid(ks,ks)
        keep = ((x>0) | ((x==0) & (y>=0))) & (x*x+y*y<=kmax*kmax)
        self.x, self.y = x[keep], y[keep]
        self.weight = np.where((self.x==0)&(self.y==0),1.,2.)/length**2
        k2 = self.x**2+self.y**2
        self.source = G*np.exp(-.5*WIDTH**2*k2)
        self.D = 1+k2
        self.omega = np.sqrt(self.D)

    def steady(self, vx, vy):
        d = self.x*vx + self.y*vy
        b = -self.source/(self.D-d*d)
        return d, b, -1j*d*b

    def measurements(self,b,c):
        fw = self.weight*self.source*b.imag
        pw = self.weight*(c.conj()*b).imag
        energy = np.sum(self.weight*(.5*(abs(c)**2+self.D*abs(b)**2)+self.source*b.real))
        return np.array([fw@self.x, fw@self.y, pw@self.x, pw@self.y,energy])


def test(params):
    R,L,cut,h0,T,sign=params
    m=Modes(L,cut)
    Om=sign*v/R
    period=2*np.pi/abs(Om)
    N=int(np.ceil(period/h0))
    h=period/N
    n=round(T/h)
    T=n*h
    # Angle is the integral of a smooth polynomial ramp for the heading rate.
    # ramp rate = 126 z^5 -420 z^6+540 z^7-315 z^8+70 z^9.
    def angle(t):
        if t>=T:return Om*(t-0.5*T)
        z=t/T
        return Om*T*z**6*(21-60*z+67.5*z**2-35*z**3+7*z**4)
    x,y=m.x,m.y
    _,b,c=m.steady(v,0.)
    mass=m.measurements(b,c)[2]/v
    F0=mass*v*v/R
    co=np.cos(m.omega*h)
    si=np.sin(m.omega*h)
    sn=si/m.omega
    ns=-m.omega*si
    w=m.source*m.weight
    arr=[]
    for i in range(n+N):
        if i>=n:
            a=angle(h*i)
            ca,sa=math.cos(a),math.sin(a)
            ampl=w*b.imag
            Fx,Fy=ampl@x,ampl@y
            arr.append([sign*(sa*Fx-ca*Fy),ca*Fx+sa*Fy])
        a=angle((i+.5)*h)
        d,bs,cs=m.steady(v*math.cos(a),v*math.sin(a))
        phase=np.exp((1j*h)*d)
        db,dc=b-bs,c-cs
        b,c=bs+phase*(co*db+sn*dc),cs+phase*(co*dc+ns*db)
    fr,ft=np.asarray(arr).T
    return dict(R=R,sign=sign,L=L,h=h,T=T,m=mass,outward=fr.mean(),minout=fr.min(),expected=F0,ratio=fr.mean()/F0,net_tan_over_out=ft.mean()/fr.mean(),rms_tan_over_out=np.sqrt(np.mean(ft**2))/fr.mean(),std_rad_over_out=fr.std()/fr.mean())
if __name__=='__main__':
    tasks=[(r,*k,1) for k in [(72,2.6,.05,64.),(112,3,.025,80.)] for r in [2.,4.,8.]]+[(4.,72,2.6,.05,64.,-1)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(test,tasks))
    for r in rows:
        print(f"R={r['R']:g}, sign={r['sign']:+d}, L={r['L']:g}, force={r['outward']:.9g}, ratio={r['ratio']:.8f}, tangential RMS / outward={r['rms_tan_over_out']:.3g}")
    with Path('circular-results.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

