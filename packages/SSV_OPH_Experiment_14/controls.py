"""Long follow-up, timestep/box checks and no-relative-motion controls."""
from run import run, OUT, ProcessPoolExecutor, json
if __name__=='__main__':
    specs=[('long',a,'distributed',5.,256.,2.5,.125,8.,280.) for a in (10,30,60)]
    specs += [('long',30,'end',5.,256.,2.5,.125,8.,280.),
              ('longcheck',60,'distributed',5.,336.,2.8,.1,8.,280.)]
    specs += [('locked',a,'parallel',5.,152.,2.5,.125,8.) for a in (10,30,60)]
    specs += [('rate',30,m,7.5,152.,2.5,.125,8.) for m in ('distributed','end')]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(run,specs))
    (OUT/'controls.json').write_text(json.dumps(results,indent=2)+'\n')
