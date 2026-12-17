"""SSV Experiment 34 — locality of information after reversible soliton scattering.
Standalone Python / NumPy / SciPy. No external data required.
History label: equal-energy kink/antikink pair approaching vs receding.
Integrator: Störmer–Verlet, periodic boundaries on large domain.
Observations: fixed patch energies, core-excluded radiation, noisy binary decodability.
"""
import numpy as np
import csv, math
from scipy.special import ndtr

DX=0.09
N=8192
DT=0.025
T_END=240
X=(np.arange(N)-N//2)*DX
V=0.58
X0=24.
TIMES=[0,30,55,80,110,140,170,200,240]
WINDOWS={
 'center':(-10.,10.),
 'left_inner':(-38.,-14.),
 'right_inner':(14.,38.),
 'left_middle':(-90.,-60.),
 'right_middle':(60.,90.),
 'left_outer':(-155.,-120.),
 'right_outer':(120.,155.),
}

def init(model,inward):
    gam=1/np.sqrt(1-V*V)
    l=gam*(X+X0)
    r=gam*(X-X0)
    if model=='phi4':
        field=np.tanh(l)-np.tanh(r)-1
        amp=gam*V*((1-np.tanh(l)**2)+(1-np.tanh(r)**2))
    else:
        field=4*np.arctan(np.exp(np.clip(l,-500,500)))-4*np.arctan(np.exp(np.clip(r,-500,500)))
        amp=2*gam*V*(1/np.cosh(l)+1/np.cosh(r))
    mom= (-amp if inward else amp)
    return field, mom

def deriv(field,model):
    lap=(np.roll(field,1)+np.roll(field,-1)-2*field)/(DX*DX)
    return lap-(2*field*(field*field-1) if model=='phi4' else np.sin(field))

def density(field,mom,model):
    # nearest-neighbor-gradient potential assigned to its left site; sums to exactly
    # the Hamiltonian preserved (modulo Verlet discretization errors)
    grd=np.roll(field,-1)-field
    potential=.5*(field*field-1)**2 if model=='phi4' else 1-np.cos(field)
    return .5*mom*mom+.5*(grd/DX)**2+potential

def crossings(field,model):
    ref=0 if model=='phi4' else (np.pi if field[len(field)//2]>0 else -np.pi)
    sign=(field>=ref)
    idx=np.where(sign[:-1]!=sign[1:])[0]
    xx=X[idx]+DX*(ref-field[idx])/(field[idx+1]-field[idx])
    return xx

def moment(field,mom,model):
    en=density(field,mom,model)
    zeros=crossings(field,model)
    mask=np.ones(len(X),bool)
    for z in zeros:
        mask &= np.abs(X-z)>8
    patch={name:float(np.sum(en[(X>=lo)&(X<hi)])*DX) for name,(lo,hi) in WINDOWS.items()}
    radpatch={name:float(np.sum(en[(X>=lo)&(X<hi)&mask])*DX) for name,(lo,hi) in WINDOWS.items()}
    return {
        'total_energy':float(en.sum()*DX),
        'total_coreexcluded_energy':float(en[mask].sum()*DX),
        'cores':list(zeros),
        'patch_energy':patch,
        'patch_radiation':radpatch,
        'center_field':float(field[len(field)//2]),
    }

def run(model,inward):
    field,mom=init(model,inward)
    snap={}
    ostep={round(t/DT):t for t in TIMES}
    snapshots=[]
    for it in range(round(T_END/DT)+1):
        if it in ostep:
            t=ostep[it]
            d=moment(field,mom,model)
            d.update(t=t,model=model,history='collision' if inward else 'separating')
            snapshots.append(d)
            snap[t]=(field.copy(),mom.copy())
        if it==round(T_END/DT):break
        accel=deriv(field,model)
        mom+=.5*DT*accel
        field+=DT*mom
        mom+=.5*DT*deriv(field,model)
    return snapshots,snap

def binary_entropy(p):
    if p<1e-15 or p>1-1e-15:return 0
    return -p*math.log2(p)-(1-p)*math.log2(1-p)

def hard_decision_MI(d,sigma):
    # Equal prior histories, scalar additive N(0,sigma²) sensor noise, optimal
    # midpoint classifier. Hard decision information is a lower bound on
    # full analog mutual information. Never report as intrinsic system entropy.
    pe=ndtr(-abs(d)/(2*sigma))
    return float(1-binary_entropy(float(pe))),float(pe)

def main():
    out=[]; states={}
    for model in ['phi4','sine_gordon']:
        for inward in [True,False]:
            print('Running',model,'collision' if inward else 'separating',flush=True)
            rec,snap=run(model,inward)
            out.extend(rec);states[(model,'collision' if inward else 'separating')]=snap
            print('start/end energy',rec[0]['total_energy'],rec[-1]['total_energy'],
                  'max energy drift',max(abs(row['total_energy']-rec[0]['total_energy']) for row in rec),flush=True)
            for row in rec:
                print(' t',row['t'],'cores',np.round(row['cores'],2),'radiation',row['total_coreexcluded_energy'], 'inner',row['patch_radiation']['left_inner'],flush=True)
    fields=['model','history','t','total_energy','total_coreexcluded_energy','core_left','core_right','center_field']
    for kind in ['patch_energy','patch_radiation']:
        fields.extend(f'{kind}_{r}' for r in WINDOWS)
    with open('./SSV_Experiment_34_measurements.csv','w',newline='') as fp:
        writer=csv.DictWriter(fp,fieldnames=fields);writer.writeheader()
        for s in out:
            row={k:s[k] for k in ['model','history','t','total_energy','total_coreexcluded_energy','center_field']}
            row['core_left']=s['cores'][0] if len(s['cores'])>0 else ''
            row['core_right']=s['cores'][1] if len(s['cores'])>1 else ''
            for kind in ['patch_energy','patch_radiation']:
                for reg in WINDOWS:
                    row[f'{kind}_{reg}']=s[kind][reg]
            writer.writerow(row)
    m={(o['model'],o['history'],o['t']):o for o in out}
    print('\nMeasured distinguishability: phi4 vs outward equal-energy control')
    noise=.01
    for t in TIMES:
        c=m[('phi4','collision',t)]
        a=m[('phi4','separating',t)]
        print('TIME',t,'cores',np.round(c['cores'],2))
        for reg in WINDOWS:
            d=c['patch_radiation'][reg]-a['patch_radiation'][reg]
            mi,pe=hard_decision_MI(d,noise)
            print(reg, 'dE=',round(d,7),'MI_noisy_hard=',round(mi,5))
    # local physical state full vector differences inside patches, as relative L2 norm
    print('\nL2 field distinguishability at fixed late times')
    for t in [140,200,240]:
        f1,p1=states[('phi4','collision')][t]
        f0,p0=states[('phi4','separating')][t]
        print('t',t)
        for reg,(l,h) in WINDOWS.items():
            r=(X>=l)&(X<h)
            d=np.sqrt(DX*(np.sum((f1[r]-f0[r])**2)+np.sum((p1[r]-p0[r])**2)))
            print(reg, round(float(d),7))
    print('DONE')
if __name__=='__main__': main()
