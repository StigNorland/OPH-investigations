"""Same bare source as the directional memory test, same Fourier screen as Exper. 13.
Run python steering.py. No change to mode dispersion, coupling or bare mass.
"""
import os
for key in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[key]='1'
from experiment13 import Modes, SPEED
import math, numpy as np, json,csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT=Path(__file__).resolve().parent
M=.1
B=10. # ideal external linear momentum reservoir
V=SPEED
A=math.pi/6
initial=np.array([V,0.])
target=np.array([V*math.cos(A),V*math.sin(A)])
ZERO=np.zeros(2)
def pulse(t,T,coeff):
    if t<=0 or t>=T:return ZERO,ZERO,ZERO
    z=t/T
    h=140*z**3*(1-z)**3/T
    dh=420*z*z*(1-z)**2*(1-2*z)/T**2
    ddh=840*z*(1-z)*(1-5*z+5*z*z)/T**3
    theta=A*z**4*(35-84*z+70*z*z-20*z**3)
    x,y=coeff
    cs,sn=math.cos(theta),math.sin(theta)
    r=np.array([cs*x-sn*y,sn*x+cs*y])
    n=np.array([-r[1],r[0]])
    return h*r,dh*r+A*h*h*n,(ddh-A*A*h**3)*r+3*A*h*dh*n

class Lab:
    def __init__(self,L,cut,T,step):
        m=self.m=Modes(L,cut)
        self.T=T
        self.n=round(T/step);self.h=T/self.n
        self.x,self.y=m.x,m.y
        self.S=m.source
        self.w=m.weight
        self.g=m.weight*m.source
        self.D=m.D
        self.susc=self.g@(self.S*self.x**2/self.D)
        self.Q=self.S/self.D/self.susc
        _,b,c=m.steady(*initial)
        self.b0=b.astype(complex);self.c0=c
        self.orig=self.measure(initial,b,c)
        self.added=self.orig[1][0]/V-M
    def measure(self,v,b,c):
        _,_,px,py,H=self.m.measurements(b,c)
        return H+.5*M*(v@v),np.array([px,py])+M*v
    def run(self,mode,coeff,ref=None,record=False,tail=0):
        h=self.h
        m=self.m
        x,y=self.x,self.y
        S=self.S
        w=self.w
        g=self.g
        D=self.D
        Q=self.Q
        T=self.T
        def dot(l):return x*l[0]+y*l[1]
        def rhs(state,t,ind,output=False):
            v,b,c=state
            F,dF,ddF=pulse(t,T,coeff)
            amp=g*b.imag
            R=np.array([amp@x,amp@y])
            ext=F if mode=='direct' else ZERO
            a=(R+ext)/M
            d=dot(v)
            if mode=='direct' or t>=T or t<=0:
                J=0.
            elif mode=='dipole':
                # Plain gradient of a Gaussian, in coordinates relative to source.
                J=1j*S*dot(F)/self.susc
            else:
                # Feed-forward waveform computed on the direct trajectory.
                # The phase correction puts it in the ACTUAL comoving coordinates.
                vr,ar,rr=ref[ind]
                dr=dot(vr)
                J=Q*(1j*dot(ddF)+2*dr*dot(dF)+(1j*(D-dr*dr)+dot(ar))*dot(F))
                J*=np.exp(1j*dot(pos_now-rr))
            res=(a,c+1j*d*b,-D*b-S+1j*d*c+J)
            if not output:return res
            # External power J*s_t and momentum input -J*grad(s) on field.
            if np.isscalar(J):
                power=ext@v
                force=ext
            else:
                power=w@(J.real*c.real+J.imag*c.imag)
                wf=w*(J.real*b.imag-J.imag*b.real)
                force=np.array([wf@x,wf@y])
            return res, power, force, R
        def shift(a,k,s):
            return (a[0]+s*k[0],a[1]+s*k[1],a[2]+s*k[2])
        def slopes(z,t,ind,pos):
            nonlocal pos_now
            pos_now=pos
            return rhs(z,t,ind,record)
        z=(initial,self.b0,self.c0)
        pos=np.zeros(2);pos_now=pos
        records=[];refvec=[];Ep=self.orig[0];Pp=self.orig[1]
        n=self.n+round(tail/h)
        for i in range(n+1):
            t=i*h
            out=slopes(z,t,2*i,pos)
            if record:
                k1,power,K,R=out
                v,b,c=z
                energy,P=self.measure(*z)
                Ip=P-Pp
                rec=Ip@Ip/(2*B)
                # Linear reservoir has momentum -Ip. Use its energy derivative.
                ptot=power+(Ip@K)/B
                records.append([t,*pos,*v,*k1[0],*R,energy-Ep,*Ip,power,*K,rec,ptot])
                refvec.append((v,k1[0],pos))
            else:k1=out
            if i==n:break
            z2=shift(z,k1,h*.5)
            o2=slopes(z2,t+h*.5,2*i+1,pos+z[0]*h*.5)
            k2=o2[0] if record else o2
            z3=shift(z,k2,h*.5)
            o3=slopes(z3,t+h*.5,2*i+1,pos+z2[0]*h*.5)
            k3=o3[0] if record else o3
            z4=shift(z,k3,h)
            o4=slopes(z4,t+h,2*i+2,pos+z3[0]*h)
            k4=o4[0] if record else o4
            pos=pos+(h/6)*(z[0]+2*z2[0]+2*z3[0]+z4[0])
            z=tuple(z[j]+(h/6)*(k1[j]+2*k2[j]+2*k3[j]+k4[j]) for j in range(3))
        if not record:return z[0]
        return np.array(records),refvec,z
    def shoot(self,mode,guess=None):
        # Solve only for two pulse amplitudes (not the path).
        a=np.array([0.,(M+self.added)*V*A]) if guess is None else np.array(guess)
        H=np.array([[math.cos(A/2),math.sin(A/2)],[-math.sin(A/2),math.cos(A/2)]])*M
        err=self.run(mode,a)-target
        for j in range(14):
            if np.linalg.norm(err)<1e-12:return a
            da=-H@err
            a=a+da
            e=self.run(mode,a)-target
            de=e-err
            H+=np.outer(da-H@de,de)/(de@de)
            err=e
        raise ValueError((mode,self.T,a,err))
    def interpolate(self,vec):
        # Cubic Hermite values and slopes at half steps.
        h=self.h
        ref=[]
        for (v,a,r),(V,b,R) in zip(vec,vec[1:]):
            ref.append((v,a,r))
            ref.append(((v+V)/2+h*(a-b)/8,1.5*(V-v)/h-(a+b)*.25,(r+R)/2+h*(v-V)/8))
        ref.append(vec[-1])
        return ref

