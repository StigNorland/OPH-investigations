"""SSV Experiment 30: conservative interaction-induced relational memory.

Reproducibility model (not an established physical theory).
Requires NumPy. Run: python SSV_Experiment_30.py

Two compact-support waves propagate on periodic chains and couple through
a common bistable coordinate q at one address. The coupling depends on
wave momenta, so separated waves leave no static drive at the encounter.
A set of 24 reversible oscillators stores correlations, and a geometrical
coordinate R is coupled to q. Energy is checked for the full Hamiltonian.
The RK4 integrator is not exactly symplectic; time-step convergence and
a numerical time-reversal test must be checked.
"""

import numpy as np,time
N=512; j=N//2; xA=j-90; xB=j+90; width=18; x=np.arange(N)
def bump(z):
    out=np.zeros_like(z,dtype=float);mask=np.abs(z)<1;zz=z[mask];out[mask]=(1-zz*zz)**3;return out
def deriv(z):
    out=np.zeros_like(z,dtype=float);mask=np.abs(z)<1;zz=z[mask];out[mask]=-6*zz*(1-zz*zz)**2;return out
def prepare(A=4,B=4):
    v=np.zeros((2,N));p=np.zeros((2,N))
    za=(x-xA)/width;zb=(x-xB)/width
    v[0]=A*bump(za);v[1]=B*bump(zb)
    p[0]=-A/width*deriv(za);p[1]=B/width*deriv(zb)
    return v,p
def run(A=4,B=4,g=.14,lam=.03,mq=1,kap=.003,delta=.3,mR=.6,
        alpha=.02,nb=24,dt=.025,T=220,snapstep=1,reverse=False):
    v,p=prepare(A,B);q=-1.;pq=0.;R=1.;pR=0.;y=np.zeros(nb);py=np.zeros(nb)
    freq=np.linspace(.04,.4,nb); freq2=freq*freq
    state0=(v.copy(),p.copy(),q,pq,R,pR,y.copy(),py.copy())
    def derivs(v,p,q,pq,R,pR,y,py):
        vd=p.copy()
        vd[0,j] -= g*(q+1)*p[1,j]
        vd[1,j] -= g*(q+1)*p[0,j]
        pd=np.roll(v,-1,axis=1)+np.roll(v,1,axis=1)-2*v
        dR=R-1-delta*(q+1)/2
        dy=y-alpha*(q+1)
        qd=pq/mq
        pqd=-lam*q*(q*q-1)+g*p[0,j]*p[1,j]+kap*delta/2*dR+np.sum(freq2*alpha*dy)
        Rd=pR/mR; pRd=-kap*dR
        yd=py.copy(); pyd=-freq2*dy
        return vd,pd,qd,pqd,Rd,pRd,yd,pyd
    def calcE(v,p,q,pq,R,pR,y,py):
        Ew=.5*np.sum(p*p)+.5*np.sum((np.roll(v,-1,axis=1)-v)**2)
        Em=pq*pq/(2*mq)+lam/4*(q*q-1)**2
        Eg=pR*pR/(2*mR)+kap/2*(R-1-delta*(q+1)/2)**2
        Eb=.5*np.sum(py*py+freq2*(y-alpha*(q+1))**2)
        Ei=-g*(q+1)*p[0,j]*p[1,j]
        return Ew+Em+Eg+Eb+Ei, Ew,Em,Eg,Eb,Ei
    def advance(state,h):
        k1=derivs(*state)
        k2=derivs(*(z+.5*h*k for z,k in zip(state,k1)))
        k3=derivs(*(z+.5*h*k for z,k in zip(state,k2)))
        k4=derivs(*(z+h*k for z,k in zip(state,k3)))
        return tuple(z+(h/6)*(k1i+2*k2i+2*k3i+k4i) for z,k1i,k2i,k3i,k4i in zip(state,k1,k2,k3,k4))
    state=state0
    E0=calcE(*state)[0]
    steps=round(T/dt); stride=max(1,round(snapstep/dt)); sn=[];drift=0.
    for k in range(steps+1):
        if k%stride==0:
            vv,pp,qq,ppq,RR,ppR,yy,ppy=state
            Et,Ew,Em,Eg,Eb,Ei=calcE(*state)
            drift=max(drift,abs(Et-E0))
            sn.append((k*dt,qq,RR,ppq/mq,ppR/mR,Et,Ew,Em,Eg,Eb,Ei,pp[0,j],pp[1,j], vv[0,j],vv[1,j]))
        if k==steps:break
        state=advance(state,dt)
    rev_err=None
    if reverse:
        vv,pp,qq,ppq,RR,ppR,yy,ppy=state
        rev=(vv, -pp,qq,-ppq,RR,-ppR,yy,-ppy)
        for _ in range(steps):rev=advance(rev,dt)
        base=(state0[0],-state0[1],state0[2],-state0[3],state0[4],-state0[5],state0[6],-state0[7])
        rev_err=max(np.max(np.abs(a-b)) for a,b in zip(rev,base))
    return np.array(sn),state,E0,drift,rev_err

if __name__ == "__main__":
    opts = dict(g=.12, lam=.03, mq=1, kap=.01, delta=.3, mR=1,
                alpha=.16, nb=24, dt=.025, T=285, snapstep=1)
    cases = [("Collision",4,4,{}), ("A alone",4,0,{}),
             ("B alone",0,4,{}), ("Weak collision",1.2,1.2,{}),
             ("No geometry coupling",4,4,{"delta":0}),
             ("No memory bath",4,4,{"alpha":0})]
    for name,a,b,overrides in cases:
        args = opts.copy(); args.update(overrides)
        trace,state,E0,drift,reversal = run(a,b,reverse=name=="Collision",**args)
        late = trace[trace[:,0] >= 135]
        print(f"{name:22s} E0={E0:.9f} rel_drift={drift/E0:.3e} "
              f"q_late=[{late[:,1].min():.6f},{late[:,1].max():.6f}] "
              f"R_late_mean={late[:,2].mean():.6f} "
              f"reversal_error={reversal}")
        if name=="Collision":
            np.savetxt("SSV_Experiment_30_trace.csv", trace, delimiter=",",
                header="s,q,R,qdot,Rdot,E_total,E_wave,E_memory,E_geom,E_bath,E_coupling,pA_at_site,pB_at_site,A_at_site,B_at_site",
                comments="")
    original_xB = xB
    xB = j+150 # Delayed arrival with same two initial pulses / same energy.
    trace,_,E0,drift,_ = run(4,4,**opts)
    xB = original_xB
    print(f"Delayed equal-energy control q_end={trace[-1,1]:.9f}, R_end={trace[-1,2]:.9f}")

