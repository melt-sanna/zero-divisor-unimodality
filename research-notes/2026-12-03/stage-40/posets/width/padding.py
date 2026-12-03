"""Graded completions of the 29 naturally labeled 17-point Stembridge seeds."""
import json
from pathlib import Path
from random import Random
from collections import Counter
from time import perf_counter
from exact import ideals,real_count,test,Budget
BASE=[(16,17),(4,13),(6,15),(4,6),(2,4),(14,16),(12,14),(1,4),(1,3),(13,17),(3,5),(5,7),(7,9),(9,11),(13,15),(11,13),(10,12),(6,8),(8,10),(2,11)]
def ranked(edges,ranks):
    rank=ranks[:];new=[]
    for a,b in edges:
        cur=a
        for j in range(rank[a]+1,rank[b]):
            new.append((cur,len(rank)));cur=len(rank);rank.append(j)
        new.append((cur,b))
    # Remove original artificial global bounds 0 and 18 after subdividing.
    vertices=sorted(set(range(len(rank)))-{0,18},key=lambda x:(rank[x],x))
    index={v:i for i,v in enumerate(vertices)}
    pre=[0]*len(vertices)
    for a,b in new:
        assert rank[a]+1==rank[b]
        if a in index and b in index:
            assert index[a]<index[b]
            pre[index[b]] |= 1<<index[a]
    maxima=(1<<len(vertices))-1
    for p in pre:maxima&=~p
    assert {rank[v] for v in vertices if not pre[index[v]]}=={1}
    assert {rank[v] for v in vertices if maxima>>index[v]&1}=={rank[18]-1}
    return pre
def profiles(edges,extra,rng,random_samples):
    pred=[[] for _ in range(19)];succ=[[] for _ in range(19)]
    for a,b in edges:pred[b].append(a);succ[a].append(b)
    lo=[0]*19
    for i in range(1,19):lo[i]=max(lo[a] for a in pred[i])+1
    hi=[lo[-1]+extra]*19
    for i in range(17,-1,-1):hi[i]=min(hi[b] for b in succ[i])-1
    h=hi[-1];hi[0]=0
    if extra==0:
        def visit(r):
            i=len(r)
            if i==18:
                yield r+[h];return
            l=max(r[a] for a in pred[i])+1
            for k in range(l,hi[i]+1):
                yield from visit(r+[k])
        yield from visit([0])
    else:
        seen=set()
        for _ in range(random_samples):
            r=[0]
            for i in range(1,18):r.append(rng.randint(max(r[a] for a in pred[i])+1,hi[i]))
            if tuple(r) not in seen:
                seen.add(tuple(r));yield r+[h]
def run(extra,samples,limit):
    here=Path(__file__).parent;rng=Random(20261130);start=perf_counter();tot=Counter();sizes=[]
    for seed in json.loads((here/'stembridge.json').read_text()):
        edges=BASE+[tuple(e) for e in seed['extra']]
        original=[0]*17
        for a,b in edges:original[b-1]|=1<<(a-1)
        w=ideals(original);assert list(w)==seed['coeffs'] and real_count(w)[0]<real_count(w)[1]
        lower={a for a,b in edges};upper={b for a,b in edges}
        edges+=[(0,b) for b in range(1,18) if b not in upper]+[(a,18) for a in range(1,18) if a not in lower]
        stats=Counter()
        for e in range(extra+1):
            for r in profiles(edges,e,rng,samples):
                pre=ranked(edges,r)
                try:w=ideals(pre,limit)
                except Budget:stats['budget_'+str(e)]+=1;continue
                assert w==w[::-1] and len(w)-1==len(pre)-(r[18]-1)
                if not test(w):
                    print('FOUND',seed['id'],r,pre,w,flush=True);return
                stats['real_'+str(e)]+=1;sizes.append(len(pre))
        tot.update(stats)
        print('seed',seed['id'],dict(stats),'seconds',round(perf_counter()-start,2),flush=True)
    print('total',dict(tot),'sizes',min(sizes),max(sizes),flush=True)
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--extra',type=int,default=1);p.add_argument('--samples',type=int,default=12);p.add_argument('--limit',type=int,default=25000)
    a=p.parse_args();run(a.extra,a.samples,a.limit)
