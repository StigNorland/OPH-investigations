"""Same incoming and outgoing velocities; interpolation along a line in velocity space."""
from run import run, OUT, ProcessPoolExecutor, json
if __name__=='__main__':
    specs=[('chord',a,'parallel',5.,256.,2.5,.125,8.,230.,-a/2) for a in (10,30,60)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(run,specs))
    (OUT/'chord.json').write_text(json.dumps(results,indent=2)+'\n')
