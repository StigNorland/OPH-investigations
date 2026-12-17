from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as sp,sys
root=Path(__file__).parent.resolve()
def command(*a,**kw):sp.run([str(z) for z in a],cwd=root,check=True,**kw)
def trial(t):
    title,n,j,l,k,b,e=t
    name=f'{title}_n{n}_dt{j}_L{l}.csv'
    with (root/name).open('w') as f: command('./evolve',n,j,l,k,b,e,dict(fast=4,slow=32).get(title,16),stdout=f)
    print(name,flush=True)
if __name__=='__main__':
    command(sys.executable,'setup.py')
    command('g++','-O3','-ffast-math','-march=native','-std=c++17','evolve.cpp','-o','evolve')
    cases=[('steer',n,j,l,.018,1,0) for n,j in [(192,10),(288,16),(384,20),(288,24)] for l in (0,4)]
    cases+=[('half',288,16,l,.009,1,0) for l in (0,4)]
    cases+=[('rest',288,16,l,0,1,0) for l in (0,4)]
    cases+=[('deform',288,16,l,0,1,.05) for l in (0,4)]
    cases+=[('free',288,16,0,0,0,0)]
    cases+=[('steer',288,16,l,.018,1,0) for l in (1,2,8)]
    cases+=[(title,288,16,l,.018,1,0) for title in ('fast','slow') for l in (0,4)]
    cases+=[(title,384,20,l,.018,1,0) for title in ('fast','slow') for l in (0,4)]
    with ThreadPoolExecutor(6) as pool: list(pool.map(trial,cases))
