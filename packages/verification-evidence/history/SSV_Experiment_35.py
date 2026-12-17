"""SSV Experiment 35 — partial historical access vs redundant and joint correlations.

PART A reanalyses independent outward radiation from Experiment 34, using its
actual fixed-window energy measurements. Equal-energy history labels: kink-antikink
collision vs initially separating. Only detector access is masked; the physical
field is not erased. Noise is a sensor assumption, not intrinsic field entropy.

PART B is an EXACT continuum wave-equation control, independently sampled on a
spatial grid. No artificial error-correcting circuit or memory register. The two
outward waves are obtained from physical initial displacement/momentum profiles.
A random unobserved global polarity makes a relative-phase history label readable
only jointly, although the complete wave field retains it exactly.
"""
import csv, math, json, itertools
from pathlib import Path
import numpy as np
from scipy.special import ndtr

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'SSV_Experiment_34_measurements.csv'

def bh(p):
    if p<=0 or p>=1:return 0.
    return -p*math.log2(p)-(1-p)*math.log2(1-p)

def classifier_information(delta, sigma):
    # Perfectly known means, conditional Gaussian observations with equal std,
    # equally likely histories, independent noise across distinct windows.
    delta=np.atleast_1d(np.asarray(delta,float))
    d=float(np.linalg.norm(delta))
    err=float(ndtr(-d/(2*sigma)))
    return {'P_error':err,'decision_information_bits':1-bh(err),'signal_norm':d}

def radiation_recovery(sigma=0.003):
    with SOURCE.open(newline='') as f:
        data={(r['model'],r['history'],int(float(r['t']))):r for r in csv.DictReader(f)}
    windows=('center','left_inner','right_inner','left_middle',
             'right_middle','left_outer','right_outer')
    series=[]
    for t in (80,140,170,200,240):
        col=data['phi4','collision',t];sep=data['phi4','separating',t]
        diffs={w:float(col['patch_radiation_'+w])-float(sep['patch_radiation_'+w]) for w in windows}
        cases={
            'center_only':['center'],
            'left_outer_only':['left_outer'],
            'right_outer_only':['right_outer'],
            'both_outer':['left_outer','right_outer'],
            'center_plus_both_outer':['center','left_outer','right_outer'],
            'no_observation':[],
            'all_seven':list(windows),
        }
        subset_statistics=[]
        for m in range(1,len(windows)+1):
            information=np.array([
                classifier_information([diffs[w] for w in subset],sigma)['decision_information_bits']
                for subset in itertools.combinations(windows,m)])
            subset_statistics.append({'number_of_regions':m,
                 'mean_information_bits':float(information.mean()),
                 'minimum_bits':float(information.min()),
                 'maximum_bits':float(information.max()),
                 'fraction_above_0_75_bits':float(np.mean(information>=0.75))})
        entry={'time':t,'delta_energy_by_region':diffs,
             'views':{name:classifier_information([diffs[w] for w in regions],sigma)
                      for name,regions in cases.items()},
             'random_subset_statistics':subset_statistics} 
        series.append(entry)
    return {'noise_sigma':sigma,'measurements':series}

def f_profile(z,w=4.):
    z=np.asarray(z)
    out=np.zeros_like(z,dtype=float)
    idx=np.abs(z)<w
    u=np.pi*z[idx]/(2*w)
    out[idx]=np.cos(u)**4
    return out

def f_prime(z,w=4.):
    z=np.asarray(z)
    out=np.zeros_like(z,dtype=float)
    idx=np.abs(z)<w
    u=np.pi*z[idx]/(2*w)
    out[idx]=-(2*np.pi/w)*np.cos(u)**3*np.sin(u)
    return out

