"""Check continued motion with all controls switched off. Verify endpoint and energy claims."""
from steering import *
def test(T):
    lab=Lab(96,3.,T,.0125)
    data=list(csv.DictReader(open(ROOT/'summary.csv')))
    coeff={r['mode']:np.array([float(r['coef_t']),float(r['coef_n'])]) for r in data if r['label']=='fine' and int(r['T'])==T}
    result=[]
    ref=None
    for mode in ('direct','matched','dipole'):
        a,vec,z=lab.run(mode,coeff[mode],ref=ref,record=True,tail=20.)
        if mode=='direct':
            ref=lab.interpolate(vec);base=a
        coast=a[lab.n:];heading=np.degrees(np.arctan2(coast[:,4],coast[:,3]))
        speeds=np.linalg.norm(coast[:,3:5],axis=1)
        assert abs(heading[0]-30)<1e-6 and abs(speeds[0]-.12)<1e-9
        err=np.max(np.abs(coast[:,9]-coast[0,9]))
        perr=np.max(np.linalg.norm(coast[:,10:12]-coast[0,10:12],axis=1))
        assert err<1e-9 and perr<1e-9
        if mode=='matched':assert np.max(abs(a[:,3:5]-base[:,3:5]))<1e-8
        result.append(dict(T=T,mode=mode,end_deg=heading[-1],min_deg=min(heading),max_deg=max(heading),min_speed=min(speeds),max_speed=max(speeds),free_energy_drift=err,free_momentum_drift=perr))
        np.savetxt(ROOT/f'coast_{mode}_T{T}.csv',coast[::8],delimiter=',',header=COLS,fmt='%.13g',comments='')
    return result
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as p:
        rows=[r for group in p.map(test,(5,10,20)) for r in group]
    with open(ROOT/'coast.csv','w',newline='') as out:
        z=csv.DictWriter(out,fieldnames=rows[0].keys());z.writeheader();z.writerows(rows)
    print((ROOT/'coast.csv').read_text())
