import numpy as np
from itertools import permutations,combinations
from scipy.sparse import coo_matrix, csr_matrix
from scipy.sparse.linalg import cg, eigsh
from scipy.optimize import minimize
import json

import os
N=int(os.environ.get('SSV_N','5'))
v_id=lambda a,b,c: ((a%N)*N+(b%N))*N+(c%N)
tets=[]; tet_local_coords=[]
for a in range(N):
 for b in range(N):
  for c in range(N):
   for perm in permutations(range(3)):
    p=np.array([a,b,c],dtype=int)
    vs=[tuple(p)]
    for ax in perm:
     p=p.copy(); p[ax]+=1; vs.append(tuple(p))
    tets.append([v_id(*v) for v in vs]); tet_local_coords.append(np.array(vs,float))
tets=np.array(tets)
edge_map={}; edges=[]; rests=[]; tetedges=[]
locpairs=list(combinations(range(4),2))
for verts,co in zip(tets,tet_local_coords):
 row=[]
 for a,b in locpairs:
  v1,v2=sorted([int(verts[a]),int(verts[b])]); key=(v1,v2)
  rr=np.linalg.norm(co[a]-co[b]);
  if key not in edge_map:
   edge_map[key]=len(edges);edges.append(key);rests.append(rr)
  elif abs(rests[edge_map[key]]-rr)>1e-8: raise ValueError(('bad reference edge',key,rr,rests[edge_map[key]]))
  row.append(edge_map[key])
 tetedges.append(row)
edges=np.array(edges); rests=np.array(rests); tetedges=np.array(tetedges)
NV=N**3;NE=len(edges);NT=len(tets)
# sparse combinatorial positive semidefinite stiffness between all edge pairs sharing a tetrahedron
rows=[];cols=[];values=[]
for eids in tetedges:
 for i,j in combinations(eids,2):
  rows.extend([i,i,j,j]);cols.extend([i,j,i,j]);values.extend([1,-1,-1,1])
L=coo_matrix((values,(rows,cols)),shape=(NE,NE)).tocsr()
# W: vertex star vs edges of tetrahedra touching vertex, excluding edges directly attached to that vertex.
wrow=[];wcol=[];wval=[]
for i in range(NV):
 star_tets=np.flatnonzero(np.any(tets==i,axis=1))
 eids=set(tetedges[star_tets,:].ravel());
 inc=[e for e in eids if i in edges[e]];
 opp=[e for e in eids if i not in edges[e]]
 for e in inc:
  wrow.append(i);wcol.append(e);wval.append(1.0/len(inc))
 for e in opp:
  wrow.append(i);wcol.append(e);wval.append(-1.0/len(opp))
W=coo_matrix((wval,(wrow,wcol)),shape=(NV,NE)).tocsr()
assert np.linalg.norm(W@np.ones(NE),np.inf)<1e-12
# Static geometry minimization in conserved zero-mean sector: use augmented constrained cg operator on mean-zero subspace.
from scipy.sparse.linalg import LinearOperator
rhs_norm=1/np.sqrt(NE)
LA=LinearOperator((NE,NE),matvec=lambda a:L@a+np.mean(a)*np.ones(NE),dtype=float)

def xfromphi(phi,g=0.7):
 rhs=g*(W.T@phi)
 x,info=cg(LA,rhs,rtol=3e-12,maxiter=2000)
 if info: print('CG convergence warning',info)
 x-=x.mean()
 return x