COLS='t,x,y,vx,vy,ax,ay,Ffieldx,Ffieldy,deltaE,deltaPx,deltaPy,portPower,inputFx,inputFy,reservoirKE,totalPower'
def simulate(spec):
    label,L,cut,h,T=spec
    lab=Lab(L,cut,T,h)
    start=lab.orig
    coeff=lab.shoot('direct')
    s=lab.run('direct',coeff,record=True)
    ref=lab.interpolate(s[1])
    rows=[]
    for mode in ('direct','matched','dipole'):
        coef=lab.shoot(mode) if mode=='dipole' else coeff
        z=s if mode=='direct' else lab.run(mode,coef,ref=ref,record=True)
        a=z[0]
        v,b,c=z[2]
        _,bs,cs=lab.m.steady(*v)
        # Positive norm of departure from a coasting field. Distinct from lab energy.
        mismatch=.5*lab.w@(abs(c-cs)**2+lab.D*abs(b-bs)**2)
        trajectory=np.max(np.linalg.norm(a[:,3:5]-s[0][:,3:5],axis=1))
        F=a[:,13:15]; power=a[:,16]
        from scipy.integrate import simpson
        inp=simpson(F,dx=h,axis=0)
        work=simpson(power,dx=h)
        # Exact area under the positive part of the piecewise-linear power trace.
        p,q=power[:-1],power[1:]
        area=(np.maximum(0,p)+np.maximum(0,q))*h/2
        mask=(p*q<0)
        area[mask]=.5*h*np.maximum(p[mask],q[mask])**2/abs(p[mask]-q[mask])
        gross=area.sum()
        net=a[-1,9]+a[-1,15]
        info=dict(label=label,mode=mode,T=T,L=L,cut=cut,dt=h,coef_t=coef[0],coef_n=coef[1],
            heading_deg=np.degrees(np.arctan2(v[1],v[0])),speed=np.linalg.norm(v),
            max_velocity_diff=trajectory,deltaH=a[-1,9],recoil=a[-1,15],net=net,
            positive=gross,returned=gross-net,loss10=net+.1*(gross-net),
            impulse_x=inp[0],impulse_y=inp[1],energy_error=abs(work-net),momentum_error=np.linalg.norm(inp-a[-1,10:12]),
            max_power=np.max(abs(power)),max_speed_excursion=np.max(abs(np.linalg.norm(a[:,3:5],axis=1)-V)),
            field_mismatch=mismatch,final_x=a[-1,1],final_y=a[-1,2],
            b_diff=np.max(abs(b-s[2][1])),c_diff=np.max(abs(c-s[2][2])))
        rows.append(info)
        if label=='fine':
            np.savetxt(ROOT/f'{mode}_T{T}.csv',a,delimiter=',',header=COLS,fmt='%.15g',comments='')
        print(label,T,mode,{k:'%.6g'%info[k] for k in ('heading_deg','speed','deltaH','recoil','net','positive','energy_error','momentum_error','max_velocity_diff','field_mismatch')},flush=True)
    return rows
if __name__=='__main__':
    specs=[(lab,L,cut,h,T) for lab,L,cut,h in [('coarse',64,2.6,.025),('fine',96,3.,.0125)] for T in (5,10,20)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        allrows=[row for group in pool.map(simulate,specs) for row in group]
    with open(ROOT/'summary.csv','w',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=allrows[0].keys());writer.writeheader();writer.writerows(allrows)
