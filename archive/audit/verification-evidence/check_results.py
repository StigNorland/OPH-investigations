"""Compare primary claims against the saved outputs. python check_results.py"""
from pathlib import Path
import json
import numpy as np

root = Path(__file__).resolve().parent
def load(name):
    return json.loads((root/name).read_text())

def match(actual, target, absolute):
    np.testing.assert_allclose(actual, target, rtol=0, atol=absolute)

rows = load('independent/dm32_results.json')
nine = {tuple(row['defects']):row for row in rows if row['cells']==9}
for sites, energy, first, rank in [
        ((0,),.415400,.0000231148,6), ((0,2),.830799,.0000181306,9),
        ((0,1),.820964,.00000240998,9), ((0,1,2),1.226472,2.65e-12,12),
        ((0,2,4),1.246199,.0000128948,12)]:
    r=nine[sites]
    match(r['energy'],energy,.5e-6)
    match(r['smallest_after_symmetry_projection'],first,first*.002)
    assert r['symmetry_rank']==rank
for row in rows:
    if 'projected_gradient' in row:
        assert row['projected_gradient']<1e-12 and row['negative_below_minus_1e_13']==0
        assert row['symmetry_residual']<2e-14 and row['max_directional_curvature_error']<1e-7
match(nine[0,2]['energy']-nine[0,1]['energy'],.00983486,5e-9)
controls=load('independent/control_results.json')
match(np.array(controls['DM13_stiffness_over_k2'])[:,1:],
      [[.237468,.699080,.161997],[.030183,.691785,.018958],[.003103,.691063,.001929],[.000311,.690991,.000193]],5.1e-7)
match(controls['DM15_16_IR_coefficient'],.5174861450,1e-10)
match(np.array(controls['DM26_local_slopes'])[:,1:],
      [[2.9575,2.2784,2.0706],[2.9956,2.1702,2.0072],[2.9996,2.1223,2.0007],[2.9999,2.0954,2.0001]],5.1e-5)
match(np.array(controls['DM27_contacts'])[:,3],[.4124,.3075,.2427,.6197,.6023,.5977],.000051)
match(np.array(controls['DM28_opposite_defects'])[:,1],[.46090,.57197,.68245,.79280,.90313,1.01345],.0000051)
match(controls['DM28b_icosahedron']['edge_energy'],19/60,2e-14)
match(controls['DM24_Plummer_Rcrit'],[7.148,3.857,3.410,3.250],.001)
match([s[3] for s in controls['DM30_eigenvalues'] if s[1]==.005],[.03936,-.07237,-.01947,.70667],2e-5)
match([s['central_q'] for s in controls['DM30_nonlinear_radial']],[.4263,.2264],.00005)
assert all(s['radial_hessian_min']>0 and s['energy_minus_ordinary']<0 for s in controls['DM30_nonlinear_radial'])
match(controls['DM31_thin_wall_time_per_radius'],1.311,.0001)
for s in controls['bridge15_slab']:
    if s['n']==400:
        match(s['numeric']/s['exact'],1,2e-5)
stages=load('smf-158/independent-checks.json')['stages']
assert len(stages)==32 and sum(len(r['checks']) for r in stages)==184
assert [r['stage'] for r in stages if r['status']!='PASS']==['SCREEN-18']
assert sum(not c['passed'] for r in stages for c in r['checks'])==2
for n in (5,7,9):
    match(load(f'screen32/ssv_exp32_results_N{n}.json')['source_max_deficit'],.015892,.5e-6)
assert 'R_late_mean=1.312784' in (root/'history/H30.log').read_text()
assert '0.31762483' in (root/'history/H36.log').read_text()
assert 'ALL_ASSERTIONS_PASSED' in (root/'history/H39.log').read_text()
print('Primary recorded comparisons agree, including the two expected SCREEN-18 mismatches.')
