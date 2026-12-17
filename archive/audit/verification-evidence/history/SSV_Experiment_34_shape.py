import numpy as np, sys, math
sys.path.insert(0,'.')
import SSV_Experiment_34 as m
from scipy.optimize import minimize_scalar
from scipy.signal import periodogram
m.TIMES=[0,80,100,120]+list(range(140,241))
profiles={}
for collision in [True,False]:
 records,snaps=m.run('phi4',collision)
 profile=[]
 for tt in range(140,241):
  f,p=snaps[tt]
  idx=[d for d in records if d['t']==tt][0]
  center=idx['cores'][0]
  outV=.4743 if collision else .5794
  gam=1/np.sqrt(1-outV*outV)
  xi=gam*(m.X-center)
  mask=np.abs(m.X-center)<8
  eta=np.sinh(np.clip(xi[mask],-20,20))/np.cosh(np.clip(xi[mask],-20,20))**2
  residual=f[mask]-np.tanh(xi[mask])
  projection=np.sum(residual*eta)/np.sum(eta*eta)
  profile.append((tt,projection))
 profiles['collision' if collision else 'separating']=profile
 print('run', collision,'std',np.std([x for _,x in profile]),'mean',np.mean([x for _,x in profile]),'minmax',min(x for _,x in profile),max(x for _,x in profile))
 t=np.array([tt for tt,_ in profile]);y=np.array([x for _,x in profile]);
 # brute LS sinusoid projection with unknown offset and sin cos coeffs; frequency range [1, 2]
 freqs=np.linspace(1,2,1001)
 best=None
 for w in freqs:
  mat=np.column_stack((np.sin(w*t),np.cos(w*t),np.ones(len(t))))
  bet=np.linalg.lstsq(mat,y,rcond=None)[0]
  err=np.sum((y-mat@bet)**2)
  if best is None or err<best[0]:best=(err,w,np.hypot(*bet[:2]))
 print('freq amp',best,'predicted',np.sqrt(3)*np.sqrt(1-outV*outV))
with open('./SSV_Experiment_34_shape_trace.csv','w') as f:
 f.write('s,shape_collision,shape_noncollision\n')
 for (tt,a),(tt2,b) in zip(profiles['collision'],profiles['separating']):f.write(f'{tt},{a},{b}\n')
