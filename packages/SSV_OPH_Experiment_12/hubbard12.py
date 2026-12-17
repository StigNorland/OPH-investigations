"""Two distinguishable spins on a Hubbard ring, coupled to a classical elastic field.
The relative-coordinate tails are truncated and checked by increasing their range.
Run after experiment12.py. Requires numpy and scipy.
"""
import csv
import json
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh

from experiment12 import C, G, M

FFT, IFFT = np.fft.fft, np.fft.ifft


class HubbardRing:
    def __init__(self, sites, radius):
        self.n, self.R = sites, radius
        self.x = np.arange(sites)-sites//2
        self.r = np.arange(-radius,radius+1)
        self.width = self.r.size
        self.k = 2*np.pi*np.fft.fftfreq(sites)
        self.stiffness = 1+4*C*np.sin(self.k/2)**2
        # Energies multiplied by 64 and the constant U subtracted.
        matrix = np.zeros((sites,self.width,self.width),dtype=complex)
        matrix[:,np.arange(self.width),np.arange(self.width)] = -64.
        matrix[:,radius,radius] = 0.
        j = np.arange(self.width-1)
        matrix[:,j,j+1] = -4*(1+np.exp(-1j*self.k))[:,None]
        matrix[:,j+1,j] = matrix[:,j,j+1].conj()
        self.e,self.vec = np.linalg.eigh(matrix)
        self.h0 = self.real_space_h0()

    def real_space_h0(self):
        n,w=self.n,self.width
        rows,cols,vals=[],[],[]
        for x in range(n):
            for j in range(w):
                row=x*w+j
                rows.append(row); cols.append(row); vals.append(0 if j==self.R else -64)
                for delta in (-1,1):
                    if 0<=j+delta<w:
                        for dest in (x,(x-delta)%n):
                            rows.append(row); cols.append(dest*w+j+delta); vals.append(-4)
        return coo_matrix((vals,(rows,cols)),shape=(n*w,n*w)).tocsr()

    def equilibrium(self):
        seed = 1/np.cosh(self.x/3)
        seed /= np.linalg.norm(seed)
        s = -G*IFFT(FFT(seed**2)/self.stiffness).real
        a = np.zeros((self.n,self.width))
        a[:,self.R]=(-1.)**self.x*seed
        for it in range(300):
            pot=np.zeros_like(a)
            pot[:,self.R]=G*s
            h=self.h0+diags(pot.ravel())
            e,vec=eigsh(h,k=1,sigma=-.3,which='LM',v0=a.ravel(),tol=1e-12)
            a=vec[:,0].reshape(a.shape)
            s_next=-G*IFFT(FFT(a[:,self.R]**2)/self.stiffness).real
            if np.max(abs(s_next-s))<1e-12:
                return a,s_next
            s=.25*s+.75*s_next
        raise RuntimeError("Equilibrium iteration failed")

    def simulate(self, a0, s0, q, dt, mobile, field_mass=M):
        n,R=self.n,self.R
        center_coordinate=self.x[:,None]+self.r[None,:]/2
        a=a0*np.exp(1j*q*center_coordinate)
        s,sd=s0.copy(),np.zeros(n)
        phase=np.exp(-1j*self.e*dt)
        step=(self.vec*phase[:,None,:])@self.vec.conj().transpose(0,2,1)
        w=np.sqrt(self.stiffness/field_mass)
        cs,sn=np.cos(w*dt),np.sin(w*dt)
        rows=[]
        def kick():
            nonlocal sd
            if mobile:
                sd-=.5*dt*G/field_mass*abs(a[:,R])**2
            a[:,R]*=np.exp(-.5j*dt*G*s)
        def measure(time):
            rho=abs(a)**2
            field_energy=.5*np.sum(field_mass*sd**2+s*s+C*(np.roll(s,-1)-s)**2)
            energy=np.vdot(a.ravel(),self.h0@a.ravel()).real+G*np.dot(s,rho[:,R])+field_energy
            return dict(time=time,pair=np.sum(center_coordinate*rho),
                        field=np.dot(self.x,s*s)/np.sum(s*s),energy=energy,norm=np.sum(rho),
                        contact=np.sum(rho[:,R]),relative_edge=np.sum(rho[:,[0,-1]]))
        rows.append(measure(0))
        for j in range(1,round(600/dt)+1):
            kick()
            a=IFFT((step@FFT(a,axis=0)[:,:,None])[:,:,0],axis=0)
            if mobile:
                sh,vh=FFT(s),FFT(sd)
                s=IFFT(cs*sh+sn/w*vh).real
                sd=IFFT(-w*sn*sh+cs*vh).real
            kick()
            if j%round(2/dt)==0:
                rows.append(measure(j*dt))
        return rows


def main():
    all_results={}
    for name,n,r,q,dt,mobile in [('mobile',128,5,.03,.05,True),('frozen',128,5,.03,.05,False),
        ('half_kick',128,5,.015,.05,True),('quarter_kick',128,5,.0075,.05,True),
        ('refined',192,8,.03,.025,True),('unforced',128,5,0.,.05,True)]:
        grid=HubbardRing(n,r)
        a,s=grid.equilibrium()
        rows=grid.simulate(a,s,q,dt,mobile)
        with open('hubbard_'+name+'.csv','w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
        def col(key):
            return np.array([row[key] for row in rows])
        late=col('time')>=300.
        slope=np.polyfit(col('time')[late],col('pair')[late],1)[0]
        all_results[name]=dict(sites=n,radius=r,dt=dt,q=q,pair_end=rows[-1]['pair'],
            field_end=rows[-1]['field'],pair_range=[min(col('pair')),max(col('pair'))],
            slope=slope,mass_from_kick=64*q/slope if mobile and q else None,
            min_contact=min(col('contact')),max_relative_edge=max(col('relative_edge')),
            max_norm_error=max(abs(col('norm')-1)),max_energy_drift=max(abs(col('energy')-col('energy')[0])))
        print(name,all_results[name],flush=True)
    grid=HubbardRing(128,5)
    a,s=grid.equilibrium()
    for fm in (125.,500.):
        rows=grid.simulate(a,s,.0075,.05,True,field_mass=fm)
        name='screen_mass_'+str(int(fm))
        with open('hubbard_'+name+'.csv','w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
        late=[r for r in rows if r['time']>=300.]
        slope=np.polyfit([r['time'] for r in late],[r['pair'] for r in late],1)[0]
        all_results[name]=dict(field_mass=fm,q=.0075,pair_slope=slope,
                               inferred_mass=64*.0075/slope,pair_end=rows[-1]['pair'],
                               field_end=rows[-1]['field'])
    Path('hubbard_results.json').write_text(json.dumps(all_results,indent=2)+'\n')


if __name__=='__main__':
    main()
