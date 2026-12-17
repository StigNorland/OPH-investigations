"""SSV Experiment 37: local erasure, outward records, and causal non-retraction.

The exact discrete swap/routing experiment is closed and norm/energy conserving
under the stated degenerate carrier model. The wave boundary-drive control is
externally driven, so its outgoing wave energy is supplied by the driver.
"""
import csv
import math
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent
C, WIDTH, DELAY = 1.0, 2.0, 12.0


def swap(local, carrier):
    # Reversible, energy-conserving scattering on energy-degenerate polarizations.
    return carrier, local


def pulse(retarded):
    x = np.asarray(retarded, dtype=float)
    y = np.zeros_like(x)
    mask = (x > 0) & (x < WIDTH)
    y[mask] = np.sin(np.pi*x[mask] / WIDTH)**4
    return y


def dpulse(retarded):
    x = np.asarray(retarded, dtype=float)
    y = np.zeros_like(x)
    mask = (x > 0) & (x < WIDTH)
    theta = np.pi*x[mask]/WIDTH
    y[mask] = (4*np.pi/WIDTH)*np.sin(theta)**3*np.cos(theta)
    return y


def field_and_energy(x,t):
    # The driven right-moving continuum wave solution, units c=1, tension=1.
    # The second pulse has opposite sign and starts DELAY units later.
    u1=t-x/C
    u2=t-DELAY-x/C
    field=pulse(u1)-pulse(u2)
    dtfield=dpulse(u1)-dpulse(u2)
    # For a chiral wave, energy density = (partial_t field)^2.
    return field, dtfield**2


def energy_from_pulses(t, dx=0.01):
    x=np.arange(0,max(0,t)*C+WIDTH*C+dx,dx)
    _,density=field_and_energy(x,t)
    return float(np.trapezoid(density,x))


def stage1_information():
    # B~Bernoulli(1/2), blank carrier 0, erase via swap.
    states=[(b,*swap(b,0)) for b in (0,1)]
    assert states==[(0,0,0),(1,0,1)]
    # Full output has 1 bit; local output has 0; marker-only 'erased' has 0.
    return states


def full_local_restoration():
    # Initial memory 1, first incoming polarization 0, second polarization 1.
    # SWAP at t=0 locally clears memory, SWAP at t=12 restores memory.
    site=1
    site,p1=swap(site,0)
    assert site==0 and p1==1
    site,p2=swap(site,1)
    assert site==1 and p2==0
    # Compare with bypass: local=1 with carriers (0,1).
    # Each photon stays right-moving at exactly c; both carry unit energy.
    snapshots=[]
    for t in (0,6,12,20,40,80):
        x1=t*C
        x2=(t-DELAY)*C if t>=DELAY else None
        site_t=0 if 0<=t<DELAY else 1
        snapshots.append((t,site_t,x1,p1,x2,p2 if x2 is not None else None))
    # Inverse, replaying inverse operations in reverse causal order:
    restored,incident2=swap(site,p2)
    assert (restored,incident2)==(0,1)
    restored,incident1=swap(restored,p1)
    assert (restored,incident1)==(1,0)
    return snapshots


def test():
    info=stage1_information()
    snapshots=full_local_restoration()
    analytic=5*math.pi**2/16
    rows=[]
    for t in (1,2,6,11,12,14,20,40,80):
        calc=energy_from_pulses(t)
        prediction=analytic*(1+(t>=DELAY+WIDTH))
        if t>=DELAY+WIDTH or (WIDTH<=t<DELAY):
            assert abs(calc-prediction)<2e-9,(t,calc,prediction)
        rows.append((t,calc,prediction if (t>=DELAY+WIDTH or WIDTH<=t<DELAY) else None))
    t=40
    x=np.arange(0,61,.01)
    fld,ed=field_and_energy(x,t)
    left=(x>=t-WIDTH)&(x<=t)
    right=(x>=t-DELAY-WIDTH)&(x<=t-DELAY)
    assert np.max(np.abs(fld[~(left|right)]))==0
    assert not np.any(left & right)
    assert abs(np.trapezoid(ed,x)-2*analytic)<2e-9
    # Cannot overtake null light front, but can overtake a subluminal signal.
    slower_v=.6
    catch_t=DELAY/(1-slower_v)
    catch_x=slower_v*catch_t
    assert abs(catch_t-30)<1e-12 and abs(catch_x-18)<1e-12
    with (OUT/'SSV_Experiment_37_trace.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['time','outgoing_wave_energy','analytic_energy_when_both_or_one_complete'])
        writer.writerows(rows)
    print('Reversible erase map B -> (local,carrier):',info)
    print('Restored local state with outgoing signals (time,site,x1,pol1,x2,pol2):')
    for row in snapshots:print(' ',row)
    print('Unit smooth wave-pulse energy:',repr(analytic))
    print('Late paired wave energy:',repr(2*analytic))
    print('At t=40 support first=[38,40], later=[26,28], zero elsewhere.')
    print('Signals emitted 12 units apart never catch at c; slower .6 signal catch at t=30 x=18.')
    print('All symbolic checks and numerical quadratures passed.')

if __name__=='__main__':
    test()
