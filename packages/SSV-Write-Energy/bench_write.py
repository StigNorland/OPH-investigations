"""Transverse mechanical analogue in SI, using the previous bench parameters.
One frame actuator. No direct input to the puck. No measurements assumed.
"""
import numpy as np
from numpy.polynomial import Polynomial
from scipy.integrate import solve_ivp,simpson
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
m,M,k,K,c,d=.100,.5,4.,16.,.25,.005
U=.020
u=Polynomial([0.,1.])
def run(mode,T):
    # Reference puck path determines the required frame position and force.
    start=U if mode=='reverse' else 0.
    x=U*k*T**3/(6*m)*u**3*(1-u)**3
    if mode=='load': x=-u*x
    v=x.deriv()/T
    y=x+(m*v.deriv()/T+d*v)/k
    w=y.deriv()/T
    J=M*w.deriv()/T+k*(y-x)+K*y+c*w
    def rhs(t,a,f=0.):
        X,V,Y,W=a
        return V,(k*(Y-X)-d*V)/m,W,(-k*(Y-X)-K*Y-c*W+f)/M
    def integrate(func,t,a):
        return solve_ivp(func,(0,t[-1]),a,rtol=1.e-11,atol=1e-14,t_eval=t,max_step=.0005).y
    t=np.arange(round(2000*T)+1)/2000
    X,V,Y,W=integrate(lambda t,a:rhs(t,a,J(t/T)),t,[0.,0.,0.,start])
    assert np.max(abs(np.array([X[-1],V[-1],Y[-1],W[-1]])-[0,0,0,U if mode=='load' else -U]))<1.e-11
    F=J(t/T)
    P=F*W
    loss=d*V**2+c*W**2
    en=(m*V**2+M*W**2+k*(Y-X)**2+K*Y**2)/2
    pos,neg,net,heat=[simpson(z,x=t) for z in (P.clip(min=0),(-P).clip(min=0),P,loss)]
    de=en[-1]-en[0]
    assert abs(net-de-heat)<1e-10
    tc=np.arange(1001)/2000
    a,b,e,g=integrate(rhs,tc,[X[-1],V[-1],Y[-1],W[-1]])
    np.savetxt(root/f'bench_{mode}_{T:g}.csv',np.vstack([np.c_[t,X,V,Y,W,F,P,loss,en],np.c_[T+tc,a,b,e,g,np.zeros((len(tc),2)),d*b*b+c*g*g,(m*b*b+M*g*g+k*(e-a)**2+K*e**2)/2]]),delimiter=',',comments='',header='time_s,puck_m,puck_m_s,frame_m,frame_m_s,frame_force_N,power_W,loss_W,energy_J',fmt='%.12g')
    return dict(mode=mode,T_s=T,peak_abs_force_N=max(abs(F)),positive_J=pos,returned_J=neg,net_J=net,dH_J=de,dissipated_J=heat,supply_90pct_J=pos-.9*neg,puck_at_200ms_m=a[400],puck_peak_abs_m=max(abs(a)))
if __name__=='__main__':
    rows=[run(mode,T) for T in (.1,.2,.4) for mode in ('load','reverse')]
    with (root/'bench.csv').open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
