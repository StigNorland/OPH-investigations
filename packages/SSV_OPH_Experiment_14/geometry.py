"""Hold body attitude fixed. Compare original headings to a common impulse direction."""
from run import run, OUT, ProcessPoolExecutor, json
if __name__=='__main__':
    specs=[('fixed',a,'parallel',5.,256.,2.5,.125,8.,230.,0.) for a in (10,30,60)]
    specs += [('bisect',a,'parallel',5.,256.,2.5,.125,8.,230.,-a/2) for a in (10,30,60)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(run,specs))
    (OUT/'geometry.json').write_text(json.dumps(results,indent=2)+'\n')
