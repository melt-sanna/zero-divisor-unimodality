"""Rank-selected distributive lattices based on the 29 non-real Stembridge seeds."""
from pathlib import Path
from itertools import combinations
from random import Random
import json,time
from padding import BASE
from order_lattice import lattice
from exact import ideals,test,Budget
def restrict(pred,selection):
    ranks=[];anc=[]
    for i,p in enumerate(pred):
        parents=[j for j in range(i) if p>>j&1]
        ranks.append(1+max((ranks[j] for j in parents),default=-1))
        if parents:assert len({ranks[j] for j in parents})==1
        a=p
        for j in parents:a|=anc[j]
        anc.append(a)
    which=sorted(selection)
    old=[i for i,r in enumerate(ranks) if r in selection]
    ix={v:j for j,v in enumerate(old)}
    prv={which[j]:which[j-1] for j in range(1,len(which))}
    pre=[sum(1<<ix[j] for j in old if ranks[j]==prv.get(ranks[i],-1) and anc[i]>>j&1) for i in old]
    for i,p in enumerate(pre):
        assert bool(p)==(ranks[old[i]]!=which[0])
    has={j for p in pre for j in range(len(old)) if p>>j&1}
    assert all((j in has)==(ranks[i]!=which[-1]) for i,j in ix.items())
    return pre
def run(randoms):
    rng=Random(711);start=time.perf_counter();total=0;skipped=0
    for seed in json.loads((Path(__file__).parent/'stembridge.json').read_text()):
        pre=[0]*17
        for a,b in BASE+[tuple(e) for e in seed['extra']]:pre[b-1]|=1<<(a-1)
        J=lattice(pre);inner=set(range(1,17))
        patterns={tuple(sorted(inner-set(q))) for k in (0,1,2) for q in combinations(inner,k)}
        patterns|={tuple(range(i,j+1)) for i in inner for j in inner if j>=i+3}
        patterns|={tuple(sorted(rng.sample(sorted(inner),rng.randint(4,14)))) for _ in range(randoms)}
        for sel in sorted(patterns):
            p=restrict(J,sel)
            try:w=ideals(p,100000)
            except Budget:skipped+=1;continue
            assert len(w)-1==len(p)-len(sel)
            if not test(w):
                print('FOUND',seed['id'],sel,p,w,flush=True);return
            total+=1
        print('seed',seed['id'],'cumulative',total,'skipped',skipped,'seconds',round(time.perf_counter()-start,2),flush=True)
if __name__=='__main__':
    import sys;run(int(sys.argv[1]))