def wave_control(T=65,dx=.1):
    # Exact d'Alembert solution on R, supported strictly in two moving pulses.
    x=np.arange(-110.,110.+dx/2,dx)
    fL=f_profile(x+T)
    fR=f_profile(x-T)
    dfL=f_prime(x+T)
    dfR=f_prime(x-T)
    results={}
    for H in (-1,1):
        # global polarity G=+1 here; observational ensemble samples G +/-.
        u=fL+H*fR
        pt=dfL-H*dfR
        px=dfL+H*dfR
        energy=.5*np.sum(pt**2+px**2)*dx
        left= x<0;right=x>0
        leftamp=float(np.dot(u[left],fL[left])/np.dot(fL[left],fL[left]))
        rightamp=float(np.dot(u[right],fR[right])/np.dot(fR[right],fR[right]))
        results[str(H)]={'total_energy':float(energy),
                         'energy_left':float(.5*np.sum((pt[left]**2+px[left]**2))*dx),
                         'energy_right':float(.5*np.sum((pt[right]**2+px[right]**2))*dx),
                         'left_signed_amplitude':leftamp,
                         'right_signed_amplitude':rightamp,
                         'middle_max_abs':float(np.max(abs(u[np.abs(x)<(T-4.1)])))}
    # history H +/- ; global sign G +/- equally likely; observations L=G+noise,
    # R=G H +noise. Each marginal depends on G but not H and I(H;L)=I(H;R)=0.
    # Joint parity decoder H_hat=sign(L*R). For N(0,sigma^2) independent noises
    # and amplitude 1, each sign flips with p=Phi(-1/sigma), parity error 2p(1-p).
    decoders={}
    for sigma in (0.25,0.35,0.5,1.0):
        p=float(ndtr(-1/sigma))
        pe=2*p*(1-p)
        decoders[str(sigma)]={'single_region_information_bits':0.0,
             'combined_sign_parity_error':float(pe),
             'combined_sign_decision_info_bits':float(1-bh(pe)),
             'after_losing_either_region_bits':0.0}
    # For the same two outgoing pulses, define a DIFFERENT label M=G, H=+1;
    # each observer can read M. The energy is unchanged; it is the information
    # being queried, not energy, that determines redundancy.
    redundant={}
    for sigma in (0.25,0.35,0.5,1.0):
        p=float(ndtr(-1/sigma))
        redundant[str(sigma)]={'single_region_decision_info_bits':1-bh(p),
                  'both_regions_decision_info_bits':1-bh(float(ndtr(-math.sqrt(2)/sigma))),
                  'one_region_lost_decision_info_bits':1-bh(p)}
    rng=np.random.default_rng(35035)
    trials=1000000
    history=rng.choice(np.array([-1,1]),size=trials)
    polarity=rng.choice(np.array([-1,1]),size=trials)
    sigma=.35
    yleft=polarity+rng.normal(scale=sigma,size=trials)
    yright=polarity*history+rng.normal(scale=sigma,size=trials)
    recovered=np.where(yleft*yright>=0,1,-1)
    mc_error=float(np.mean(recovered!=history))
    mc={'trials':trials,'sigma':sigma,'empirical_joint_error':mc_error,
        'analytic_joint_error':decoders[str(sigma)]['combined_sign_parity_error']}
    return {'fixed_time':T,'sample_dx':dx,'histories':results,
            'joint_relative_phase_history':decoders,
            'redundant_global_polarity_history':redundant,
            'monte_carlo':mc} 

def main():
    result={'recovery_phi4':radiation_recovery(),
            'wave_correlation_control':wave_control()}
    dest=ROOT/'SSV_Experiment_35_results.json'
    dest.write_text(json.dumps(result,indent=2))
    print('PART A: phi4 radiation, sigma=0.003')
    for r in result['recovery_phi4']['measurements']:
        print(r['time'],{k:round(v['decision_information_bits'],6)
             for k,v in r['views'].items()})
    print('\nPART B: wave correlation, H parity, global polarity hidden')
    for k,v in result['wave_correlation_control']['histories'].items():
        print('H',k, {t:round(x,9) for t,x in v.items()})
    for sigma,v in result['wave_correlation_control']['joint_relative_phase_history'].items():
        print('noise',sigma,'joint only bits',round(v['combined_sign_decision_info_bits'],9),'error',round(v['combined_sign_parity_error'],9))
    print('REDUNDANT label G')
    for sigma,v in result['wave_correlation_control']['redundant_global_polarity_history'].items():
        print('noise',sigma, {key:round(val,9) for key,val in v.items()})
    print('MC',result['wave_correlation_control']['monte_carlo'])
    print('SUBSETS at t=240',result['recovery_phi4']['measurements'][-1]['random_subset_statistics'])
    print('JSON',dest)

if __name__=='__main__':main()
