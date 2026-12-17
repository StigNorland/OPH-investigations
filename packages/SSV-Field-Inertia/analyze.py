import numpy as np, csv,re
from pathlib import Path
from scipy.integrate import simpson
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
root=Path(__file__).resolve().parent
w,E0,Q0,B=np.loadtxt(root/'reference.csv',delimiter=',',skiprows=1)
runs={}; rows=[]
for name in sorted(root.glob('*_n*_dt*_L*.csv')):
    tag,n,j,l=re.fullmatch(r'(\w+)_n(\d+)_dt(\d+)_L(\d+)',name.stem).groups()
    if tag=='rerun':continue
    n,j,l=map(int,(n,j,l))
    s=np.genfromtxt(name,delimiter=',',names=True).view(np.recarray)
    raw=s
    if j==20:s=s[::10].view(np.recarray)
    assert len(s)==145 and np.isfinite(s.E).all()
    runs[tag,n,j,l]=s
    end=32+dict(fast=4,slow=32).get(tag,16)
    qerr=max(abs(s.Q/s.Q[0]-1))
    pred=E0+l*B
    def fit(a,b,p,c):
        use=(s.t>=a)&(s.t<=b)
        return p[use].mean()/np.polyfit(s.t[use],c[use],1)[0]
    dr={'case':tag,'N':n,'steps_per_unit':j,'lambda':l,'Einit':s.E[0],'max_rel_Q_error':qerr,
        'min_inner_fraction':min(s.inner),'last_inner_fraction':s.inner[-1],'peak_final':s.peak[-1],
        'max_rel_coast_dE':max(abs(s.E[32:65]/s.E[32]-1))}
    if tag in ('steer','fast','slow','half'):
        mass=fit(16,32,s.Px,s.X);m2=fit(end,72,s.Py,s.Y)
        i=(raw.t>=32)&(raw.t<=end)
        angle=np.degrees(np.arctan2(raw.Vy,raw.Vx)-np.arctan2(raw.Py,raw.Px))
        err=np.hypot(s.Px-s.Q[0]*s.kx,s.Py-s.Q[0]*s.ky).max()/(s.Q[0]*s.ky[-1])
        drift=(s.E[2*end]-s.E[64])/(s.E[32]-s.E[0])
        if j==20:
            def slope(z,T):return 30*z*z*(1-z)**2/T
            z=np.clip((raw.t-32)/(end-32),0,1)
            om=slope(z,end-32)*np.pi/2
            kxd=raw.ky[-1]*slope(np.clip(raw.t/16,0,1),16)-om*raw.ky
            kyd=om*raw.kx
            work=simpson(raw.Q*(kxd*raw.Vx+kyd*raw.Vy),x=raw.t)
            dr['drive_work']=work
            dr['energy_minus_work']=raw.E[-1]-raw.E[0]-work
            assert abs(dr['energy_minus_work'])<3e-6
        dr.update(min_angle_deg=angle[i].min(),max_angle_deg=angle[i].max(),M_prediction=pred,Mx=mass,My=m2,Mx_energy_center=fit(16,32,s.Px,s.Ex),
             My_energy_center=fit(end,72,s.Py,s.Ey),Xspeed=s.Px[32:65].mean()/mass,Yspeed=s.Py[2*end:].mean()/m2,
             peak_turn_angle_gap_deg=abs(angle[i]).max(),turn_energy_over_launch=drift,
             rel_impulse_error=err,turn_duration=end-32)
        print(name.stem,'M0 %.4f x %.4f y %.4f gap %.4f deg turn cost %.4f%% relPerr %.3g'%(pred,mass,m2,abs(angle[i]).max(),100*drift,err))
        assert err<.0001 and abs(mass/pred-1)<.002
    rows.append(dr)
