"""Exact search in rings Z/k^2 plus (Z/k)^d with a prescribed symmetric form."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import product
import numpy as np


def classes(p,k,M):
    # The maximal ideal consists of the elements with scalar entry a divisible by p.
    d=len(M)
    coords=np.array(list(product(range(0,k*k,p), *[range(k)]*d))[1:], dtype=np.int64)
    a,U=coords[:,0],coords[:,1:]
    groups={}
    for i,(b,v) in enumerate(zip(a,U)):
        zero=(np.all((a[:,None]*v+b*U)%k==0,axis=1)
              & ((a*b+k*(U @ (M @ v)))%(k*k)==0))
        signature=np.packbits(zero,bitorder="little").tobytes()
        if signature in groups:
            groups[signature][1]+=1
        else:
            groups[signature]=[i,1,zero]
    reps=[v[0] for v in groups.values()]
    weight=[]; clique=[]; conflict=[]
    for j,(i,c,row) in enumerate(groups.values()):
        weight.append(c)
        clique.append(bool(row[i]))
        conflict.append(sum(1<<h for h,r in enumerate(reps) if row[r] and h!=j))
    return weight,clique,conflict


def polynomial(weight,clique,edges):
    initial=(1<<len(edges))-1
    def times(a,b):
        v=Counter()
        for i,t in a:
            for j,s in b:
                v[i+j]+=t*s
        return tuple((i,t) for i,t in v.items() if t)
    @lru_cache(maxsize=50000)
    def solve(mask):
        if not mask:
            return ((0,1),)
        first=mask&-mask
        part=first; todo=first
        while todo:
            bit=todo&-todo
            add=edges[bit.bit_length()-1]&mask&~part
            part |= add
            todo=(todo^bit)|add
        if part!=mask:
            return times(solve(part),solve(mask^part))
        chosen=first.bit_length()-1
        degree=0
        live=mask
        while live:
            bit=live&-live
            i=bit.bit_length()-1
            v=(mask&edges[i]).bit_count()
            if v>degree: chosen,degree=i,v
            live^=bit
        i=chosen
        rest=mask^(1<<i)
        v=Counter(dict(solve(rest)))
        scale,shift=(weight[i],1) if clique[i] else (1,weight[i])
        for j,s in solve(rest&~edges[i]):
            v[j+shift]+=scale*s
            v[j]-=scale*s
        return tuple((j,s) for j,s in v.items() if s)
    terms=solve(initial)
    solve.cache_clear()
    out=[0]*(max(k for k,v in terms)+1)
    for n,value in terms:
        a=1
        for k in range(n+1):
            out[k]+=a*value
            a=a*(n-k)//(k+1)
    assert out[0]==1 and out[1]==sum(weight) and min(out)>0
    return out


def report(p,k,M):
    grouped=classes(p,k,M)
    a=polynomial(*grouped)
    down=next((i for i in range(1,len(a)) if a[i]<a[i-1]),len(a))
    up=next((j for j in reversed(range(1,len(a))) if a[j]>a[j-1]),0)
    return len(grouped[0]),len(a)-1,down,up


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("prime",type=int,choices=[2,3,5])
    p.add_argument("exponent",type=int)
    p.add_argument("dimension",type=int)
    p.add_argument("--samples",type=int,default=12)
    args=p.parse_args()
    d=args.dimension
    k=args.prime**args.exponent
    rng=np.random.default_rng(1123)
    matrices=[np.eye(d,dtype=np.int64),np.zeros((d,d),dtype=np.int64)]
    if d==2:
        matrices.extend([np.array([[a,b],[b,c]]) for a,b,c in product(range(k),repeat=3)])
    else:
        for j in range(args.samples):
            top=np.triu(rng.integers(0,k,(d,d)))
            matrices.append(top+np.triu(top,1).T)
    visited=set()
    for M in matrices:
        fingerprint=report(args.prime,k,M)
        if fingerprint not in visited or fingerprint[-1]>fingerprint[-2]:
            visited.add(fingerprint)
            print(M.tolist(),fingerprint,flush=True)
        if fingerprint[-1]>fingerprint[-2]:
            break
