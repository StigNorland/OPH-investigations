import numpy as np
from scipy.integrate import simpson
from probe import solve
w=.79
sol=solve(w,2.)
assert sol.success
r=np.linspace(0,40,8001)
f,g=sol.sol(r)
I=lambda x:2*np.pi*simpson(r*x,x=r)
s=f*f
E=I(.5*(g*g+(1+w*w)*s-s*s+.5*s**3))
Q=w*I(s); B=.5*I(s*g*g)
assert 0<E<Q and abs(E-w*Q-.5*I(g*g))<1e-8
np.savetxt('reference.csv',[[w,E,Q,B]],header='omega,energy,charge,B',delimiter=',',comments='')
for n in (192,288,384):
 x=(np.arange(n)-n//2)*96/n
 R=np.hypot(x[:,None],x)
 amp=sol.sol(np.minimum(R,40).ravel())[0]
 amp[R.ravel()>=40]=0
 amp.astype('float64').tofile('start%d.bin'%n)
