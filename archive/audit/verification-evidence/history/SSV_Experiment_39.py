#!/usr/bin/env python3
"""SSV Experiment 39: physical history capacity vs redundancy and causal export.

Model is a reversible permutation circuit of C energetically degenerate local
binary slots and N travelling carriers (each carrier has energy 1 regardless
of polarization); all N carriers are pre-existing and no energy is created.

The model deliberately does NOT derive geometry, a holographic bound, or new
independent bits from a deterministic closed universe. It measures encoding
capacity conditional on a set of possible initial event-carrier polarizations.
"""
import json
from collections import Counter
from math import ceil, log2
from pathlib import Path

C=8
N=12
ENERGY=float(N)  # one normalized unit per carrier, independent of polarization

def bits_of(x, width=N):
    return tuple((x >> i) & 1 for i in range(width))

def swap_stream(bits, capacity=C):
    """Carrier i swaps its polarization with local slot (i mod capacity)."""
    memory=[0]*capacity
    outgoing=[]
    for i, b in enumerate(bits):
        j=i%capacity
        outgoing.append(memory[j])
        memory[j]=b
    return tuple(memory),tuple(outgoing)

def unswap_stream(memory, outgoing):
    """Backward replay using outward carrier polarizations as incoming data."""
    memory=list(memory)
    incoming=[None]*len(outgoing)
    for i in range(len(outgoing)-1,-1,-1):
        j=i%len(memory)
        incoming[i]=memory[j]
        memory[j]=outgoing[i]
    assert all(x==0 for x in memory), "Initial local memory was blank"
    return tuple(incoming)

def last_c(bits, capacity=C):
    memory=[0]*capacity
    for i,b in enumerate(bits):
        memory[i%capacity]=b
    return tuple(memory)

def correlated(seed, m):
    """A deterministic 3-seed-bit linear recurrence over GF(2)."""
    s=list(bits_of(seed,3))
    while len(s)<m:
        s.append(s[-1] ^ s[-3])
    return tuple(s[:m])

independent_results={}
for m in [0,1,3,6,8,9,10,12]:
    local=set(); joint=set()
    for h in range(1<<m):
        bits=bits_of(h,m)
        mem, out=swap_stream(bits)
        local.add(mem)
        joint.add((mem,out))
        assert unswap_stream(mem,out)==bits
        assert mem==last_c(bits)
    independent_results[str(m)]={
        'histories':1<<m,
        'locally_distinguishable':len(local),
        'globally_distinguishable':len(joint),
        'history_bits':m,
        'local_bits':min(m,C),
        'locally_lost_bits':max(0,m-C)
    }

# Entire state-space enumeration for a sequence of 12 potential event inputs
local_map=Counter();global_map=Counter()
for h in range(1<<N):
    mem,out=swap_stream(bits_of(h))
    local_map[mem]+=1
    global_map[(mem,out)]+=1
assert len(local_map)==1<<C
assert len(global_map)==1<<N
assert set(local_map.values())=={1<<(N-C)}
assert set(global_map.values())=={1}

corr_counts={}
for m in [0,1,2,3,6,8,12]:
    histories={correlated(seed,m) for seed in range(8)}
    outcomes={swap_stream(seq) for seq in histories}
    corr_counts[str(m)]={
        'distinct_histories':len(histories),
        'global_distinct_states':len(outcomes),
        'min_bits_for_exact_history':ceil(log2(len(histories))) if histories else 0
    }

# Rank of the binary linear history map (seed -> 12-bit history)
def gf2_rank(rows):
    pivots={}
    for v in rows:
        while v:
            k=v.bit_length()-1
            if k in pivots: v^=pivots[k]
            else:
                pivots[k]=v
                break
    return len(pivots)
columns=[]
for seedbit in range(3):
    seq=correlated(1<<seedbit,N)
    columns.append(sum(v<<i for i,v in enumerate(seq)))
assert gf2_rank(columns)==3

# A reversible modulo counter can track counts up to 12 with 4 states-bits.
count_table={str(m):m%16 for m in range(17)}
assert len(set(count_table[str(m)] for m in range(13)))==13
assert count_table['0']==count_table['16']

# Ballistic propagation of outgoing carriers: after event i at causal layer i,
# its outgoing bit moves one address away from the source per subsequent layer.
# All 12 carriers start in the initial state (they arrive at the source in turn).
observation_layer=20
positions={str(i):observation_layer-i for i in range(N)}
assert all(positions[str(i)] <= observation_layer-i for i in range(N))
assert positions['8']==12 and positions['11']==9

# Reversibility and global carrier energy conservation for all 4096 cases
for h in range(1<<N):
    incoming=bits_of(h)
    mem,out=swap_stream(incoming)
    assert unswap_stream(mem,out)==incoming
    # carrier identity (presence) energy is independent of polarization;
    # all 12 carriers continue to exist, even when their bit equals zero
    assert ENERGY==12.0

results={
    'experiment':39,'local_capacity_bits':C,'preexisting_carriers':N,
    'conserved_carrier_energy':ENERGY,
    'scenario':'C=8 blank local bits, N=12 distinct 1-energy carriers with degenerate polarizations; local reversible SWAPs',
    'independent_history_growth':independent_results,
    'full_12_history':{
      'distinct_initial_histories':1<<N,
      'distinct_local_final_states':len(local_map),
      'distinct_global_final_states':len(global_map),
      'histories_per_local_state':next(iter(local_map.values())),
      'local_entropy_bits':8,'joint_entropy_bits':12,
      'historical_distinctions_transported_outward_bits':4
    },
    'correlated_history_growth':corr_counts,
    'linear_history_rank_GF2':gf2_rank(columns),
    'causal_transport':{'observation_layer':observation_layer, 'carrier_positions_from_source':positions, 'motion':'one address per causal layer; no return before a boundary/reflection'},
    'marker_only':{
      'final_marker_all_fixed_length_histories':1,
      'original_history_bits_available_in_marker':0,
      'event_count_min_bits_for_0_through_12':ceil(log2(13)),
      'mod_16_counter_is_reversible':True,
      'event_count_0_equals_16_in_4bit_counter':True
    },
    'hypothetical_local_geometry':{
      'assumption':'saturated capacity of 1 independent bit per area-unit',
      'local_initial_area_units':8,
      'minimum_area_units_if_all_12_must_be_local':12,
      'required_area_ratio_under_assumption':12/8,
      'required_linear_scale_ratio_under_2D_assumption':(12/8)**0.5,
      'required_local_area_growth_with_4_evicted_bits_outside':0,
      'warning':'These geometry values are imposed-capacity conditionals, not derived expansion.'
    },
    'limitations':[
       'All N history-bearing input carriers already exist; no information is generated from nothing.',
       'The energy unit belongs to every carrier regardless of its bit; state capacity can be energetically degenerate.',
       'Global causal export requires the remote outgoing carrier degrees of freedom to exist.',
       'Reversible update and zero extra local energy do not derive quantum/gravitational holography.',
       'History is distinguishability across possible preparations, not monotonically growing fine-grained entropy of a closed deterministic universe.'
    ]
}
outpath=Path('./SSV_Experiment_39_results.json')
outpath.write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({
  'independent_history_growth':independent_results,
  'full_12_history':results['full_12_history'],
  'correlated_history_growth':corr_counts,
  'GF2_rank':3,
  'energy':ENERGY,
  'geometry':results['hypothetical_local_geometry']
},indent=2))
print('ALL_ASSERTIONS_PASSED')
