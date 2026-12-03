"""Exhaust all high-span quartic kernels on 13 vertices."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from enumerate_touch import kernels, contraction, lengths, evaluate, quartic


def profiles(n, maximum=None):
    if n == 0:
        yield ()
        return
    for i in range(min(n,maximum or n),0,-1):
        for tail in profiles(n-i,i):
            yield (i,)+tail


def matrices(ds):
    """Connected unlabelled multigraphs of a fixed labelled degree profile."""
    n=len(ds)
    cells=[(i,j) for i in range(n) for j in range(i,n)]
    idx={p:k for k,p in enumerate(cells)}
    blocks=defaultdict(list)
    for i,d in enumerate(ds):
        blocks[d].append(i)
    maps=[]
    for bs in product(*(permutations(b) for b in blocks.values())):
        perm=sum(bs,())
        maps.append(tuple(idx[tuple(sorted((perm[i],perm[j])))] for i,j in cells))
    seen=set()
    def visit(i,rem,vals):
        if i==len(cells):
            if any(rem) or vals in seen:
                return
            seen.update(tuple(vals[a] for a in m) for m in maps)
            linked={0}
            for _ in ds:
                for (u,v),m in zip(cells,vals):
                    if m and (u in linked or v in linked):
                        linked.update((u,v))
            if len(linked)==n:
                yield tuple(pair for pair,m in zip(cells,vals) for _ in range(m))
            return
        a,b=cells[i]
        if a and rem[a-1]:
            return
        cap=rem[a]//2 if a==b else min(rem[a],rem[b])
        for z in range(cap+1):
            rr=list(rem)
            rr[a]-=z
            rr[b]-=z
            yield from visit(i+1,rr,vals+(z,))
    yield from visit(0,list(ds),())


def rotations(ds):
    # For short stub lists, reuse the original verified dihedral quotient.
    if sum(ds)<=12:
        yield from kernels(ds)
        return
    for edges in matrices(ds):
        groups=[[] for _ in ds]
        pairing=[]
        for i,(a,b) in enumerate(edges):
            groups[a].append(2*i)
            groups[b].append(2*i+1)
            pairing.append((2*i,2*i+1))
        options=[]
        for g in groups:
            options.append([[g[0],*p] for p in permutations(g[1:]) if p[0]<p[-1]])
        for order in product(*options):
            yield order,pairing,[a==b for a,b in edges]


def main():
    n=13
    totals=Counter()
    for k in [12,11,10]:
        for part in profiles(2*(n-k)):
            ds=tuple(i+2 for i in part)
            tally=Counter()
            rows=set()
            for groups,p,loops in rotations(ds):
                tally['kernels']+=1
                coeff=contraction(groups,p)
                for ls in lengths([1+int(v) for v in loops],n):
                    row=evaluate(coeff,ls)
                    assert len(row)>=k+1 and sum(row)==3**n and row[0]==0
                    assert all(a>=b for a,b in zip(row[row.index(max(row)):],row[row.index(max(row))+1:])) and all(a<=b for a,b in zip(row[:row.index(max(row))],row[1:row.index(max(row))+1])), (groups,p,ls,row)
                    tally['assignments']+=1
                    rows.add(row)
            tally['distinct_within_profile']=len(rows)
            totals.update(tally)
            print(k,ds,dict(tally),flush=True)
    print('totals',dict(totals),flush=True)


if __name__=='__main__':
    main()
