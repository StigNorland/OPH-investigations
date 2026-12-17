"""Independent ideal-clock comparisons. No clock dynamics assumed in the field code."""
import math as m
import csv
from pathlib import Path
C=299792458.
g0=9.80665
rs=2*10*1.3271244e20/C**2
def trials(b=.6,ratio=4,g=1):
    ga=1/m.sqrt(1-b*b)
    ge=1+(ga-1)/ratio
    R=(ga*b*C)**2/(g*g0)
    yield 'Coast',1,b,ga-1,1/ga,0,''
    yield 'Forced circle',1,b,ga-1,1/ga,(ga*b*C)**2/R/g0,R
    yield 'Forward thrust (instant)',1,b,ga-1,1/ga,g,''
    yield 'Heavier, same speed',ratio,b,ratio*(ga-1),1/ga,0,''
    yield 'Heavier, same K',ratio,m.sqrt(1-ge**-2),ga-1,1/ge,0,''
    r=5*rs
    f=1-rs/r
    yield 'Supported',1,0,0,m.sqrt(f),C**2*rs/(2*r*r*m.sqrt(f))/g0,r
    yield 'Dropped at release',1,0,0,m.sqrt(f),0,r
    yield 'Radial from infinity',1,m.sqrt(1-f),1/m.sqrt(f)-1,f,0,r
    yield 'Circular geodesic',1,m.sqrt((1-f)/(2*f)),m.sqrt(f/(1-1.5*rs/r))-1,m.sqrt(1-1.5*rs/r),0,r
if __name__=='__main__':
    for b in [.05,.6,.95]:
        for ratio in [1,4,10]:
            for g in [.1,1,5]:
                for i,(name,mass,beta,K,rate,reading,r) in enumerate(trials(b,ratio,g)):
                    assert abs(mass*(1/m.sqrt(1-beta**2)-1)-K)<1e-12
                    lapse=m.sqrt(1-rs/r) if i>=5 else 1.
                    assert abs(rate-lapse/(1+K/mass))<1e-13
    with (Path(__file__).parent/'clocks.csv').open('w',newline='') as f:
        a=csv.writer(f)
        a.writerow(['case','rest_mass_ratio','local_speed_c','local_K_in_base_mass_c2','dtau_dt','accelerometer_g','radius_m'])
        a.writerows(trials())
