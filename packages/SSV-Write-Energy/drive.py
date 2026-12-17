"""Drive the field through a load or sign change. Check port work and impulse
and forward integrate from the input state with only the scripted lab drive."""
from test_write import *
from numpy.polynomial import Polynomial
from scipy.integrate import simpson

u=Polynomial([0.,1.])
shapes={'load':u**3*(u-1)*(10-35*u+28*u*u)/3,
        'reverse':u*(1-u)-5*(u*(1-u))**2}
E=1e-5

def run(spec):
    kind,T,n=spec
    f=Field(*NOMINAL[1:3])
    Q=np.sqrt(E)*f.profile(3)
    B=f.force(Q)/M
    H=shapes[kind]
    h1,h2,I,L=H.deriv(),H.deriv(2),H.integ(),H.integ(2)
    def ref(z):
        r=START*T*z+B*(T**3*L(z))
        v=START+B*(T*T*I(z))
        a=B*T*H(z)
        d=f.x*v[0]+f.y*v[1]
        dd=f.x*a[0]+f.y*a[1]
        b=f.b0+T*H(z)*Q
        c=h1(z)*Q-1j*d*b
        J=(h2(z)/T-2j*d*h1(z))*Q+(f.D-d*d-1j*dd)*b+f.m.source
        return (r,v,b,c),J
    def deriv(x,wave):
        r,v,b,c=x
        r0,J=wave
        dr=r-r0
        a,bt,ct=f.deriv(v,b,c)
        return v,a,bt,ct+J*np.exp(1j*(f.x*dr[0]+f.y*dr[1]))
    def add(x,k,h):
        return tuple(a+h*b for a,b in zip(x,k))
    dt=T/n
    X=ref(0)[0]
    init=f.invariants(*X[1:])
    rows=[]
    for i in range(2*n+1):
        target,J=ref(i/(2*n))
        r,v,b,c=target
        power=f.w@((J.conj()*c).real)
        pw=f.w*(J.conj()*b).imag
        en,p=f.invariants(v,b,c)
        rows.append([dt*i/2,power,pw@f.x,pw@f.y,en-init[0],*(p-init[1]),np.sqrt(f.w@abs(J)**2)])
        wave=(r,J)
        if i%2:
            k2=deriv(add(X,k1,dt/2),wave)
            k3=deriv(add(X,k2,dt/2),wave)
        else:
            if i:
                k4=deriv(add(X,k3,dt),wave)
                X=tuple(x+dt/6*(a+2*b1+2*c1+d) for x,a,b1,c1,d in zip(X,k1,k2,k3,k4))
            if i<2*n:k1=deriv(X,wave)
    tab=np.array(rows)
    work,*imp=simpson(tab[:,1:4],dx=dt/2,axis=0)
    plus=simpson(np.maximum(tab[:,1],0),dx=dt/2)
    minus=simpson(np.maximum(-tab[:,1],0),dx=dt/2)
    err=[np.max(abs(a-b)) for a,b in zip(X,target)]
    net=E if kind=='load' else 0.
    assert abs(work-net)<1.e-11 and np.linalg.norm(imp)<1.e-10
    assert np.linalg.norm(X[0]-START*T)<1e-9 and np.linalg.norm(X[1]-START)<1e-9
    assert max(err)<2e-8
    final=f.invariants(*X[1:])
    assert abs(final[0]-init[0]-net)<1e-11 and np.linalg.norm(final[1]-init[1])<1e-10
    if n==1024:
        np.savetxt(ROOT/f'port_{kind}_{T:g}.csv',tab,delimiter=',',header='t,power,impulse_rate_x,impulse_rate_y,energy_change,dpx,dpy,drive_norm',comments='',fmt='%.14g')
    out=dict(operation=kind,duration=T,steps=n,work_in=plus,work_return=minus,net_work=work,
        max_abs_power=max(abs(tab[:,1])),peak_drive=max(tab[:,7]),net_impulse_norm=np.linalg.norm(imp),
        forward_E_change=final[0]-init[0],forward_dP_norm=np.linalg.norm(final[1]-init[1]),
        max_position_error=err[0],max_velocity_error=err[1],max_b_error=err[2],max_c_error=err[3])
    print(kind,T,n,plus,minus,work,max(err),flush=True)
    return out

if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(run,[(k,t,n) for n in (512,1024) for k in shapes for t in (.5,2.,8.)]))
    write_csv('drive.csv',results)
