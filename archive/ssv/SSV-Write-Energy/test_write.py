"""Equal-energy and equal-pattern trials with the SSV–OPH Experiment 13 field.
Python >=3.10, numpy, scipy. All numbers in simulation units."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[k]='1'
from concurrent.futures import ProcessPoolExecutor
import csv
from pathlib import Path
import numpy as np
from experiment13 import Modes,SPEED
ROOT=Path(__file__).resolve().parent
M=.1
START=np.array([SPEED,0.])
LEVELS=[1e-6,1e-5,1e-4]
WIDTHS=[1.5,3.,5.]
NOMINAL=('fine',160.,3.6,.025)
COARSE=('coarse',136.,3.0,.05)
COLUMNS='time,vx,vy,heading_deg,Fx,Fy,delta_H,delta_px,delta_py,local_error,steady_energy_change,excess_moving_frame'
def write_csv(name,rows):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)

def settling(t,arr,tol):
    idx=np.flatnonzero(arr>tol*arr[0])
    j=0 if len(idx)==0 else idx[-1]+1
    return None if j>=len(arr) or t[-1]-t[j]<10 else float(t[j])

def reaction_times(t,F):
    # First resolved local maximum in the absolute projected force.
    u=np.abs(F);j=np.flatnonzero((u[1:-1]>u[:-2])&(u[1:-1]>=u[2:]))[0]+1
    l,c,r=u[j-1:j+2];frac=.5*(l-r)/(l-2*c+r)
    tpeak=t[j]+frac*(t[1]-t[0])
    peak=c+.25*(r-l)*frac
    k=np.argmax(u>=.5*peak)
    half=t[k-1]+(t[k]-t[k-1])*(.5*peak-u[k-1])/(u[k]-u[k-1])
    return float(half),float(tpeak),float(peak)

class Field:
    def __init__(self,L,cut):
        self.m=m=Modes(L,cut)
        self.x,self.y=m.x,m.y
        self.A=m.weight*m.source
        self.D=m.D
        self.w=m.weight
        _,b,c=m.steady(*START)
        self.b0=b.astype(complex)
        self.c0=c
        self.H0,self.P0=self.invariants(START,b,c)
        off=np.array([[0,0],[2,0],[-2,0],[0,2],[0,-2]])
        self.probes=self.w*np.exp(-.5*.7**2*(m.D-1))*np.exp(1j*(off[:,:1]*m.x+off[:,1:]*m.y))
    def invariants(self,v,b,c):
        _,_,px,py,H=self.m.measurements(b,c)
        return H+.5*M*(v@v),np.array([px,py])+M*v
    def profile(self,a):
        # Local derivative of a Gaussian times a radial polynomial.
        # Choose the constant to cancel field impulse exactly on this grid.
        y=self.y;G=np.exp(-.5*a*a*(self.D-1))
        W=self.w*y*y*G*self.b0.real
        mu=(W@self.D)/W.sum()
        q=1j*y*G*(self.D-mu)
        return q/np.sqrt(.5*(self.w@(abs(q)**2)))
    def force(self,b):
        u=self.A*b.imag
        return np.array([u@self.x,u@self.y])
    def deriv(self,v,b,c):
        d=1j*(self.x*v[0]+self.y*v[1])
        return self.force(b)/M,c+d*b,-self.D*b-self.m.source+d*c
    def step(self,v,b,c,h):
        a1,b1,c1=self.deriv(v,b,c)
        a2,b2,c2=self.deriv(v+.5*h*a1,b+.5*h*b1,c+.5*h*c1)
        a3,b3,c3=self.deriv(v+.5*h*a2,b+.5*h*b2,c+.5*h*c2)
        a4,b4,c4=self.deriv(v+h*a3,b+h*b3,c+h*c3)
        return v+h/6*(a1+2*a2+2*a3+a4),b+h/6*(b1+2*b2+2*b3+b4),c+h/6*(c1+2*c2+2*c3+c4)
    def local(self,b,c):
        P=self.probes
        z=np.column_stack((P@b,P@c,P@(1j*self.x*b),P@(1j*self.y*b))).real
        return np.sqrt(np.sum(z*z)/5)
    def excess(self,b,c,v):
        d=self.x*v[0]+self.y*v[1]
        return .5*(self.w@(abs(c+1j*d*b)**2+(self.D-d*d)*abs(b)**2))

def trial(spec):
    grid,kind,param,E,tail=spec
    tag,L,cut,h=grid
    f=Field(L,cut)
    b,c=f.b0,f.c0
    v=START.copy()
    if kind=='twin':
        from matched import twin
        c=c+np.sqrt(E)*twin(f)
        axis=np.array([0.,1.])
    elif kind=='rate':
        c=c+np.sqrt(E)*f.profile(param)
        axis=np.array([0.,1.])
    elif kind=='speed':
        v=np.array([param,0.])
        axis=np.array([1.,0.])
    elif kind=='turn':
        v=SPEED*np.array([np.cos(np.radians(param)),np.sin(np.radians(param))])
        axis=START-v;axis/=np.linalg.norm(axis)
    else: raise ValueError(kind)
    H,P=f.invariants(v,b,c)
    delta=H-f.H0; dP=P-f.P0
    cost=.5*M*np.sum((v-START)**2)+f.excess(b-f.b0,c-f.c0,START)
    assert abs(delta-START@dP-cost)<1e-15
    if kind in ('rate','twin'):
        assert abs(delta-E)<1e-15 and np.linalg.norm(dP)<1e-15
    _,bs,cs=f.m.steady(*v)
    stored=f.invariants(v,bs,cs)[0]-f.H0
    if kind=='turn': assert abs(stored)<2e-14 and abs(delta)<2e-14
    key=f'{tag}_{kind}_{param:g}_{E:.0e}'
    rows=[];proj=[];times=[]
    for i in range(round(tail/h)+1):
        t=i*h
        if t<=6:
            times.append(t);proj.append(axis@f.force(b))
        if i%round(.1/h)==0:
            _,bs,cs=f.m.steady(*v)
            energy,mom=f.invariants(v,b,c)
            ref=f.invariants(v,bs,cs)[0]-f.H0
            rows.append([t,*v,np.degrees(np.arctan2(v[1],v[0])),*f.force(b),energy-f.H0,*(mom-f.P0),f.local(b-bs,c-cs),ref,f.excess(b-bs,c-cs,v)])
        if i<round(tail/h):v,b,c=f.step(v,b,c,h)
    data=np.array(rows)
    t=data[:,0];mis=data[:,9]
    half,peak,amp=reaction_times(np.array(times),proj)
    out=dict(run=key,grid=tag,case=kind,parameter=param,added_energy=delta,steady_change=stored,dPx=dP[0],dPy=dP[1],energy_minus_v_dot_dP=cost,
        force_half_time=half,force_peak_time=peak,force_first_peak=amp,local_initial=mis[0],
        local_20=settling(t,mis,.2),local_10=settling(t,mis,.1),local_05=settling(t,mis,.05),local_last_ratio=mis[-1]/mis[0],
        max_abs_angle=max(abs(data[:,3])),last_angle=data[-1,3],last_speed=np.linalg.norm(data[-1,1:3]),
        energy_drift=max(abs(data[:,6]-delta)),momentum_drift=np.max(np.linalg.norm(data[:,7:9]-dP,axis=1)),duration=tail)
    assert abs(data[0,6]-delta)<1e-15 and out['energy_drift']<5e-9 and out['momentum_drift']<1e-9
    if tag in ('fine','long'): 
        np.savetxt(ROOT/(key+'.csv'),data,delimiter=',',header=COLUMNS,comments='',fmt='%.13g')
    print(key,*(('—' if out[k] is None else '%.7g'%out[k]) for k in ['force_peak_time','local_20','local_10','local_05','local_last_ratio','energy_drift','momentum_drift']),flush=True)
    return out

if __name__=='__main__':
    dv=2*SPEED*np.sin(np.pi/12)
    cases=[('rate',w,e,96.) for w in WIDTHS for e in LEVELS]+[('turn',a,0.,96.) for a in (15,30,60,90)]+[('speed',SPEED+j*dv,0.,96.) for j in (-1,1)]
    cases+=[('twin',0.,e,96.) for e in LEVELS]
    tests=[(grid,*q) for grid in (COARSE,NOMINAL) for q in cases]
    tests=[(('long',324.,2.6,.05),'rate',5.,1e-5,260.)]+tests
    with ProcessPoolExecutor(max_workers=5) as pool:
        results=list(pool.map(trial,tests))
    write_csv('summary.csv',results)
