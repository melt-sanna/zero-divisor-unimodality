"""Exhaustive fixed-rotation kernels, degree-two subdivisions, and quartic polynomials."""
from collections import Counter

from itertools import product

import sys
X=1<<32


def pairings(stubs):
    if not stubs:
        yield ()
        return
    a,*rest=stubs
    for i,b in enumerate(rest):
        for tail in pairings(rest[:i]+rest[i+1:]):
            yield ((a,b),)+tail


def generators(groups):
    m=sum(map(len,groups))
    for g in groups:
        for rotate in (g[1:]+g[:1],g[::-1]):
            p=list(range(m))
            for a,b in zip(g,rotate):
                p[a]=b
            yield p
    for g,h in zip(groups,groups[1:]):
        if len(g)==len(h):
            p=list(range(m))
            for a,b in zip(g,h):
                p[a],p[b]=b,a
            yield p


def kernels(ds):
    groups=[]
    for d in ds:
        start=sum(map(len,groups))
        groups.append(list(range(start,start+d)))
    gens=list(generators(groups))
    vertices={s:i for i,g in enumerate(groups) for s in g}
    seen=set()
    for p in pairings(list(range(sum(ds)))):
        if p in seen:
            continue
        stack=[p]
        seen.add(p)
        while stack:
            q=stack.pop()
            for g in gens:
                r=tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in q))
                if r not in seen:
                    seen.add(r)
                    stack.append(r)
        connected={0}
        for _ in groups:
            for a,b in p:
                u,v=vertices[a],vertices[b]
                if {u,v}&connected:
                    connected.update([u,v])
        if len(connected)==len(ds):
            yield groups,p,[vertices[a]==vertices[b] for a,b in p]


def lengths(minima,total):
    if len(minima)==1:
        if total>=minima[0]:
            yield (total,)
        return
    for a in range(minima[0],total-sum(minima[1:])+1):
        for b in lengths(minima[1:],total-a):
            yield (a,)+b


def contraction(groups,p):
    ext={}
    for g in groups:
        for a,b in zip(g,g[1:]+g[:1]):
            ext[2*a+1]=2*b
            ext[2*b]=2*a+1
    coeff=[0]*(1<<len(p))
    for states in product(range(3),repeat=len(p)):
        local={}
        mask=0
        for i,((a,b),state) in enumerate(zip(p,states)):
            u,v,w,z=2*a,2*a+1,2*b,2*b+1
            if state==0:
                pairs=((u,v),(w,z))
                mask|=1<<i
            elif state==1:
                pairs=((u,w),(v,z))
            else:
                pairs=((u,z),(v,w))
            for j,k in pairs:
                local[j],local[k]=k,j
        rem=set(ext)
        cycles=0
        while rem:
            u=next(iter(rem))
            cycles+=1
            while u in rem:
                rem.remove(u)
                rem.remove(ext[u])
                u=local[ext[u]]
        coeff[mask]+=X**cycles
    return coeff


def evaluate(coeff,ls):
    for n in ls:
        ordinary=2**(n-1)
        cap=((X+2)**n-2**n)//X
        coeff=[a*ordinary+b*cap for a,b in zip(coeff[::2],coeff[1::2])]
    q=coeff[0]
    a=[]
    while q:
        q,r=divmod(q,X)
        a.append(r)
    return tuple(a)


def quartic(groups,p,ls):
    # Each subdivided touch edge yields a chain of transition vertices.
    out={}
    edges=[]
    start=0
    for (a,b),n in zip(p,ls):
        out[a],out[b]=start,start+n-1
        for j in range(start,start+n-1):
            edges.extend([(j,j+1)]*2)
        start+=n
    for g in groups:
        edges.extend((out[a],out[b]) for a,b in zip(g,g[1:]+g[:1]))
    return edges


def main():
    from pathlib import Path
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'data-audit'))
    from reconstruct_small import counts
    for n,partitions in [(11,[(4,),(3,3)]),(12,[(6,),(5,3),(4,4),(4,3,3),(3,3,3,3)])]:
        total=Counter()
        polynomials=set()
        direct_cases={}
        for ds in partitions:
            summary=Counter()
            for groups,p,loops in kernels(ds):
                coeff=contraction(groups,p)
                summary['kernels']+=1
                for ls in lengths([1+int(loop) for loop in loops],n):
                    seq=evaluate(coeff,ls)
                    assert sum(seq)==3**n and seq[0]==0
                    summary['assignments']+=1
                    direct_cases.setdefault((ds,len(seq)),(groups,p,ls,seq))
                    if len(seq)!=11:
                        assert len(seq)>11
                        summary['more_than_ten']+=1
                        continue
                    summary['max_ten']+=1
                    polynomials.add(seq)
                    down=False
                    for a,b in zip(seq,seq[1:]):
                        if down and a<b:
                            print('VALLEY',n,groups,p,ls,seq,flush=True)
                            raise RuntimeError
                        down|=a>b
            print(n,ds,dict(summary),flush=True)
            total.update(summary)
        for g,p,ls,seq in direct_cases.values():
            assert tuple(counts(n,quartic(g,p,ls)))==seq
        print(n,'total',dict(total),'distinct target histograms',len(polynomials),'valleys 0','direct enumeration checks',len(direct_cases),flush=True)


if __name__=='__main__':
    main()

