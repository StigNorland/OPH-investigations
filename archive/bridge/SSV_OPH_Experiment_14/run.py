"""Two Gaussian lobes, central elastic bond, shared 2-D Klein-Gordon field."""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[key]='1'
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

OUT=Path(__file__).resolve().parent
MASS,SPRING,G,SIGMA,SPEED,SPAN=.05,.016,.425,2.,.12,8.
TAIL=130.
COLS=['time_after_release','local_field_error','rms_relative_velocity','separation',
      'body_angle','angular_velocity','com_vx','com_vy','field_px','field_py',
      'energy','momentum_x','momentum_y','observed_turn_deg','left_vx','left_vy','right_vx','right_vy']

class Field:
    def __init__(self, box, cutoff, h):
        step=2*np.pi/box
        ks=step*np.arange(-int(cutoff/step),int(cutoff/step)+1)
        x,y=np.meshgrid(ks,ks)
        keep=((x>0)|((x==0)&(y>=0)))&(x*x+y*y<=cutoff**2)
        self.x,self.y=x[keep],y[keep]
        k2=self.x**2+self.y**2
        self.D=1+k2
        self.w=np.where((self.x==0)&(self.y==0),1.,2.)/box**2
        self.gk=G*np.exp(-SIGMA**2*k2/2)
        omega=np.sqrt(self.D)
        self.cs,self.sn,self.ns=np.cos(omega*h),np.sin(omega*h)/omega,-omega*np.sin(omega*h)
        self.h=h
        # Local probes on and around each lobe, additionally Gaussian-smoothed at scale 0.7.
        offsets=np.array([[0,0],[2,0],[-2,0],[0,2],[0,-2]])
        self.probes=self.w*np.exp(-.5*.7**2*k2)*np.exp(1j*(offsets[:,:1]*self.x+offsets[:,1:]*self.y))
    def steady(self,v):
        d=v[0]*self.x+v[1]*self.y
        b=-self.gk/(self.D-d*d)
        return d,b,-1j*d*b
    def advance(self,b,c,v):
        d,bs,cs=self.steady(v)
        db,dc=b-bs,c-cs
        z=np.exp(1j*d*self.h)
        return bs+z*(self.cs*db+self.sn*dc),cs+z*(self.cs*dc+self.ns*db)
    def phase(self,pos):
        sep=pos[0]-pos[1]
        return np.exp(1j*(self.x*sep[0]+self.y*sep[1]))
    def force(self,b,z):
        combined=np.array([b[0]+z*b[1],b[1]+z.conj()*b[0]])
        a=combined.imag*(self.w*self.gk)
        return np.column_stack((a@self.x,a@self.y))
    def diagnostics(self,b,c,z,vcom):
        _,bs,cs=self.steady(vcom)
        one,both=b[0]+z*b[1],c[0]+z*c[1]
        errb=one-bs*(1+z)
        errc=both-cs*(1+z)
        values=[]
        for phase in (1.,z.conj()):
            a=self.probes*(phase*errb)
            grad=np.stack([(a@(1j*self.x)).real,(a@(1j*self.y)).real],axis=1)
            values.extend([np.sum((self.probes@(phase*errb)).real**2),
                           np.sum((self.probes@(phase*errc)).real**2),np.sum(grad**2)])
        # Square root of the average local phase-space error at the ten probes.
        error=np.sqrt(sum(values)/10)
        pw=self.w*(both.conj()*one).imag
        momentum=np.array([pw@self.x,pw@self.y])
        energy=self.w@(.5*(abs(both)**2+self.D*abs(one)**2)+
                      self.gk*(one*(1+z.conj())).real)
        return error,momentum,energy

def target_velocity(u,T,angle,start=0.,chord=False):
    z=np.clip(u/T,0.,1.)
    blend=z**3*(10-15*z+6*z*z)
    if chord:
        first=np.array([np.cos(start),np.sin(start)])
        last=np.array([np.cos(start+angle),np.sin(start+angle)])
        return SPEED*((1-blend)*first+blend*last)
    a=start+angle*blend
    return SPEED*np.array([np.cos(a),np.sin(a)])