# Local matter double well supports metastable states near 0 and near 1.
J=.002;g=.7; a=1.0
# Graph adjacency use triangulation's edges, but count edges once each
vi=edges[:,0];vj=edges[:,1]
center=v_id(N//2,N//2,N//2)
init=np.zeros(NV);init[center]=1

def phi_objective(phi):
 x=xfromphi(phi,g)
 double=a*np.sum(phi**2*(1-phi)**2)
 coupling=J/2*np.sum((phi[vi]-phi[vj])**2)
 egeom=0.5*x@(L@x)
 emix=-g*phi@(W@x)
 ener=double+coupling+egeom+emix
 grad=2*a*phi*(1-phi)*(1-2*phi)
 np.add.at(grad,vi,J*(phi[vi]-phi[vj]));np.add.at(grad,vj,-J*(phi[vi]-phi[vj]))
 grad-=g*(W@x)
 return float(ener),grad
res=minimize(phi_objective,init,jac=True,method='L-BFGS-B',options={'gtol':1e-10,'ftol':1e-13,'maxiter':2000})
phi=res.x;x=xfromphi(phi,g)
# centroid lengths per edge shape curvature
def curvatures(x):
 ll=rests*np.exp(x)
 tle=ll[tetedges]
 # reconstruct coordinates for each tetra v0,v1,v2,v3 using 6 lengths 01 02 03 12 13 23
 d01,d02,d03,d12,d13,d23=[tle[:,i] for i in range(6)]
 x2=(d01*d01+d02*d02-d12*d12)/(2*d01)
 y2sq=d02*d02-x2*x2
 if np.any(y2sq<=0): return None,None,None
 y2=np.sqrt(y2sq)
 x3=(d01*d01+d03*d03-d13*d13)/(2*d01)
 y3=(d02*d02+d03*d03-d23*d23-2*x2*x3)/(2*y2)
 z3sq=d03*d03-x3*x3-y3*y3
 if np.any(z3sq<=0): return None,None,None
 z3=np.sqrt(z3sq)
 xyz=np.zeros((NT,4,3))
 xyz[:,1,0]=d01
 xyz[:,2,0]=x2;xyz[:,2,1]=y2
 xyz[:,3,0]=x3;xyz[:,3,1]=y3;xyz[:,3,2]=z3
 alltheta=np.zeros((NT,6))
 for k,(i,j) in enumerate(locpairs):
  rest=[a for a in range(4) if a!=i and a!=j]; m,n=rest
  d=xyz[:,j,:]-xyz[:,i,:]; dsq=np.sum(d*d,axis=1)
  va=xyz[:,m,:]-xyz[:,i,:];vb=xyz[:,n,:]-xyz[:,i,:]
  qa=va-d*(np.sum(va*d,axis=1)/dsq)[:,None]
  qb=vb-d*(np.sum(vb*d,axis=1)/dsq)[:,None]
  norm=np.linalg.norm(qa,axis=1)*np.linalg.norm(qb,axis=1)
  co=np.clip(np.sum(qa*qb,axis=1)/norm,-1,1)
  alltheta[:,k]=np.arccos(co)
 total=np.zeros(NE)
 np.add.at(total,tetedges.ravel(),alltheta.ravel())
 return 2*np.pi-total, np.min(z3),ll

def shell_stats(vec):
 mid=(np.array(np.unravel_index(edges[:,0],(N,N,N))).T+ np.array(np.unravel_index(edges[:,1],(N,N,N))).T)/2
 # better periodic torus distance from center edge midpoint: endpoints minimum-image vectors, average
 coords=np.array(np.unravel_index(np.arange(NV),(N,N,N))).T
 offset=(coords-center_coords+N/2)%N-N/2
 r=np.linalg.norm((offset[edges[:,0]]+offset[edges[:,1]])/2,axis=1)
 bins=[0,1,2,3,4,5]
 return [(j, int(np.sum((r>=j)&(r<j+1))),float(np.mean(np.abs(vec[(r>=j)&(r<j+1)]))) if np.any((r>=j)&(r<j+1)) else None) for j in bins]
center_coords=np.array(np.unravel_index(center,(N,N,N)))
d0,zz0,ll0=curvatures(np.zeros(NE));d1,zz1,ll=curvatures(x)
# Hessian matter effective with x minimized, test random Rayleigh and smallest eig via operator
onsite=2*a*(1-6*phi+6*phi**2)
# grad of phi neighbor J graph Laplacian
rv=np.concatenate([vi,vi,vj,vj]); cv=np.concatenate([vi,vj,vi,vj]); vv=np.concatenate([np.full(NE,J),np.full(NE,-J),np.full(NE,-J),np.full(NE,J)])
Lv=coo_matrix((vv,(rv,cv)),shape=(NV,NV)).tocsr()
Hv=LinearOperator((NV,NV),matvec=lambda z: onsite*z+Lv@z-g*(W@xfromphi(z,g)),dtype=float)
low=eigsh(Hv,k=5,which='SA',tol=1e-7,return_eigenvectors=False)
# uniform zero mode unbounded if source coupling g*phi * (just x near center) instead of contrasts, show conservation theorem.
# Edge forces from coupling
forces=g*(W.T@phi)
print('mesh',N,'vertices',NV,'edges',NE,'tets',NT,'center',center,'degree',len(np.flatnonzero((vi==center)|(vj==center))))
print('minimizer',res.success,res.message,'iterations',res.nit,'gradient norm',np.linalg.norm(phi_objective(phi)[1]),'energy',phi_objective(phi)[0])
print('phi center',phi[center],'phi min max off center',np.min(np.delete(phi,center)),np.max(np.delete(phi,center)))
print('x min max',x.min(),x.max(),'x rms',np.sqrt(np.mean(x*x)),'sum x',np.sum(x),'source force sum',sum(forces))
print('deficits flat max',np.max(abs(d0)),'deficits self max',np.max(abs(d1)),'rms',np.sqrt(np.mean(d1*d1)), 'minmax',d1.min(),d1.max(),'tetra min z',zz1)
print('low effective matter Hessian eigenvalues',low)
print('shell x',shell_stats(x));print('shell curvature',shell_stats(d1))
# const full energies and neutral response - check positive energy matter
ener,gg=phi_objective(phi)
geom=.5*x@(L@x); emix=-g*phi@(W@x)
double=a*np.sum(phi**2*(1-phi)**2)
mhop=J/2*np.sum((phi[vi]-phi[vj])**2)
print('energy components',double,mhop,geom,emix,ener)
# A test two independent sources on different vertices, compare if curvature additive at small amplitudes (not needed)
# local purely tensile stress perturb no profile injection from J; zero mode d_x=0
# write results
out=dict(N=N,NV=NV,NE=NE,NT=NT,center=int(center),optimization_ok=bool(res.success),optim_iterations=int(res.nit),matter_central=float(phi[center]),matter_offpeak=float(np.max(np.delete(phi,center))),matter_hessian_low=list(map(float,low)),relation_log_min=float(np.min(x)),relation_log_max=float(np.max(x)),flat_max_deficit=float(np.max(abs(d0))),source_max_deficit=float(np.max(abs(d1))),source_rms_deficit=float(np.sqrt(np.mean(d1*d1))),source_min_deficit=float(np.min(d1)),source_pos_deficit=float(np.max(d1)),force_sum=float(np.sum(forces)),energy=float(ener),energy_terms={'doublewell':float(double),'matter_spatial':float(mhop),'geom':float(geom),'interaction':float(emix)},edge_shells=shell_stats(x),deficit_shells=shell_stats(d1))
with open(f'ssv_exp32_results_N{N}.json','w') as f:json.dump(out,f,indent=2)
if os.environ.get('STATIC_ONLY')=='1':
    raise SystemExit(0)

def fullenergy(ph,xx,px,pp):
    double=a*np.sum(ph**2*(1-ph)**2)
    mhop=J/2*np.sum((ph[vi]-ph[vj])**2)
    return float(double + mhop+0.5*xx@(L@xx)-g*ph@(W@xx)+0.5*np.sum(px**2)+0.5*np.sum(pp**2))

def grads(ph,xx):
    gradp=2*a*ph*(1-ph)*(1-2*ph)
    z=J*(ph[vi]-ph[vj]); np.add.at(gradp,vi,z);np.add.at(gradp,vj,-z)
    gradp-=g*(W@xx)
    gradx=L@xx-g*(W.T@ph)
    return gradp,gradx

def vv(ph,xx,pr,pp,dt,steps,report=False):
    energy0=fullenergy(ph,xx,pr,pp)
    energy_err=0; rec=[];gp,gx=grads(ph,xx)
    for step in range(steps):
      pr=pr-0.5*dt*gp;pp=pp-0.5*dt*gx
      ph=ph+dt*pr;xx=xx+dt*pp
      gp,gx=grads(ph,xx)
      pr=pr-0.5*dt*gp;pp=pp-0.5*dt*gx
      if step%max(1,round(1/dt))==0 or step==steps-1:
        ene=fullenergy(ph,xx,pr,pp)
        energy_err=max(energy_err,abs(ene-energy0))
        if report:
          rec.append((round(dt*(step+1),4),ene,ph[center],np.max(abs(xx)),np.sqrt(np.mean(xx*xx))))
    return ph,xx,pr,pp,energy_err,rec

DT=.002;T=12.;steps=round(T/DT)
ph0=init.copy();xx0=np.zeros(NE);pr0=np.zeros(NV);pp0=np.zeros(NE)
init_energy=fullenergy(ph0,xx0,pr0,pp0)
dyn=vv(ph0.copy(),xx0.copy(),pr0.copy(),pp0.copy(),DT,steps,report=True)
dyn2=vv(ph0.copy(),xx0.copy(),pr0.copy(),pp0.copy(),DT/2,steps*2,report=False)
ph12,xx12,pr12,pp12,enerr,rec=dyn
rev=vv(ph12.copy(),xx12.copy(),-pr12.copy(),-pp12.copy(),DT,steps)
ddyn,zzdyn,lldyn=curvatures(xx12)
print('Dynamics initial E',init_energy,'max drift dt',DT,enerr,'half dt',dyn2[4], 'center phi end',ph12[center], 'max curv after 12',np.max(abs(ddyn)))
print('dynamics samples',rec[::2])
print('REV reconstruction phi',np.max(abs(rev[0]-ph0)),'x',np.max(abs(rev[1]-xx0)),'p minus',np.max(abs(rev[2]-(-pr0))))
print('time comparison at T',np.max(abs(ph12-dyn2[0])),np.max(abs(xx12-dyn2[1])))
out.update(dict(dynamics={"initial_energy":float(init_energy),"end_energy":float(fullenergy(ph12,xx12,pr12,pp12)),"energy_drift_dt":float(enerr),"energy_drift_half_dt":float(dyn2[4]),"reversal_max_phi_error":float(np.max(abs(rev[0]-ph0))),"reversal_max_x_error":float(np.max(abs(rev[1]-xx0))),"max_curvature_T12":float(np.max(abs(ddyn))),"center_phi_T12":float(ph12[center]),"samples":rec[::2]}))
with open(f'ssv_exp32_results_N{N}.json','w') as f:json.dump(out,f,indent=2)
