"""SSV–OPH 12. Python 3, numpy, scipy, matplotlib. Run in a writable directory."""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

G, C, M = .85, 1., 250.
FFT, IFFT = np.fft.fft, np.fft.ifft


class Grid:
    def __init__(self, length, dx):
        self.dx = dx
        self.x = np.arange(round(length/dx))*dx-length/2
        self.k = 2*np.pi*np.fft.fftfreq(len(self.x), dx)

    def derivative(self, f):
        return IFFT(1j*self.k*FFT(f))

    def integral(self, f):
        return float(np.sum(f).real*self.dx)

    def profile(self, v=0., seed=None):
        # Extremize H-vP. Elimination of the field leaves a screened attraction.
        kernel = 1/(1+(C-M*v*v)*self.k**2)
        if C <= M*v*v:
            raise ValueError("Subsonic profiles only")
        def evaluate(raw):
            norm = np.sqrt(self.integral(raw**2))
            phi = raw/norm
            rho = phi**2
            s = -G*IFFT(kernel*FFT(rho)).real
            kinetic = IFFT(.5*self.k**2*FFT(phi)).real
            hphi = kinetic+G*s*phi
            energy = self.integral(phi*kinetic+.5*G*s*rho)
            gradient = (hphi-self.integral(phi*hphi)*phi)*2*self.dx/norm
            return energy, gradient
        init = 1/np.cosh(self.x/3) if seed is None else seed
        opt = minimize(evaluate, init, jac=True, method="L-BFGS-B",
                       options=dict(ftol=1e-15, gtol=1e-10, maxiter=5000, maxcor=15))
        if not opt.success:
            raise RuntimeError(opt.message)
        phi = opt.x/np.sqrt(self.integral(opt.x**2))
        s = -G*IFFT(kernel*FFT(phi**2)).real
        return phi, s

    def moving_energy_momentum(self, phi, s, v):
        sx = self.derivative(s).real
        energy = self.integral(.5*abs(self.derivative(phi))**2 + G*s*phi**2
                               + .5*(s*s+(C+M*v*v)*sx*sx)) + .5*v*v
        momentum = v*(1 + M*self.integral(sx*sx))
        return energy, momentum


def trajectory(grid, phi, s0, impulse, mobile, dt, duration=600.):
    x, k, integ = grid.x, grid.k, grid.integral
    psi = phi*np.exp(1j*impulse*x)
    s, sd = s0.copy(), np.zeros_like(x)
    w = np.sqrt((1+C*k*k)/M)
    cosine, sine = np.cos(w*dt), np.sin(w*dt)
    free_phase = np.exp(-.5j*k*k*dt)
    def kick():
        nonlocal psi, sd
        psi *= np.exp(-.5j*dt*G*s)
        if mobile:
            sd -= .5*dt*G/M*abs(psi)**2
    def observe(time):
        rho = abs(psi)**2
        sx = grid.derivative(s).real
        psi_x = grid.derivative(psi)
        center = integ(x*rho)
        field_center = integ(x*s*s)/integ(s*s)
        field_e = .5*(M*sd*sd+s*s+C*sx*sx)
        e = integ(.5*abs(psi_x)**2+G*s*rho+field_e)
        p = integ(np.imag(psi.conj()*psi_x)-M*sd*sx)
        # Detach from the moving equilibrium shape to avoid counting static tails.
        expected_s = IFFT(FFT(s0)*np.exp(-1j*k*center)).real
        ds = s-expected_s
        outside = abs(x-center)>20
        far_e = .5*integ(outside*(M*sd**2+ds**2+C*grid.derivative(ds).real**2))
        return dict(time=time, pair=center, field=field_center, energy=e, momentum=p,
                    norm=integ(rho), far_field_excess=far_e,
                    outside_pair=integ(rho*outside))
    rows = [observe(0.)]
    for j in range(1, round(duration/dt)+1):
        kick()
        psi = IFFT(free_phase*FFT(psi))
        if mobile:
            sh, vh = FFT(s), FFT(sd)
            s = IFFT(cosine*sh+sine/w*vh).real
            sd = IFFT(-w*sine*sh+cosine*vh).real
        kick()
        if j % round(2/dt)==0:
            rows.append(observe(j*dt))
    return rows


def summarize(rows, impulse):
    def col(key):
        return np.array([r[key] for r in rows])
    time = col('time')
    late = time >= 300.
    return dict(pair_end=rows[-1]['pair'],field_end=rows[-1]['field'],
                pair_range=[min(col('pair')),max(col('pair'))],
                pair_slope=np.polyfit(time[late], col('pair')[late], 1)[0],
                field_slope=np.polyfit(time[late], col('field')[late], 1)[0],
                max_norm_error=max(abs(col('norm')-1)),
                max_energy_drift=max(abs(col('energy')-col('energy')[0])),
                max_momentum_drift=max(abs(col('momentum')-col('momentum')[0])),
                far_field_end_over_kick=rows[-1]['far_field_excess']/(.5*impulse**2)
                if impulse else None)


def main():
    grid = Grid(256., .25)
    phi, s0 = grid.profile()
    mass = 1+M*grid.integral(grid.derivative(s0).real**2)
    energy0, _ = grid.moving_energy_momentum(phi,s0,0.)
    results = dict(scaled_mass=mass, lattice_mass=64*mass,
                   rms_radius=np.sqrt(grid.integral(grid.x**2*phi**2)),
                   field_parameters=dict(g=G,C=C,M=M), curvature=[], runs={})
    for v in [.008,.004,.002,.001]:
        ph, s = grid.profile(v,phi)
        e,p = grid.moving_energy_momentum(ph,s,v)
        results['curvature'].append(dict(v=v,P=p,E=e,dE=e-energy0,
                                         mass=64*p**2/(2*(e-energy0))))
    alt = Grid(320.,.2)
    _, s_alt = alt.profile()
    results['refined_lattice_mass'] = 64*(1+M*alt.integral(alt.derivative(s_alt).real**2))
    for name,q,mobile,dt in [('mobile',.03,True,.1),('frozen',.03,False,.1),
                              ('half_kick',.015,True,.1),('half_dt',.03,True,.05),
                              ('unforced',0.,True,.1)]:
        rows=trajectory(grid,phi,s0,q,mobile,dt)
        results['runs'][name]=summarize(rows,q)
        with open('trace_'+name+'.csv','w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
    Path('results.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))


if __name__ == '__main__':
    main()