def run(case):
    tag,angle,method,T,box,cut,h,span,*extra=case
    tail=extra[0] if extra else TAIL
    start=np.radians(extra[1]) if len(extra)>1 else 0.
    field=Field(box,cut,h)
    p=np.array([[-span/2,0.],[span/2,0.]])
    v=np.tile(target_velocity(0.,T,0.,start),(2,1))
    _,bs,cs=field.steady(v[0])
    b=np.array([bs,bs],complex); c=np.array([cs,cs],complex)
    z=field.phase(p)
    f0=field.force(b,z)
    # Prestress balances the static field attraction in the starting traveling state.
    rest=span+f0[0,0]/SPRING
    def internal():
        sep=p[1]-p[0]; size=np.linalg.norm(sep)
        f=SPRING*(size-rest)*sep/size
        return field.force(b,z)+np.stack([f,-f])
    f=internal()
    weights=np.array([.5,.5]) if method in ('distributed','parallel') else np.array([1.,0.])
    rows=[]
    def observe(time):
        com=v.mean(axis=0)
        err,pfield,ef=field.diagnostics(b,c,z,com)
        sep=p[1]-p[0]; dv=v[1]-v[0]
        size=np.linalg.norm(sep)
        energy=ef+.5*MASS*np.sum(v*v)+.5*SPRING*(size-rest)**2
        momentum=pfield+2*MASS*com
        rows.append([time-T,err,np.linalg.norm(dv)/2,size,np.arctan2(sep[1],sep[0]),
                    (sep[0]*dv[1]-sep[1]*dv[0])/size**2,*com,*pfield,energy,*momentum,
                    np.degrees(np.arctan2(com[1],com[0])),*v.ravel()])
    observe(0.)
    for j in range(round((T+tail)/h)):
        time=j*h
        # Velocity Verlet. During steering the external impulse enforces the desired
        # centre-of-mass velocity at the midpoint and endpoint, in the chosen split.
        vm=v+.5*h*f/MASS
        if j<round(T/h):
            vm+=2*weights[:,None]*(target_velocity(time+.5*h,T,np.radians(angle),start,tag=='chord')-vm.mean(axis=0))
        if method=='parallel': vm[:]=vm.mean(axis=0)
        p+=h*vm
        for i in range(2):
            b[i],c[i]=field.advance(b[i],c[i],vm[i])
        z=field.phase(p); f=internal()
        v=vm+.5*h*f/MASS
        if j<round(T/h):
            v+=2*weights[:,None]*(target_velocity(time+h,T,np.radians(angle),start,tag=='chord')-v.mean(axis=0))
        if method=='parallel': v[:]=v.mean(axis=0)
        if (j+1)%round(.5/h)==0: observe((j+1)*h)
    a=np.array(rows)
    filename=f'{tag}_{angle}_{method}_T{T:g}_L{span:g}.csv'
    np.savetxt(OUT/filename,a,delimiter=',',header=','.join(COLS),comments='',fmt='%.13g')
    post=a[a[:,0]>=-1.e-8]; scale=post[0,1]
    def settling(frac):
        above=np.where(post[:,1]>frac*scale)[0]
        idx=above[-1]+1 if len(above) else 0
        return float(post[idx,0]) if idx<len(post) and post[-1,0]-post[idx,0]>=10 else None
    out=dict(file=filename,angle=angle,method=method,duration=T,length=span,step=h,box=box,cutoff=cut,
        tail=tail,start_deg=np.degrees(start),error_at_release=scale,field_time_5pct=settling(.05) if angle else None,
        field_time_10pct=settling(.1) if angle else None,field_time_2pct=settling(.02) if angle else None,
        final_fraction=post[-1,1]/scale if scale>1e-14 else None,
        release_relative_speed=post[0,2],end_relative_speed=post[-1,2],
        orientation_change_post_deg=np.degrees(np.unwrap(post[:,4])[-1]-post[0,4]),
        max_energy_drift=max(abs(post[:,10]-post[0,10])),
        max_momentum_drift=np.linalg.norm(post[:,11:13]-post[0,11:13],axis=1).max(),
        max_field_error=max(a[:,1]),departure_angle=post[0,13],final_angle=post[-1,13])
    print(filename,'settle',out['field_time_5pct'],'ratio',out['final_fraction'],flush=True)
    return out

if __name__=='__main__':
    specs=[('main',a,m,5.,152.,2.5,.125,8.) for a in (10,30,60) for m in ('distributed','end')]
    specs += [('main',0,'distributed',5.,152.,2.5,.125,8.)]
    specs += [('refine',a,m,5.,224.,3.0,.0625,8.) for a,m in [(10,'distributed'),(60,'distributed'),(60,'end')]]
    specs += [('rate',a,m,T,152.,2.5,.125,8.) for a,T in [(10,2.5),(60,15.)] for m in ('distributed','end')]
    specs += [('span',30,m,5.,152.,2.5,.125,L) for L in (4.,12.) for m in ('distributed','end')]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(run,specs))
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n')
