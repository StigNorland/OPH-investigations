"""Stationary native source with a spatially extended two-order OPH clock."""
import itertools
import json
import numpy as np
from native import law
from native.spectral import mobile_band

OPH = law.LAWS["oph"]
PHI = OPH.rail_contact_phases[0]
TOL = 1e-10


def source(shape):
    a = np.zeros((*shape, 8), complex)
    for z, p, slot, value in [(0,0,4,1),(1,0,5,1),(1,0,6,-1),(1,1,7,-1),
                              (1,1,5,1),(0,1,4,1),(0,1,7,-1),(0,0,6,-1)]:
        a[0, 0, z, p, slot] = value / np.sqrt(8)
    return a


def clock(shape, orders, node=True):
    coords = np.indices(shape)
    signs = list(itertools.product((-1, 1), repeat=2)) if node else [(0, 0)]
    states, energies = [], []
    for m in orders:
        angles = 2*np.pi * np.array([[x,y,0,m] for x,y in signs]) / np.array(shape)
        energy, vectors = mobile_band(angles)
        state = np.zeros((*shape, 8), complex)
        for (x,y), k, vector in zip(signs, angles, vectors):
            phase = np.einsum('i,i...->...', k, coords)
            state += (x*y if node else 1)*np.exp(1j*phase)[...,None]*vector
        states.append(state / np.linalg.norm(state))
        energies.append(float(energy[0]))
        assert np.ptp(energy) < TOL
    return np.array(states)/np.sqrt(2), np.array(energies)


def hand(state):
    aperture = (abs(state[..., ::state.shape[-2]//4, :])**2).sum(axis=-1)
    return (aperture[...,0] - aperture[...,2]) + 1j*(aperture[...,1] - aperture[...,3])


def joint(a, b):
    return np.multiply.outer(a, b)


def contact_control(shape, a):
    components, _ = clock(shape, (1,2), node=False)
    b = components.sum(axis=0)
    psi = joint(a,b)
    volume = int(np.prod(shape))
    x = psi.reshape(volume,8,volume,8)
    ii = np.arange(volume)
    hits = x[ii,5,ii,4].copy()
    x[ii,5,ii,4] *= np.cos(np.pi/4)
    out = law.step_contact(psi, PHI).reshape(a.size,-1)
    fidelity = np.linalg.norm(a.ravel().conj() @ out)**2
    total = np.linalg.norm(out)**2
    source_density = (abs(out.reshape(volume,8,-1))**2).sum(axis=(1,2))
    for index in np.flatnonzero(abs(hits)>0):
        born = np.zeros_like(a)
        born.reshape(volume,8)[index] = hits[index]*np.sin(np.pi/4)*law.EQUAL
        born = law.step_maturing(born, OPH, 0)
        # Matched-state embedding is diagonal in the two one-constituent bases.
        weight = abs(born.ravel())**2
        fidelity += (abs(a.ravel())**2) @ weight
        total += weight.sum()
        source_density += weight.reshape(volume,8).sum(axis=1)
    prob = abs(a.reshape(volume,8))**2
    old = prob.sum(axis=1)
    return dict(capture_probability=float(np.sum(abs(hits)**2)/2),
                source_fidelity=float(fidelity),norm_error=float(abs(total-1)),
                source_address_private_density_TV=float(np.sum(abs(source_density-old))/2),
                source_spatial_density_TV=float(np.sum(abs((source_density-old).reshape(shape).sum(axis=-1)))/2))


def literal_check():
    shape = (4,4,2,8)
    a = source(shape)
    bands, _ = clock(shape, (1,2))
    b = bands.sum(axis=0)
    psi = joint(a,b)
    errors = []
    for _ in range(4):
        volume = int(np.prod(shape))
        i = np.arange(volume)
        hits = psi.reshape(volume,8,volume,8)[i,5,i,4]
        capture = float(np.sum(abs(hits)**2)/2)
        psi = law.step_contact(psi, PHI)
        a, b = law.step(a, OPH), law.step(b, OPH)
        errors.append(dict(capture=capture,product_norm_error=float(np.linalg.norm(psi-joint(a,b))),
                           source_profile_error=float(np.max(abs(abs(a)-abs(source(shape)))))))
    return errors, contact_control(shape, source(shape))


def compare(size, orders):
    shape = (size,size,4,8)
    a = source(shape)
    bands, energies = clock(shape, orders)
    b = bands.sum(axis=0)
    first = hand(b)
    mask = abs(first) > 0.01*abs(first).max()
    previous = first[mask]
    rate = float(energies[1]-energies[0])
    max_rate_error = max_visibility_change = max_node = max_literal = max_spread = 0.
    rates = []
    for t in range(65):
        exact = np.einsum('i,i...->...', np.exp(-1j*t*energies), bands)
        max_literal = max(max_literal, float(np.linalg.norm(b-exact)))
        max_node = max(max_node, float(np.linalg.norm(b[0,0])))
        now = hand(b)[mask]
        max_visibility_change = max(max_visibility_change, float(np.max(abs(abs(now)/abs(first[mask])-1))))
        if t:
            angular_steps = np.angle(now*previous.conj())
            max_rate_error = max(max_rate_error, float(np.max(abs(angular_steps-rate))))
            max_spread = max(max_spread,float(np.ptp(angular_steps)))
            rates.append(float(np.mean(angular_steps)))
        previous = now
        b = law.step(b, OPH)
    coords = np.array(np.where(mask))
    periods = np.array(shape[:3])[:,None]
    distances = []
    for z in (0,1):
        offsets = (coords-np.array([0,0,z])[:,None]) % periods
        distances.append(np.minimum(offsets,periods-offsets).__pow__(2).sum(axis=0))
    dsq = np.minimum(*distances)
    return dict(size=size, orders=list(orders), readable_sites=int(mask.sum()),
                distance_squared_and_site_counts={int(r):int(np.sum(dsq==r)) for r in np.unique(dsq)},
                predicted_radians_per_update=rate,observed_radians_per_update=float(np.mean(rates)),
                max_rate_error=max_rate_error,max_spatial_rate_spread=max_spread,
                max_relative_hand_amplitude_change=max_visibility_change,max_clock_norm_on_source_axis=max_node,
                max_spectral_vs_literal_state_error=max_literal,source_eigenstate_error=float(np.linalg.norm(law.step(a,OPH)+a)))


if __name__=='__main__':
    nodes=[compare(n,(1,2)) for n in (8,12,16)]
    changed=[compare(n,(0,1)) for n in (8,12,16)]
    literal, contact = literal_check()
    passed = all(r['max_rate_error'] < TOL and r['max_spectral_vs_literal_state_error'] < TOL
                 and r['max_clock_norm_on_source_axis'] < TOL and r['source_eigenstate_error'] < TOL
                 and r['max_relative_hand_amplitude_change'] < 1e-9 for r in nodes+changed)
    passed &= all(r['capture'] < TOL and r['product_norm_error'] < TOL and r['source_profile_error'] < TOL for r in literal)
    passed &= all(abs(a['observed_radians_per_update']-b['observed_radians_per_update']) > TOL for a,b in zip(nodes,changed))
    passed &= contact['norm_error'] < TOL and 1-contact['source_fidelity'] > TOL
    print(json.dumps(dict(checks_passed=bool(passed), main=nodes, changed_clock=changed,
                          full_two_body=literal, contact_control=contact),indent=2))
    if not passed:
        raise SystemExit('verification failed')
