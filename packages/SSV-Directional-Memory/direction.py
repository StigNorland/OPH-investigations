"""Directional memory in the SSV–OPH 13 field. Python 3.10+, numpy, scipy."""
import os
for key in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import numpy as np
import json
from experiment13 import Modes, SPEED

ROOT=Path(__file__).resolve().parent
# The free release extension uses the total mass of the two ends of Exp 14
# as the ordinary bare mass of ONE Exp 13 Gaussian. No internal rotation.
M=.1
V=SPEED
EAST=np.array([V,0.])
NORTH=np.array([0.,V])
ZERO=np.zeros(2)
HEADER='time,fx,fy,vx,vy,field_px,field_py,total_energy,px,py'

def initial(m,old,kind='travelling'):
    _,b,c=m.steady(*old)
    if kind=='erase':
        c=np.zeros_like(c)
    if kind=='balanced':
        # Prepare synthetic initial data. Make the field velocity orthogonal
        # to the net y-momentum functional, then match the original kinetic energy.
        w=m.weight*m.y**2*b*b
        Dbar=(w@m.D)/w.sum()
        mask=m.D-Dbar
        c=c*mask*np.sqrt(w.sum()/(w@(mask**2)))
    return b.astype(complex),c

def momentum_slope(m,b,c):
    # derivative of the force due solely to the initial field velocity
    return (m.weight*m.source*c.imag)@m.y

def advance(m,b,c,v,dt,co,si,ns):
    d,bs,cs=m.steady(*v)
    phase=np.exp(1j*d*dt)
    db,dc=b-bs,c-cs
    return bs+phase*(co*db+si*dc),cs+phase*(co*dc+ns*db)

def prescribed(m,init,out,t):
    # Exact propagation on the new straight line, one oscillator per k.
    _,b0,c0=m.steady(*out)
    d=m.x*out[0]+m.y*out[1]
    db,dc=init[0]-b0,init[1]-c0
    result=[]
    for u in t:
        phase=np.exp(1j*d*u)
        co=np.cos(m.omega*u)
        si=np.sin(m.omega*u)
        b=b0+phase*(co*db+si/m.omega*dc)
        c=c0+phase*(co*dc-m.omega*si*db)
        fx,fy,px,py,e=m.measurements(b,c)
        result.append([u,fx,fy,*out,px,py,e+.5*M*(out@out),px+M*out[0],py+M*out[1]])
    return np.array(result)

def free(m,init,h,tail=8.):
    b,c=init
    v=EAST.copy()
    co,si=np.cos(m.omega*h),np.sin(m.omega*h)
    sn,ns=si/m.omega,-m.omega*si
    rows=[]
    f=m.measurements(b,c)[:2]
    for i in range(round(tail/h)+1):
        fx,fy,px,py,e=m.measurements(b,c)
        rows.append([i*h,fx,fy,*v,px,py,e+.5*M*(v@v),px+M*v[0],py+M*v[1]])
        if i==round(tail/h):break
        mid=v+h*.5*f/M
        b,c=advance(m,b,c,mid,h,co,sn,ns)
        f=m.measurements(b,c)[:2]
        v=mid+h*.5*f/M
    return np.array(rows)

def gradual(m,old,h,duration=1.,tail=6.):
    # Constant-speed steering from +/- y to +x with zero acceleration at endpoints.
    b,c=initial(m,old)
    co,si=np.cos(m.omega*h),np.sin(m.omega*h)
    def direction(t):
        z=np.clip(t/duration,0.,1.)
        a=np.sign(old[1])*np.pi*.5*(1-z**3*(10-15*z+6*z*z))
        return V*np.array([np.cos(a),np.sin(a)])
    rows=[]
    n=round((duration+tail)/h)
    for i in range(n+1):
        v=direction(i*h)
        fx,fy,px,py,e=m.measurements(b,c)
        rows.append([i*h-duration,fx,fy,*v,px,py,e+.5*M*(v@v),px+M*v[0],py+M*v[1]])
        if i<n:
            b,c=advance(m,b,c,direction((i+.5)*h),h,co,si/m.omega,-m.omega*si)
    return np.array(rows)

def drift(a):
    return dict(energy=float(np.max(abs(a[:,7]-a[0,7]))),momentum=float(np.linalg.norm(a[:,8:]-a[0,8:],axis=1).max()))

