"""Grade non-graded narrow examples by taking their full ideal lattice J(P)."""
from pathlib import Path
import json,sys
from random import Random
from time import perf_counter
from padding import BASE
from exact import ideals,test,Budget
def lattice(pre):
    levels=[{0}]
    while len(levels)<=len(pre):
        levels.append({s|1<<i for s in levels[-1] for i,p in enumerate(pre) if not s>>i&1 and not p&~s})
    masks=[x for layer in levels for x in sorted(layer)]
    idx={s:i for i,s in enumerate(masks)};pred=[]
    for s in masks:
        cand=[s^(1<<i) for i in range(len(pre)) if s>>i&1]
        pred.append(sum(1<<idx[q] for q in cand if q in idx))
    return pred
def go(limit):
    stats={};tm=perf_counter()
    for d in json.loads((Path(__file__).parent/'stembridge.json').read_text()):
        edges=BASE+[tuple(e) for e in d['extra']];pre=[0]*17
        for a,b in edges:pre[b-1]|=1<<(a-1)
        pred=lattice(pre)
        try:w=ideals(pred,limit)
        except Budget:print('budget',d['id'],len(pred),flush=True);continue
        assert w==w[::-1] and len(w)-1==len(pred)-18
        if not test(w):print('FOUND',d['id'],pred,w,flush=True);return
        print('seed',d['id'],'lattice size',len(pred),'degree',len(w)-1,'real','seconds',round(perf_counter()-tm,2),flush=True)
if __name__=='__main__':go(int(sys.argv[1]))
