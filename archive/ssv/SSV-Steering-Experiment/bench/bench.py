"""Proposed apparatus. All units SI. Linear surrogate, not a fit to real equipment.
Run with NumPy and SciPy. Both inputs are applied in separate unconstrained simulations.
"""
import numpy as np
from scipy.integrate import solve_ivp, simpson
from pathlib import Path
import csv
root=Path(__file__).resolve().parent
m,M,k,K,c,d=.100,.5,4.,16.,.25,.005
T=.2
V=.1
goal=V*np.array([np.cos(np.pi/6),.5])
zero=np.zeros(2)
init=np.r_[zero,V,0,zero,zero]
def pulse(t,amp):
    if t<=0 or t>=T:return np.zeros(2),np.zeros(2),np.zeros(2)
    u=t/T
    H=256*(u*(1-u))**4
    H1=1024*(u*(1-u))**3*(1-2*u)/T
    H2=1024*(u*(1-u))**2*(3*(1-2*u)**2-2*u*(1-u))/T**2
    return amp*H,amp*H1,amp*H2
def control(t,amp,mode):
    f,df,ddf=pulse(t,amp)
    if mode=='direct':return f,zero
    if mode=='simple':return zero,f
    return zero, (M*ddf+c*df+(k+K)*f)/k
def solve(mode,amp,tmax=T,off=False):
    def fun(t,s):
        x,v,y,w=s.reshape(4,2)
        F,J=control(t,amp,mode)
        spring=k*(y-x) if not off else zero
        return np.r_[v,(spring-d*v+F)/m,w,(-spring-K*y-c*w+J)/M]
    return solve_ivp(fun,(0,tmax),init,rtol=2e-11,atol=1e-13,max_step=.001,dense_output=True).sol
def tune(mode):
    base=solve(mode,zero)(T)[2:4]
    gain=np.column_stack([solve(mode,vec)(T)[2:4]-base for vec in np.eye(2)])
    return np.linalg.solve(gain,goal-base)
if __name__=='__main__':
    tr=np.arange(1101)/2000
    ind=round(T*2000)
    amps=tune('direct');simple=tune('simple')
    output=[tr];header=['time_s']
    summary=[]
    for mode,coef,disconnected in [('coast',zero,False),('direct',amps,False),('matched',amps,False),('simple',simple,False),('uncoupled',amps,True)]:
        ctrl='matched' if mode=='uncoupled' else mode
        path=solve(ctrl,coef,tr[-1],disconnected)(tr).T
        x,v,y,w=path.reshape(-1,4,2).transpose(1,0,2)
        inputs=np.array([control(t,coef,ctrl) for t in tr])
        F,J=inputs.transpose(1,0,2)
        power=(F*v+J*w).sum(1)
        energy=.5*(m*(v*v).sum(1)+M*(w*w).sum(1)+K*(y*y).sum(1)+(0 if disconnected else k)*((y-x)**2).sum(1))
        loss=(d*v*v+c*w*w).sum(1)
        angle=np.degrees(np.arctan2(v[:,1],v[:,0]))
        pathmax=lambda p:np.max(np.linalg.norm(p,axis=1))
        if mode=='direct':base=path;f=F
        if mode=='matched':
            assert pathmax(path[:,:4]-base[:,:4])<1e-8
            assert pathmax(path[ind:]-base[ind:])<1e-8
            assert pathmax(y-base[:,4:6]-f/k)<1e-8
        if mode in ['direct','matched','simple']:assert np.linalg.norm(v[ind]-goal)<1e-8
        info=dict(mode=mode,target_heading_deg=angle[ind],speed_m_s=np.linalg.norm(v[ind]),peak_force_N=pathmax(J+F),puck_travel_mm=pathmax(x)*1e3,stage_travel_mm=pathmax(y)*1e3,peak_stage_speed_m_s=pathmax(w),peak_stage_acceleration_m_s2=pathmax(((-k if not disconnected else 0)*(y-x)-K*y-c*w+J)/M),supplied_mJ=1e3*simpson(np.maximum(power,0),x=tr),returned_mJ=1e3*simpson(np.maximum(-power,0),x=tr),net_mJ=1e3*simpson(power,x=tr),balance_error_J=simpson(power-loss,x=tr)-energy[-1]+energy[0],vx_50ms_later=v[ind+100,0],vy_50ms_later=v[ind+100,1])
        summary.append(info)
        for name,p in [('puck_m',x),('puck_v_m_s',v),('frame_m',y),('frame_v_m_s',w),('direct_N',F),('frame_N',J)]:
            for j in range(2):
                output.append(p[:,j]);header.append(mode+'_'+name+'_'+'xy'[j])
        print(mode, {k:round(n,7) for k,n in info.items() if k!='mode'})
    np.savetxt(root/'bench_reference.csv',np.column_stack(output),delimiter=',',header=','.join(header),comments='',fmt='%.12g')
    with open(root/'bench_summary.csv','w',newline='') as f:
        z=csv.DictWriter(f,fieldnames=summary[0].keys());z.writeheader();z.writerows(summary)
    print(amps,simple)
