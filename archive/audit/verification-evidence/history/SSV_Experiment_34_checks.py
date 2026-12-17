import numpy as np, sys, csv, math
sys.path.insert(0,'.')
import SSV_Experiment_34 as e
from scipy.special import ndtr
from math import log2

rows=list(csv.DictReader(open('./SSV_Experiment_34_measurements.csv')))
R={(r['model'],r['history'],float(r['t'])):r for r in rows}
print('History distinction at selected times')
for tm,patch in [(80,'center'),(140,'left_middle'),(140,'right_middle'),(240,'center'),(240,'left_outer'),(240,'right_outer')]:
 a=R['phi4','collision',tm];b=R['phi4','separating',tm]
 d=float(a['patch_radiation_'+patch])-float(b['patch_radiation_'+patch])
 print(tm,patch, 'signal',d, 'MI(sigma=.01)',e.hard_decision_MI(d,.01))
# independent sensor noise, correlated physically but independent conditional on H
for tm,left,right in [(140,'left_middle','right_middle'),(240,'left_outer','right_outer')]:
 a=R['phi4','collision',tm];b=R['phi4','separating',tm]
 d1=float(a['patch_radiation_'+left])-float(b['patch_radiation_'+left])
 d2=float(a['patch_radiation_'+right])-float(b['patch_radiation_'+right])
 print('pair',tm,'d1d2',d1,d2,'MI sigma0.01',e.hard_decision_MI(math.hypot(d1,d2),.01),'MI sigma0.003',e.hard_decision_MI(math.hypot(d1,d2),.003))
# verify dynamics timestep only (also requires recalculating scattering not a rescaled copy)
base=float(R['phi4','collision',240]['total_coreexcluded_energy']);e0=float(R['phi4','collision',0]['total_energy'])
print('BASE radiation',base)
e.DT=.0125
e.TIMES=[0,80,140,240]
c,_=e.run('phi4',True)
print('DT convergence',[(j['t'],j['total_coreexcluded_energy'],j['total_energy']) for j in c])
print('dt half radiation abs diff',c[-1]['total_coreexcluded_energy']-base,'rel %',100*(c[-1]['total_coreexcluded_energy']-base)/base)
print('fine max energy drift',max(abs(row['total_energy']-c[0]['total_energy']) for row in c),'rel',max(abs(row['total_energy']-c[0]['total_energy']) for row in c)/c[0]['total_energy'])
# spatial refinement
oldDX,oldN,oldX,oldDT=e.DX,e.N,e.X,e.DT
e.DX=.06
e.N=12288
e.X=(np.arange(e.N)-e.N//2)*e.DX
e.DT=.015
c2,_=e.run('phi4',True)
print('DX refine',[(j['t'],j['total_coreexcluded_energy'],j['total_energy']) for j in c2])
print('delta radiation',c2[-1]['total_coreexcluded_energy']-base)
print('max energy drift fine',max(abs(row['total_energy']-c2[0]['total_energy']) for row in c2))
