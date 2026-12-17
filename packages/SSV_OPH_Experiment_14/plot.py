"""Rebuild the figure from the saved trajectories."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

base=Path(__file__).resolve().parent
def trajectory(name):
    return np.genfromtxt(base/(name+'.csv'), delimiter=',', names=True)

fig,axes=plt.subplots(1,2,figsize=(11,4.6),layout='constrained')
colors=['#185771','#b66326','#725797']
for angle,color in zip((10,30,60),colors):
    a=trajectory(f'long_{angle}_distributed_T5_L8')
    time=a['time_after_release']; sel=time>=0
    err=a['local_field_error'][sel]; time=time[sel]
    axes[0].semilogy(time,err/err[0],color=color,label=f'{angle}°',lw=1.7)
axes[0].axhline(.05,color='#555555',ls=':',label='5% threshold')
axes[0].set(xlabel='Time after steering stops',ylabel='Field mismatch / mismatch at release',
            title='Same speed and steering duration',xlim=(0,220),ylim=(.008,2))
for method,color,label in [('distributed',colors[0],'Push shared equally'),('end',colors[1],'Push at one end')]:
    a=trajectory('long_30_'+method+'_T5_L8')
    time=a['time_after_release']; sel=time>=0
    angle=np.degrees(np.unwrap(a['body_angle'][sel]))
    axes[1].plot(time[sel],angle-angle[0],color=color,lw=2,label=label)
axes[1].set(xlabel='Time after steering stops',ylabel='Change in body orientation (degrees)',
            title='Body rotation after the same 30° turn')
for ax in axes:
    ax.legend(frameon=False)
    ax.grid(axis='y',alpha=.15)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(base/'settling.png',dpi=180)