def run(name,L,k,h):
    m=Modes(L,k)
    t=np.arange(round(8/h)+1)*h
    n=initial(m,NORTH)
    south=initial(m,-NORTH)
    assert np.array_equal(n[0],south[0]) and np.array_equal(n[1],-south[1])
    # Use a straight sudden stop (v -> 0) as the parameter-free prediction
    # for the y reaction after a right angle change (+v y -> +v x).
    stop=prescribed(m,initial(m,EAST),ZERO,t)
    up=prescribed(m,n,EAST,t)
    down=prescribed(m,south,EAST,t)
    coast=prescribed(m,initial(m,EAST),EAST,t)
    erase=prescribed(m,initial(m,NORTH,'erase'),EAST,t)
    z1=prescribed(m,initial(m,NORTH,'balanced'),EAST,t)
    z2=prescribed(m,initial(m,-NORTH,'balanced'),EAST,t)
    free1=free(m,n,h)
    free2=free(m,south,h)
    fz1=free(m,initial(m,NORTH,'balanced'),h)
    fz2=free(m,initial(m,-NORTH,'balanced'),h)
    gentle1=gradual(m,NORTH,h)
    gentle2=gradual(m,-NORTH,h)
    idx=round(1/h)
    mask=t<=2
    def relative(a,b):return float(np.linalg.norm(a-b)/np.linalg.norm(b))
    def peak(data,col):return float(np.max(abs(data[:,col])))
    info=dict(box=L,cutoff=k,dt=h,speed=V,bulk_momentum_y=float(up[0,6]),
        max_coast_force=peak(coast,1),max_erased_y=peak(erase,2),
        same_initial_shapes=bool(np.array_equal(n[0],south[0])),
        opposite_initial_field_rates=bool(np.array_equal(n[1],-south[1])),
        max_turn_y_symmetry_error=peak(up+down,2),
        initial_turn_fy_slope=float(momentum_slope(m,*n)),
        initial_stop_fx_slope=float((m.weight*m.source*initial(m,EAST)[1].imag)@m.x),
        straight_stop_fx_1=float(stop[idx,1]),turn_fy_1=float(up[idx,2]),
        turn_south_fy_1=float(down[idx,2]),turn_fy_4=float(up[4*idx,2]),
        straight_transfer_relative_l2_0_2=relative(stop[mask,1],up[mask,2]),
        straight_transfer_relative_l2_0_8=relative(stop[:,1],up[:,2]),
        balanced_momentum_norm=float(np.linalg.norm(z1[0,5:7])),
        balanced_south_momentum_norm=float(np.linalg.norm(z2[0,5:7])),
        balanced_energy_diff=float(z1[0,7]-up[0,7]),
        balanced_fy_1=float(z1[idx,2]),balanced_south_fy_1=float(z2[idx,2]),
        balanced_free_vy_1=float(fz1[idx,4]),balanced_free_south_vy_1=float(fz2[idx,4]),
        balanced_free_drift=drift(fz1),balanced_free_symmetry_error=peak(fz1+fz2,4),
        free_vy_1=float(free1[idx,4]),free_south_vy_1=float(free2[idx,4]),
        free_peak_vy=peak(free1,4),free_peak_deflection_deg=float(np.max(np.abs(np.degrees(np.arctan2(free1[:,4],free1[:,3]))))),
        free_drift=drift(free1),free_symmetry_error=peak(free1+free2,4),
        smooth_fy_after_1=float(gentle1[2*idx,2]),smooth_south_fy_after_1=float(gentle2[2*idx,2]))
    assert info['max_erased_y']<1e-15 and info['max_coast_force']<1e-15
    assert info['max_turn_y_symmetry_error']<1e-14 and info['free_symmetry_error']<1e-13
    assert info['balanced_momentum_norm']<1e-15 and abs(info['balanced_energy_diff'])<1e-14
    assert info['free_drift']['momentum']<2e-8 and info['free_drift']['energy']<2e-8
    assert info['balanced_free_drift']['momentum']<2e-8 and info['balanced_free_symmetry_error']<1e-13
    if name=='fine':
        for key,a in dict(stop=stop,north=up,south=down,coast=coast,erased=erase,
              balanced_north=z1,balanced_south=z2,free_north=free1,free_south=free2,
              free_balanced_north=fz1,free_balanced_south=fz2,
              smooth_north=gentle1,smooth_south=gentle2).items():
            np.savetxt(ROOT/(key+'.csv'),a,delimiter=',',header=HEADER,comments='',fmt='%.14g')
    return info

if __name__=='__main__':
    output={}
    for spec in [('coarse',80.,2.8,.0125),('fine',120.,3.4,.00625)]:
        output[spec[0]]=run(*spec)
        print(spec[0],json.dumps(output[spec[0]],indent=2),flush=True)
    (ROOT/'results.json').write_text(json.dumps(output,indent=2)+'\n')
