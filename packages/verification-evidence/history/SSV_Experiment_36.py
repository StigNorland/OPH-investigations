"""SSV Experiment 36: bidirectional local processes with outward causal history.

Control 1 is an exact infinite-string + oscillator solution, not a new SSV law.
Control 2 is a reversible, local, energy-degenerate wave/polarization gate.
No claim that wave scattering proves holography or a fundamental arrow of time.
"""
from __future__ import annotations
import csv
import math
from pathlib import Path
from scipy.integrate import quad

OUT = Path('.')
Z, MASS, K, SPEED, V0 = 0.08, 1.0, 1.0, 1.0, 1.0
GAMMA = Z / MASS
OMEGA = math.sqrt(K / MASS - GAMMA**2)
E0 = MASS * V0**2 / 2

def oscillator_q(t: float) -> float:
    return (V0 / OMEGA) * math.exp(-GAMMA*t) * math.sin(OMEGA*t)

def oscillator_qdot(t: float) -> float:
    return V0 * math.exp(-GAMMA*t) * (
        math.cos(OMEGA*t) - GAMMA/OMEGA*math.sin(OMEGA*t))

def oscillator_energy(t: float) -> float:
    return 0.5*(MASS*oscillator_qdot(t)**2 + K*oscillator_q(t)**2)

def emitted_energy(t: float) -> float:
    return 2*Z*quad(lambda z: oscillator_qdot(z)**2, 0, t,
                     epsabs=1e-13, epsrel=1e-13)[0]

def field(x: float, t: float) -> float:
    # Exact outgoing continuum solution; there is NO influence outside |x|<=ct.
    retarded = t - abs(x)/SPEED
    return oscillator_q(retarded) if retarded >= 0 else 0.0

def field_energy_density(x: float,t: float) -> float:
    retarded = t-abs(x)/SPEED
    return Z/SPEED*oscillator_qdot(retarded)**2 if retarded >= 0 else 0.0

# Exact local gate on a polarized propagating token and a degenerate local bit.
# It is a bijection over 4 joint configurations; no designated history register.
def scatter(local: int, polarization: int) -> tuple[int,int]:
    assert local in (0,1) and polarization in (0,1)
    return (local ^ 1, polarization ^ local)

def inverse_scatter(local_after: int, polarization_after: int) -> tuple[int,int]:
    local_before = local_after ^ 1
    return (local_before, polarization_after ^ local_before)

def event_history() -> dict:
    # Incoming tokens arrive at the local address at layers 1 and 4.
    # At any later layer N, token emission at t is at x=N-t (c=1).
    local = 0
    outputs = []
    for encounter_time in (1,4):
        local, outgoing = scatter(local,0)
        outputs.append((encounter_time, outgoing, local))
    return {'local_final': local,
            'outgoing_at_layer_10': [(10-time, outgoing) for time,outgoing,_ in outputs],
            'local_path': [0]+[post for _,_,post in outputs],
            'total_signal_energy_initial':2.0,
            'total_signal_energy_final':2.0}

def main() -> None:
    t1 = math.pi/OMEGA
    t2 = 2*math.pi/OMEGA
    times = sorted(set([0,1.5,t1,4.7,t2,8,10]))
    trace = []
    for t in times:
        e_local = oscillator_energy(t)
        e_field = emitted_energy(t)
        assert abs(e_local+e_field-E0) < 5e-13
        trace.append({'time':f'{t:.12f}', 'local_q':f'{oscillator_q(t):.12f}',
                      'local_qdot':f'{oscillator_qdot(t):.12f}',
                      'oscillator_energy':f'{e_local:.12f}',
                      'outgoing_field_energy':f'{e_field:.12f}',
                      'total_energy':f'{e_local+e_field:.12f}'})
    with (OUT/'SSV_Experiment_36_trace.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(trace[0]));writer.writeheader();writer.writerows(trace)

    # Check wave front exactly (not tiny lattice tails).
    for t in [0,0.5,t1,t2,10.0]:
        for x in [t+0.1,-t-0.1,t+10,-t-10]:
            assert field(x,t) == 0.0 and field_energy_density(x,t) == 0.0
    assert abs(oscillator_q(t2))<1e-14
    # For a fixed detector distance, signal has not arrived until the causal front arrives.
    assert field(7.0,t2)==0.0
    assert abs(field(3.0,t2))>0.1

    # All four possible scattering states are mapped bijectively.
    ins=[(s,b) for s in (0,1) for b in (0,1)]
    outs=[scatter(*pair) for pair in ins]
    assert len(set(outs))==4
    assert [inverse_scatter(*pair) for pair in outs] == ins
    events=event_history()
    assert events['local_final']==0
    assert events['local_path']==[0,1,0]
    assert events['outgoing_at_layer_10']==[(9,0),(6,1)]
    # Reverse scattering in inverse arrival order retrieves the local and incoming states.
    state=0
    emitted=[]
    for _ in range(2):
        state, photon = scatter(state,0)
        emitted.append(photon)
    for photon in emitted[::-1]:
        state, incoming = inverse_scatter(state,photon)
        assert incoming==0
    assert state==0
    print('CONTINUUM CONTROL:')
    print('  time of same-direction configuration return',t2)
    print('  local q/p after return',oscillator_q(t2), oscillator_qdot(t2))
    print('  wave energy after return',emitted_energy(t2))
    print('  initial/final total energy',E0,oscillator_energy(t2)+emitted_energy(t2))
    print('  sample wave at distance 3',field(3,t2))
    print('  wave outside causal front at distance 7',field(7,t2))
    print('REVERSIBLE SCATTERER:')
    print(' ',events)
    print('  mapping is bijective and all events can be reversed by access to emitted waves')

if __name__ == '__main__':
    main()
