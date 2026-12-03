"""Count weak order maps into [0,k]; extract the Ehrhart numerator exactly."""
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "width"))
from exact import ideals, test


def numerator(size, height, order_count):
    # A pure poset with height many nonempty ranks has palindromic h* of degree n-height.
    degree = size-height
    count = [order_count(k) for k in range(degree//2+1)]
    first = [sum((-1)**i*comb(size+1, i)*count[k-i] for i in range(k+1))
             for k in range(len(count))]
    return tuple((first+first[::-1]) if degree%2 else (first+first[-2::-1]))


def matching(bottom, top, absent):
    """Each absent i deletes the complete bipartite rectangle from block i to i."""
    a,b = sum(bottom),sum(top)
    assert len(bottom)==len(top)>=2 and min(bottom+top)>0
    types = {}
    for i in absent:
        pair = bottom[i],top[i]
        types[pair] = types.get(pair,0)+1
    def at(k):
        total = sum(((m+1)**a-m**a)*(k-m+1)**b for m in range(k+1))
        for (ai,bi),mult in types.items():
            for m in range(1,k+1):
                lo = k-m+1
                correction = sum(((v+1)**(a-ai)-v**(a-ai))*((k-v+1)**bi-lo**bi)
                                 for v in range(m))
                total += mult*((m+1)**ai-m**ai)*lo**(b-bi)*correction
        return total
    return numerator(a+b,2,at)


def twin_counts(sizes, predecessors):
    # Each prefix of a weak map is an ideal. An ideal selects c_j labelled vertices
    # in each block, and a specified final subset has binom(c_j,b_j) choices
    # for its earlier subset. A product of one-dimensional binomial transforms
    # sums all earlier ideals. Intermediate count tuples outside the ideal domain
    # can be skipped by transforming predecessor axes first.
    states = [()]
    for sz,needs in zip(sizes,predecessors):
        states = [s+(v,) for s in states
                  for v in range((sz if all(s[i]==sizes[i] for i in needs) else 0)+1)]
    index = {s:i for i,s in enumerate(states)}
    transforms = []
    for axis in range(len(sizes)):
        rows = []
        for counts in states:
            c = counts[axis]
            rows.append([(ix,comb(c,b)) for b in range(c+1)
                         if (ix:=index.get(counts[:axis]+(b,)+counts[axis+1:])) is not None])
        transforms.append(rows)
    dp = [1]*len(states)   # for k=0, every prescribed final ideal has one map
    @lru_cache(None)
    def at(k):
        nonlocal dp
        if k:
            assert at.cache_info().currsize==k
            for rows in transforms:
                dp=[sum(dp[ix]*mult for ix,mult in row) for row in rows]
        return dp[-1]
    ranks=[]
    for pred in predecessors:
        ranks.append(1+max((ranks[i] for i in pred),default=0))
    return numerator(sum(sizes),max(ranks),at)


def verify():
    def explicit(sizes,pred):
        masks=[]
        for m,p in zip(sizes,pred):
            masks.extend([sum(((1<<sizes[j])-1)<<sum(sizes[:j]) for j in p)]*m)
        return ideals(masks)
    for sizes,pred in [
            ((2,1,1,2,1,2), ((),(),(),(1,2),(0,2),(0,1))),
            ((2,1,2,1,1,2), ((),(),(0,),(0,1),(2,3),(3,))),
            ((3,2,1,2), ((),(),(0,),(0,1)))]:
        assert twin_counts(sizes,pred)==explicit(sizes,pred)
    assert matching((2,1,1),(2,1,2),range(3))==explicit((2,1,1,2,1,2),
        ((),(),(),(1,2),(0,2),(0,1)))


def trial(name,sizes,pred,w):
    if not test(w):
        import json
        result = dict(family=name,sizes=sizes,pred=pred,coefficients=w)
        print(result,flush=True)
        Path(__file__).with_name("candidate.json").write_text(json.dumps(result))
        raise SystemExit(2)


def main():
    verify()
    rng=random.Random(444709)
    ct=0
    for n in range(7,37):
        for gaps in sorted({1,n//2,n-1,n}):
            w=matching((1,)*n,(1,)*n,range(gaps))
            trial("crown", (n,gaps), None,w)
            ct+=1
    print("balanced ordinary matching deletions",ct,flush=True)
    for i in range(6000):
        r=rng.randint(3,7)
        bottom=tuple(rng.randint(1,5) for _ in range(r))
        top=tuple(rng.randint(1,5) for _ in range(r))
        absent=tuple(j for j in range(r) if rng.random()<.8)
        trial("weighted matching deletion",(bottom,top),absent,matching(bottom,top,absent))
    print("weighted matching deletions",6000,flush=True)
    checked=0
    for _ in range(4000):
        levels=[rng.randint(2,3) for _ in range(rng.choice([2,3]))]
        sizes=tuple(rng.randint(1,4) for _ in range(sum(levels)))
        pred=[() for _ in range(levels[0])]
        for lo,hi in zip(levels,levels[1:]):
            start=len(pred)-lo
            while True:
                links=[tuple(j for j in range(start,start+lo) if rng.random()<.55) for _ in range(hi)]
                if all(links) and len(set().union(*links))==lo:break
            pred.extend(links)
        trial("random layered twins",sizes,pred,twin_counts(sizes,pred))
        checked+=1
    print("random layered twin blowups",checked,flush=True)

if __name__=="__main__":
    main()
