import numpy as np
from scipy.integrate import solve_bvp,simpson
def solve(w,r0):
 r=np.linspace(0,40,500)
 def ode(r,y):
    f,g=y
    return np.array([g,(1-w*w-2*f*f+1.5*f**4)*f])
 def bc(a,b):return [a[1],b[0]]
 y=1.05/np.sqrt(1+np.exp(1.6*(r-r0)))
 sol=solve_bvp(ode,bc,r,np.array([y,np.gradient(y,r)]),S=np.diag([0,-1]),tol=1e-9,max_nodes=16000)
 r=np.linspace(0,40,4001)
 f,g=sol.sol(r)
 I=lambda x:2*np.pi*simpson(r*x,x=r)
 E=I(.5*(g*g+(1+w*w)*f*f-f**4+.5*f**6))
 Q=w*I(f*f);B=.5*I(f*f*g*g)
 print(w,r0,sol.success,round(f[0],6),round(E,6),round(Q,6),round(B,5),round(E/(Q+1e-20),6),round(E-w*Q-.5*I(g*g),10))
 return sol
if __name__=="__main__":
 for w in (.76,.79,.82,.85):
    for R in (2,3.3,5):
        solve(w,R)
