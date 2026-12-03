"""Find all translations that can splice complete source squares along arbitrary seams."""
from collections import defaultdict
from source import extract,good,adjacent
import argparse
def pose(s,k,n=48):
    def f(p):
        x,y=p
        if k>=4:x=n-1-x
        for _ in range(k%4):x,y=n-1-y,x
        return x,y
    return [frozenset(map(f,t)) for t in s]
def seam(a,b,d,monotone=False):
    # Old square A ends at W-1-d, new square B starts at x=0.
    left=[frozenset((x-d,y) for x,y in t) for t in a]
    aid={p:t for t in left for p in t}
    bid={p:t for t in b for p in t}
    W=1+max(x for x,y in bid);H=1+max(y for x,y in bid)
    points=aid.keys()|bid.keys()
    # With zero-width overlap the boundary is prescribed and still checked.
    reach=set(aid.keys()-bid.keys())
    goal=bid.keys()-aid.keys()
    if d==0:raise ValueError('positive horizontal displacement required')
    def closure(seeds,strict):
        seen=set(seeds);active=list(seeds)
        while active:
            p=active.pop()
            if p in goal:return None
            group=aid.get(p,frozenset())|bid.get(p,frozenset())
            for q in group:
                if q not in seen:seen.add(q);active.append(q)
            if monotone and (p[0]-1,p[1]) in points and (p[0]-1,p[1]) not in seen:
                q=(p[0]-1,p[1]);seen.add(q);active.append(q)
            if strict:
                for q in adjacent(p):
                    if q in bid and q not in seen and not good(aid[p],bid[q]):
                        seen.add(q);active.append(q)
        return seen
    forced=closure(reach,False)
    if forced is None:return False,None
    goodside=closure(forced,True)
    return True,goodside
def run():
    squares=extract();vseen=set();variants=[]
    for k in range(8):
        b=pose(squares,k); key=frozenset(b)
        if key not in vseen:variants.append((k,b));vseen.add(key)
    for k,b in variants:
        first=[];second=[]
        for d in range(1,49):
            geom,s=seam(squares,b,d)
            if geom:first.append(d)
            if s is not None:
                second.append(d)
                print('valid interface',k,d,'span',min(x for x,y in s if x>=0),max(x for x,y in s),flush=True)
        print('pose',k,'displacements with tile-respecting interfaces',first,'locked',second,flush=True)
if __name__=='__main__':run()
