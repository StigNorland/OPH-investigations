"""Plot the refined matched histories, control-subtracted force, and sign test."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
def load(name):
    return np.genfromtxt(root/('refined_'+name+'.csv'),names=True,delimiter=',')
a,b,r=map(load,('turn','prior_turn','prior_then_coast'))
u=a['time']
normal_x=-a['vy']/.12
normal_y=a['vx']/.12
residual=r['fx']*normal_x+r['fy']*normal_y
fig,axes=plt.subplots(3,1,figsize=(8,8),layout='constrained')
def line(ax,y,label,color,style='-'):
    ax.plot(u,y,style,lw=2,label=label,color=color)
blue,red,gray='#17637b','#b65837','#525a65'
line(axes[0],np.degrees(np.arctan2(a['vy'],a['vx'])),'Straight approach',blue)
line(axes[0],np.degrees(np.arctan2(b['vy'],b['vx'])),'Earlier steering maneuver',red,'--')
axes[0].set(ylabel='Heading (degrees)',title='Both sources follow the same path from time zero')
line(axes[1],1e5*a['normal_force'],'Straight approach',blue)
line(axes[1],1e5*b['normal_force'],'Earlier maneuver',red)
line(axes[1],1e5*(b['normal_force']-residual),'Earlier maneuver, residual subtracted',gray,'--')
axes[1].set(xlim=(0,5),ylabel='Normal force × 10⁵',title='Subtracting the coasting control recovers the response to the common turn')
axes[1].axvline(2.5,color='0.65',ls=':',lw=1)
line(axes[2],1e5*a['fy'],'Field force along y',blue)
axes[2].axvspan(5,15,color='#efd9c4',alpha=.4,label='Coasting after turn')
axes[2].set(ylabel='Force along y × 10⁵',xlabel='Time (field units)',title='After the turn, the field briefly pushes in the positive y direction')
for ax in axes:
    ax.axhline(0,color='0.65',lw=.7)
    ax.spines[['top','right']].set_visible(False)
    ax.legend(frameon=False,fontsize=8)
fig.savefig(root/'turns.png',dpi=180)
