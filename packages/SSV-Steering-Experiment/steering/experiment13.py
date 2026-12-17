"""Prescribed turns of a rigid source coupled to a two-dimensional elastic field."""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.integrate import trapezoid

OUT = Path(__file__).resolve().parent
G, WIDTH, SPEED = .85, 2., .12
PRE_DURATION, PRE_ANGLE, TURN_ANGLE = 3.5, .30, .35


def heading(u, duration, pre=False, coast=False):
    if -PRE_DURATION < u < 0 and pre:
        arg = np.pi*(1+u/PRE_DURATION)
        return PRE_ANGLE*np.sin(arg)**4, 4*PRE_ANGLE*np.pi/PRE_DURATION*np.sin(arg)**3*np.cos(arg)
    if coast:
        return 0., 0.
    z = np.clip(u/duration, 0., 1.)
    return TURN_ANGLE*z**3*(10-15*z+6*z*z), TURN_ANGLE/duration*30*z*z*(1-z)**2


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

    def run(self,duration,dt,pre=False,coast=False,tail=10.):
        first=-PRE_DURATION
        n=round((duration+tail-first)/dt)
        times=first+dt*np.arange(n+1)
        _,b,c=self.steady(SPEED,0.)
        cs,sn=np.cos(self.omega*dt),np.sin(self.omega*dt)
        rows=[]
        pos=np.zeros(2)
        for j,u in enumerate(times):
            theta,rate=heading(u,duration,pre,coast)
            vx,vy=SPEED*np.cos(theta), SPEED*np.sin(theta)
            normal=np.array([-np.sin(theta),np.cos(theta)])
            fx,fy,px,py,energy=self.measurements(b,c)
            rows.append([u,*pos,vx,vy,rate*SPEED,fx,fy,normal@[fx,fy],px,py,energy])
            if j==n:
                break
            a,_=heading(u+.5*dt,duration,pre,coast)
            v=SPEED*np.array([np.cos(a),np.sin(a)])
            d,bs,cs0=self.steady(*v)
            rotate=np.exp(1j*d*dt)
            db,dc=b-bs,c-cs0
            b=bs+rotate*(cs*db+(sn/self.omega)*dc)
            c=cs0+rotate*(cs*dc-self.omega*sn*db)
            pos+=v*dt
        arr=np.array(rows)
        # Homogeneity lets us translate each incoming path so both join at the origin.
        arr[:,1:3]-=arr[np.argmin(abs(arr[:,0])),1:3].copy()
        return arr


COLS='time,x,y,vx,vy,normal_accel,fx,fy,normal_force,field_px,field_py,field_plus_interaction_energy'


def main():
    results={}
    for tag,L,cut,h in [('main',80.,2.8,.025),('refined',120.,3.4,.0125)]:
        model=Modes(L,cut)
        _,b,c=model.steady(SPEED,0)
        m=model.measurements(b,c)[2]/SPEED
        info=dict(transverse_added_mass=m, length=L,k_cutoff=cut,step=h)
        paths={}
        for name,duration,pre,coast in [
            ('straight',5.,False,True),('prior_then_coast',5.,True,True),('turn',5.,False,False),('prior_turn',5.,True,False),
            ('slow16',16.,False,False),('slow32',32.,False,False),('slow64',64.,False,False)]:
            a=model.run(duration,h,pre,coast,tail=10. if duration==5 else 0.)
            np.savetxt(OUT/(tag+'_'+name+'.csv'),a,delimiter=',',header=COLS,comments='',fmt='%.13g')
            paths[name]=a
            mid=a[np.argmin(abs(a[:,0]-duration/2))]
            residual_p=a[-1,9:11]-a[0,9:11]+trapezoid(a[:,6:8],a[:,0],axis=0)
            residual_e=a[-1,11]-a[0,11]+trapezoid(np.sum(a[:,3:5]*a[:,6:8],axis=1),a[:,0])
            info[name]=dict(midpoint_force=mid[8],midpoint_acceleration=mid[5],
                            force_ratio=-mid[8]/(m*mid[5]) if not coast else None,
                            max_force=float(np.linalg.norm(a[:,6:8],axis=1).max()),
                            impulse_balance_error=float(np.linalg.norm(residual_p)),
                            work_balance_error=abs(residual_e))
        a,b=paths['turn'],paths['prior_turn']
        mid=np.argmin(abs(a[:,0]-2.5))
        post=a[:,0]>=0.
        after=a[:,0]>=5.
        tailidx=np.flatnonzero(after)[np.argmax(a[after,7])]
        info['comparison']=dict(max_matched_kinematic_discrepancy=float(abs(a[post,1:6]-b[post,1:6]).max()),
                signed_midpoint_difference=b[mid,8]-a[mid,8],
                midpoint_force_change_fraction=(b[mid,8]-a[mid,8])/abs(a[mid,8]),
                largest_positive_fy_after_turn=a[tailidx,7],positive_fy_time=a[tailidx,0],
                fy_at_8=a[np.argmin(abs(a[:,0]-8)),7])
        theta,_=heading(2.5,5.)
        normal=np.array([-np.sin(theta),np.cos(theta)])
        residual_force=(paths['prior_then_coast'][mid,6:8]-paths['straight'][mid,6:8])@normal
        full_difference=b[mid,8]-a[mid,8]
        info['residual_control']=dict(residual_force_on_common_normal=residual_force,
            raw_difference=full_difference,turn_specific_difference=full_difference-residual_force,
            residual_fraction=residual_force/full_difference,
            fractional_change_in_turn_response=(full_difference-residual_force)/a[mid,8])
        results[tag]=info
        print(tag,json.dumps(info),flush=True)
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n')


if __name__=='__main__':
    main()
