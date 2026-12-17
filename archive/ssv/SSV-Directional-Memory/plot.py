"""Render the field-force traces. Requires Matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
p=Path(__file__).resolve().parent
def data(file):
    return np.loadtxt(p/(file+'.csv'),delimiter=',',skiprows=1)
up,down,erase,stop,f1,f2,z1,z2=map(data,['north','south','erased','stop','free_north','free_south','balanced_north','balanced_south'])
t=up[:,0]
plt.rcParams.update({'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':'#495968','xtick.color':'#4a5666','ytick.color':'#4a5666','font.size':11})
ink='#162f40'
teal='#087b80'
orange='#bf4a22'
gray='#566578'
fig=plt.figure(figsize=(12,8.2),facecolor='#fbfcff')
fig.text(.06,.945,'What the screen remembers after a turn',fontsize=22,color=ink,weight='bold')
fig.text(.06,.9,'Both sources leave heading east at 0.12. The field has the same shape but opposite local rates of change.',fontsize=12,color=gray)
def base(ax,ylim,ticks,mark=True):
    ax.set_facecolor('none')
    ax.set_xlim(0,8)
    ax.set_ylim(*ylim)
    ax.set_yticks(ticks)
    ax.set_xticks(range(9))
    ax.tick_params(length=0,pad=7)
    ax.grid(axis='y',color='#dfe5eb',linewidth=.8)
    ax.axhline(0,color='#9faebe',lw=1)
    ax.set_axisbelow(True)
    if mark:ax.axvline(1,color='#9faebe',lw=1,ls=':')
    ax.set_xlabel('Time after redirection  (model units)',labelpad=8)
ax=fig.add_axes([.1,.525,.855,.266])
base(ax,(-154,154),[-120,-60,0,60,120])
ax.set_ylabel('Sideways force  (× 10⁻⁶)',labelpad=12)
ax.plot(t,up[:,2]*1e6,c=teal,label='Arrived northbound',lw=2.8)
ax.plot(t,down[:,2]*1e6,c=orange,label='Arrived southbound',lw=2.8)
ax.plot(t,erase[:,2]*1e6,c=gray,label='Field rate removed',lw=1.8,ls='--')
ax.legend(loc='lower left',bbox_to_anchor=(0,1.01),ncol=3,frameon=False,borderaxespad=0,labelcolor=ink)
for series,color in [(up,teal),(down,orange)]:
    y=series[np.argmin(abs(t-1)),2]*1e6
    ax.scatter(1,y,c=color,s=42,edgecolor='white',zorder=4)
    ax.annotate(f'{y:+.1f}',(1,y),(-10,-4),textcoords='offset points',ha='right',color=color,weight='bold')
ax=fig.add_axes([.1,.133,.37,.205])
base(ax,(-76,76),[-60,-30,0,30,60])
ax.set_title('Equal total momentum',loc='left',color=ink,weight='bold',pad=10)
ax.plot(t,z1[:,2]*1e6,c=teal,lw=2.2)
ax.plot(t,z2[:,2]*1e6,c=orange,lw=2.2)
ax.set_ylabel('Sideways force  (× 10⁻⁶)',labelpad=12)
ax=fig.add_axes([.585,.133,.37,.205])
base(ax,(-2.35,2.35),[-2,-1,0,1,2])
ax.set_title('Released without steering',loc='left',color=ink,weight='bold',pad=10)
ax.plot(t,f1[:,4]*1000,c=teal,lw=2.2)
ax.plot(t,f2[:,4]*1000,c=orange,lw=2.2)
ax.set_ylabel('Sideways velocity  (× 10⁻³)',labelpad=9)
fig.text(.06,.022,'Left panel uses engineered field states. Right panel uses the original travelling fields and a bare source mass of 0.1.',color=gray,fontsize=10)
fig.savefig(p/'Directional-memory.png',dpi=160)
