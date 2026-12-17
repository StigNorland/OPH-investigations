"""Create experiment figure from saved trajectories. Requires matplotlib."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

def trace(name):
    return np.genfromtxt('hubbard_'+name+'.csv', delimiter=',', names=True)

fig, (ax,bx) = plt.subplots(1,2,figsize=(10.5,4.3),layout='constrained',
                            gridspec_kw={'width_ratios':[1.5,1]})
mobile, frozen = trace('mobile'), trace('frozen')
ax.plot(mobile['time'],mobile['pair'],color='#155776',lw=2.8,label='Pair, moving screen')
ax.plot(mobile['time'],mobile['field'],color='#dd7b32',ls='--',lw=1.6,label='Deformation center')
ax.plot(frozen['time'],frozen['pair'],color='#656977',lw=1.2,label='Pair, frozen screen')
ax.axhline(0,color='k',alpha=.15,lw=.8)
ax.set(xlabel='Scaled time',ylabel='Displacement (sites)',title='Same initial profile and impulse')
ax.legend(frameon=False)
for name,color in [('screen_mass_125','#45866a'),('quarter_kick','#155776'),('screen_mass_500','#854c70')]:
    data=trace(name)
    mass={'quarter_kick':250,'screen_mass_125':125,'screen_mass_500':500}[name]
    bx.plot(data['time'],data['pair'],lw=2,color=color,label=f'Field inertia {mass}')
bx.set(xlabel='Scaled time',ylabel='Pair displacement (sites)',title='Fixed profile, weaker impulse')
bx.legend(frameon=False)
for a in (ax,bx):
    a.spines[['top','right']].set_visible(False)
    a.grid(axis='y',alpha=.15)
    a.xaxis.set_major_locator(MaxNLocator(5))
fig.savefig('trajectories.png',dpi=170)
