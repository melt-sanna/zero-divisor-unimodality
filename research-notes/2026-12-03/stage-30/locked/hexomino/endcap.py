"""Partial-cover obstruction at an outer corner of a connector of arbitrary width."""
from bridge import shapes
from source import extract,good,adjacent
from itertools import product
from collections import defaultdict
from functools import cache
from time import perf_counter
from seam import pose
def corner(src,r,budget=100000):
    red={(x,y) for x in range(r) for y in range(r)}
    fixed=[frozenset((x-48,y) for x,y in t) for t in src if any(x==47 for x,y in t)]
    bycell={p:t for t in fixed for p in t}
    possible=set()
    for x,y in red:
        for shape in shapes(6):
            for a,b in shape:
                p=frozenset((x+i-a,y+j-b) for i,j in shape)
                if all(i>=0 and j>=0 for i,j in p):possible.add(p)
    opts=[];near=[];by=defaultdict(set)
    for t in sorted(possible,key=lambda t:sorted(t)):
        nei={q for p in t for q in adjacent(p)}-t
        if any(not good(t,s) for s in {bycell[q] for q in nei if q in bycell}):continue
        i=len(opts);opts.append(t);near.append(nei)
        for p in t:by[p].add(i)
    nodes=0
    @cache
    def ok(i,j):return good(opts[i],opts[j])
    def rec(occ,avail):
        nonlocal nodes
        nodes+=1
        if nodes>budget:raise TimeoutError
        if red<=occ:return True
        p=min(red-occ,key=lambda p:len(by[p]&avail))
        for i in sorted(by[p]&avail):
            overlap=set().union(*(by[q] for q in opts[i]))
            exposed=set().union(*(by[q] for q in near[i]))&avail-overlap
            bad=overlap|{j for j in exposed if not ok(i,j)}
            if rec(occ|opts[i],avail-bad):return True
        return False
    try:result=rec(set(),set(range(len(opts))))
    except TimeoutError:result=None
    return len(opts),nodes,result
if __name__=='__main__':
    import sys
    s=extract()
    for k in (0,4):
        for r in map(int,sys.argv[1:]):
            now=perf_counter();res=corner(pose(s,k),r,2500)
            print('pose',k,'corner',r,'placements nodes feasible',res,'seconds',round(perf_counter()-now,2),flush=True)
            if res[-1] is False:break