assert len(rows)==26
with (root/'results.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
    writer.writeheader();writer.writerows(rows)
def run(t,l):return runs[t,288,16,l]
ink='#182e46'; blue='#2254ad';teal='#008278';gray='#596c82';orange='#b84d29'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
    'axes.edgecolor':'#bcc9d6','axes.labelcolor':gray,'text.color':ink,'xtick.color':gray,
    'ytick.color':gray,'axes.titleweight':'bold','axes.titlesize':14,'axes.titlepad':14})
fig,ax=plt.subplots(2,2,figsize=(12,9))
fig.subplots_adjust(left=.09,right=.96,bottom=.11,top=.83,hspace=.61,wspace=.29)
fig.text(.09,.948,'Can a field carry its own inertia?',fontsize=24,weight='bold')
fig.text(.09,.902,'Two spatial dimensions   /   No separate particle mass   /   Matched impulse in the steering trials',fontsize=12,color=gray)
for a in ax.flat:
    a.set_axisbelow(True);a.grid(axis='y',color='#e3eaf1')
a=ax[0,0];a.set_title('Does the packet hold together?',loc='left')
for name,l,label,col,style in [('free',0,'Binding removed',gray,'-'),('deform',0,'Bound, λ = 0',blue,'-'),('deform',4,'Bound, λ = 4',teal,'--')]:
    s=run(name,l);a.plot(s.t,s.inner,label=label,c=col,lw=2.6,ls=style)
a.set(xlabel='Time',ylabel='Charge inside radius 10',ylim=(0,1.08),xlim=(0,72));a.yaxis.set_major_formatter(PercentFormatter(1));a.legend(frameon=False,loc='lower left',fontsize=10)
a=ax[0,1];a.set_title('Same push, different motion',loc='left')
for l,col in [(0,blue),(4,teal)]:
    s=runs['steer',384,20,l];a.plot(s.X,s.Y,color=col,lw=2.6,label=f'λ = {l}');a.scatter(s.X[[64,96]],s.Y[[64,96]],color=col,s=34)
    a.annotate(f'λ = {l}',(s.X[-1],s.Y[-1]),xytext=((6,1) if l==0 else (-41,12)),textcoords='offset points',color=col)
a.set(xlim=(-.04,.88),ylim=(-.04,.8),xlabel='Charge centre x',ylabel='Charge centre y')
a.text(.02,.67,'Dots mark the start and end\nof the applied 90° turn.',color=gray,fontsize=10)
a=ax[1,0];a.set_title('Rest energy stays fixed',loc='left')
L=np.arange(0,8.1,.1);a.plot(L,L*B/E0,c=gray,label='Slow-motion prediction',lw=2)
data=[r for r in rows if r['case']=='steer' and r['N']==288 and r['steps_per_unit']==16]
a.scatter([r['lambda'] for r in data],[r['Mx']/E0-1 for r in data],color=teal,s=52,label='Measured from motion',zorder=3)
a.set(xlabel='Extra cost of amplitude change, λ',ylabel='Inertia above rest-energy value',xticks=[0,1,2,4,6,8]);a.yaxis.set_major_formatter(PercentFormatter(1,0));a.legend(frameon=False,fontsize=10)
a=ax[1,1];a.set_title('Faster turns split the directions',loc='left')
for l,col in [(0,blue),(4,teal)]:
    x=[4,16,32];y=[]
    for T in x:
        r=next(r for r in rows if r.get('turn_duration')==T and r['lambda']==l and r['N']==384 and r['steps_per_unit']==20 and r['case']!='half')
        y.append(r['peak_turn_angle_gap_deg'])
    a.plot(x,y,'o-',lw=2,color=col,label=f'λ = {l}')
a.set(xlabel='Duration of 90° turn',ylabel='Peak angle between current\nand momentum (degrees)',xticks=x);a.legend(frameon=False,fontsize=10)
fig.text(.09,.024,'Field-model predictions in dimensionless units. The current tracks internal charge. A turn is imposed by an external drive.',fontsize=10,color=gray)
fig.savefig(root/'field-test.png',dpi=165)
