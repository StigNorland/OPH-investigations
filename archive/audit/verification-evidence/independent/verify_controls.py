"""Independent calculations against the shared gravity ledger. Python, NumPy, SciPy."""
import itertools
import json
import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.linalg import eig_banded, eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import beta

def average(f):
    return quad(f,0,np.pi,epsabs=1e-12)[0]/np.pi

def channel_response(k,probe):
    def integrand(y):
        b = 4*np.sin(y/2)**2
        d = 1+b
        absolute = 1/(k*np.sqrt(k*k+4*d))
        if probe=='state':
            return absolute
        if probe=='along':
            return (1-k*k*absolute)/d
        return b*absolute
    return average(integrand)

def hierarchy(x,d):
    levels = np.arange(64,dtype=float)
    w = (1-2.**-d)*2.**(-d*levels)
    lam = 2.**(-2*levels)
    response = sum(w/(lam+x*x))
    return 2+2*x*x*sum(w/(lam+x*x)**2)/(1+response)

def contact(L,dim):
    # Two free identical Cartesian boxes joined by a single unit bond.
    # Contact is centered on the shared face. Expand the free path Green
    # function in discrete cosine modes and remove the constant mean.
    m = np.arange(L)
    eig = 4*np.sin(np.pi*m/(2*L))**2
    weights = []
    for pos in [0]+[(L-1)//2]*(dim-1):
        w = 2/L*np.cos(np.pi*m*(pos+0.5)/L)**2
        w[0]=1/L
        weights.append(w)
    spec = sum(np.ix_(*([eig]*dim)))
    weight_grid = np.ones_like(spec)
    for axis_weight in np.ix_(*weights):
        weight_grid *= axis_weight
    spec.flat[0]=np.inf
    return 1/(1+2*np.sum(weight_grid/spec))

def graph():
    phi = (1+np.sqrt(5))/2
    v = np.array([np.roll([0.,a,b*phi],i) for i in range(3)
                  for a,b in itertools.product((-1,1),repeat=2)])
    edges = [(i,j) for i,j in itertools.combinations(range(12),2)
             if np.isclose(np.linalg.norm(v[i]-v[j]),2)]
    D=np.zeros((len(edges),12))
    for n,(i,j) in enumerate(edges):
        D[n,i],D[n,j] = -1,1
    faces = [tri for tri in itertools.combinations(range(12),3)
             if all(e in edges for e in itertools.combinations(tri,2))]
    F=np.zeros((len(faces),len(edges)))
    for n,(i,j,k) in enumerate(faces):
        for e,sign in [((i,j),1),((j,k),1),((i,k),-1)]:
            F[n,edges.index(e)] = sign
    P=np.eye(len(edges))-D@np.linalg.pinv(D)
    r=P[:,0]
    chain=[]
    antipode=int(np.argmin(np.linalg.norm(v+v[0],axis=1)))
    for size in (8,16,32,64,128):
        bond=np.zeros(12,complex)
        bond[0],bond[antipode] = 1,-np.exp(2j*np.pi/size)
        chain.append([size,float(np.linalg.eigvalsh(D.T@D+np.outer(bond,bond.conj()))[0])])
    return dict(antipodal_chain_DM28c=chain,vertices=len(v), edges=len(edges), faces=len(faces),
                spectrum=np.linalg.eigvalsh(D.T@D).tolist(), edge_energy=float(r@r/2),
                nonzero_residual_edges=int(sum(abs(r)>1e-10)),
                cycle_rank=len(edges)-int(np.linalg.matrix_rank(D)),
                harmonic_rank=len(edges)-int(np.linalg.matrix_rank(D))-int(np.linalg.matrix_rank(F)),
                exact_offset_residual=float(np.linalg.norm(P@D)))

def grid_defect(L):
    z = 4*np.sin(np.pi*np.arange(L)/L)**2
    eigen = z[:,None]+z
    eigen[0,0]=np.inf
    signal = 1-np.cos(2*np.pi*np.arange(L)*(L//4)/L)
    return float(np.mean(signal[:,None]/eigen))

def sphere_u(r,b,mass):
    r=np.asarray(r)
    d=3*mass/b**3
    x=np.maximum(r,1e-12)
    ui=d*(1-(1+b)*np.exp(-b)*np.sinh(x)/x)
    ue=d*(b*np.cosh(b)-np.sinh(b))*np.exp(-x)/x
    return np.where(r<b,ui,ue)

def eig0(v,h):
    return float(eigh_tridiagonal(2/h**2+v,np.full(len(v)-1,-1/h**2),
                                  eigvals_only=True,select='i',select_range=(0,0))[0])

def spectrum30(b,mass,h,outer):
    x=np.arange(h,outer-h/2,h)
    u=sphere_u(x,b,mass)
    return eig0(1-2*u*u/(1+u*u),h)

def nonlinear30(b):
    mass,outer=30,28
    x=np.linspace(0,outer,701)
    def ode(r,y):
        a,ap,w,wp=y
        # a=r*(u-u_background), w=r*q. Dirichlet a=w=0 at both ends.
        rr=np.where(r==0,1,r)
        u=sphere_u(r,b,mass)+np.where(r==0,ap,a/rr)
        q=np.where(r==0,wp,w/rr)
        s=u*u/(1+u*u)
        sp=2*u/(1+u*u)**2
        return np.array([ap,a-r*sp*q*q,wp,(1-2*s+q*q)*w])
    def ends(left,right):
        return np.array([left[0],left[2],right[0],right[2]])
    w=x*.8*np.exp(-(x/3)**2)
    sol=solve_bvp(ode,ends,x,np.array([0*x,0*x,w,np.gradient(w,x)]),tol=2e-9,max_nodes=18000)
    if not sol.success:
        raise RuntimeError(sol.message)
    # Check the lowest eigenvalue of the coupled radial Hessian in the
    # Dirichlet variables r*delta_u,r*delta_q. Interleaved basis, lower bands.
    h=.02
    r=np.arange(h,outer-h/2,h)
    a,_,w,_=sol.sol(r)
    q=w/r
    u=sphere_u(r,b,mass)+a/r
    s=u*u/(1+u*u)
    sp=2*u/(1+u*u)**2
    spp=2*(1-3*u*u)/(1+u*u)**3
    bands=np.zeros((3,2*len(r)))
    bands[0,::2]=2/h**2+1-spp*q*q
    bands[0,1::2]=2/h**2+1-2*s+3*q*q
    bands[1,::2]=-2*sp*q
    bands[2,:-2]=-1/h**2
    low=eig_banded(bands,lower=True,eigvals_only=True,select='i',select_range=(0,0))[0]
    # Subtract the ordinary stationary energy analytically to avoid a large
    # cancellation. a and w vanish at the two boundaries by construction.
    def excess(r):
        a,ap,w,wp=sol.sol(r)
        q=w/r if r else wp
        u=sphere_u(r,b,mass)+(a/r if r else ap)
        return .5*(ap*ap+a*a+wp*wp)+(0.5-u*u/(1+u*u))*w*w+.25*w*w*q*q
    delta_e=4*np.pi*quad(excess,0,outer,points=[b],epsabs=1e-8)[0]
    return dict(radius=b,energy_minus_ordinary=float(delta_e),central_q=float(sol.y[3,0]),radial_hessian_min=float(low))

def plummer_threshold(mu):
    # Work in units of source radius R. At criticality the lowest eigenvalue is zero.
    h=.005
    r=np.arange(h,15,h)
    S=1/(1+2*r**4+(1+r*r)**5/mu**2)
    return brentq(lambda radius:eig0((1-2*S)*radius**2,h),2,10)

def slab(n,k,height,free):
    # Linear finite elements for integral (u'^2+k^2 u^2)/2 at unit boundary value.
    h=height/n
    d=1/h+k*k*h/3
    off=-1/h+k*k*h/6
    tail=d if free else np.inf
    for _ in range(n-1):
        tail=2*d-off**2/tail
    return d-off**2/tail

def run():
    controls={}
    controls['DM01_transverse_percent']={v:100*np.expm1(-.5*np.log1p(-(v/299792.458)**2))
                                         for v in (100,370,600,1000,10000)}
    controls['DM06_continuum']= [
        dict(k=k,quadrature=quad(lambda t: k**4/(k*k+t*t),0,1,epsabs=1e-16)[0],
             formula=k**3*np.arctan(1/k)) for k in (.001,.01,.1,1,10)]
    controls['DM07_chain'] = []
    for k in (.001,.01,.1,1):
        boundary=1/(1+k*k)
        for _ in range(20000):
            boundary=1/(2+k*k-boundary)
        controls['DM07_chain'].append([k,k*k*(1-boundary),-k*k*np.expm1(-2*np.arcsinh(k/2))])
    controls['DM13_stiffness_over_k2']=[
        [k]+[1/(1+channel_response(k,p)) for p in ('state','along','across')]
        for k in (.1,.01,.001,.0001)]
    controls['DM15_16_IR_coefficient']=average(lambda y:2*np.sin(y/2)**2/np.sqrt(1+4*np.sin(y/2)**2))
    controls['DM17_response']=[]
    for r in (100,150,200,500,1000,2000,10000):
        k=112.28/r
        speed=brentq(lambda s:s*s-1/(1+channel_response(k*np.sqrt(1-s*s),'across')),0,1-1e-12)
        controls['DM17_response'].append([r,speed,.00326156378*r/speed])
    controls['DM24_Plummer_Rcrit']=[plummer_threshold(m) for m in (2,5,10,np.inf)]
    controls['DM26_local_slopes']=[[k]+[hierarchy(k,d) for d in (1,2,3)] for k in (.1,.01,.001,.0001)]
    controls['DM27_contacts']=[
        [d,L,3*L**d/(2*L**2+1),contact(L,d)] for d in (2,3) for L in (9,33,129)]
    controls['DM28_opposite_defects']=[[L,grid_defect(L)] for L in (16,32,64,128,256,512)]
    controls['DM28b_icosahedron']=graph()
    controls['DM30_exterior']=[[r,float(sphere_u(r,.25,30)),float(sphere_u(r,2,30))]
                                for r in (2.1,4,6)]
    controls['DM30_eigenvalues']=[
        [b,h,outer,spectrum30(b,30,h,outer)] for b in (.25,2,3,5)
        for h,outer in ((.02,20),(.01,28),(.005,40))]
    controls['DM30_critical_masses']=[[b,brentq(lambda m:spectrum30(b,m,.01,28),15,90)]
                                      for b in (.25,2,3,5)]
    controls['DM30_nonlinear_radial']=[nonlinear30(b) for b in (2,3)]
    controls['DM31_thin_wall_time_per_radius']=beta(.25,.5)/4
    controls['bridge15_slab']=[
        dict(k=k,H=2,free=free,n=n,numeric=slab(n,k,2,free),
             exact=k*(np.tanh(2*k) if free else 1/np.tanh(2*k)))
        for k in (.2,1,3) for free in (True,False) for n in (100,400)]
    return controls

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
