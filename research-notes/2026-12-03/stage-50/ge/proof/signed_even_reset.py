"""Signed two-through transfer over ordinary switches on k wires."""
from functools import lru_cache
from itertools import combinations
from math import gcd
from random import Random
import numpy as np


@lru_cache(maxsize=None)
def matchings(seq):
    if not seq:return ((),)
    return tuple(((seq[0],v),)+rest for i,v in enumerate(seq[1:],1)
                 for rest in matchings(seq[1:i]+seq[i+1:]))


class Signed:
    def __init__(self,k):
        self.k=k
        self.basis=[]
        for i,j in combinations(range(k),2):
            for m in matchings(tuple(v for v in range(k) if v not in (i,j))):
                self.basis.append((i,j,m))
        self.index={s:i for i,s in enumerate(self.basis)}
        self.gates={p:self.gate(*p) for p in combinations(range(k),2)}

    def gate(self,a,b):
        perm=list(range(self.k))
        perm[a],perm[b]=b,a
        source=[]
        dest=[]
        sign=[]
        for s,(i,j,m) in enumerate(self.basis):
            def give(i,j,m):
                key=min(i,j),max(i,j),tuple(sorted(tuple(sorted(e)) for e in m))
                source.append(s)
                dest.append(self.index[key])
                sign.append(1 if i<j else -1)
            give(i,j,m)
            give(perm[i],perm[j],[(perm[x],perm[y]) for x,y in m])
            d={x:y for e in m for x,y in (e,e[::-1])}
            if (a,b)==(i,j) or d.get(a)==b:continue
            kept=[e for e in m if a not in e and b not in e]+[(a,b)]
            if i in (a,b):
                give(d[a if i==b else b],j,kept)
            elif j in (a,b):
                give(i,d[a if j==b else b],kept)
            else:give(i,j,kept+[(d[a],d[b])])
        return tuple(np.array(q) for q in (source,dest,sign))

    def apply(self,array,word,mod=None):
        current=array.copy()
        for gate in word:
            source,dest,sign=self.gates[gate]
            result=np.zeros_like(current)
            np.add.at(result,dest,current[source]*sign[:,None])
            current=result if mod is None else result%mod
        return current

    def image(self,word):
        return self.apply(np.eye(len(self.basis),dtype=np.int64),word)


def modspace(a,p):
    # Canonical row echelon for the columns of a over F_p (small dimensions).
    a=a.T.copy()%p
    row=0
    for col in range(a.shape[1]):
        cand=np.flatnonzero(a[row:,col])
        if not len(cand):continue
        idx=row+cand[0];a[[row,idx]]=a[[idx,row]]
        a[row]=a[row]*pow(int(a[row,col]),-1,p)%p
        factors=a[:,col].copy();factors[row]=0
        a=(a-factors[:,None]*a[row])%p
        row+=1
        if row==len(a):break
    return a[:row].T


def find(k,maxdepth=16,maxstates=3000):
    rng=Random(439)
    model=Signed(k)
    layers=matchings(tuple(range(k)))
    size=len(model.basis)
    p=1009
    first=layers[0]
    rows=modspace(model.image(first),p)
    print('width',k,'dimension',size,'after matching',rows.shape[1],flush=True)
    candidates=[(rows,(first,))]
    for depth in range(2,maxdepth+1):
        result={}
        score=rows.shape[1]
        for old,seq in candidates:
            for layer in layers:
                if layer==seq[-1]:continue
                q=modspace(model.apply(old,layer,p),p)
                n=q.shape[1]
                if n>score:continue
                if n<score:result={};score=n
                result.setdefault(q.tobytes(),(q,seq+(layer,)))
                if n==0:
                    print('zero candidate',seq+(layer,),flush=True)
                    ex=model.apply(np.eye(size,dtype=object),[e for L in seq+(layer,) for e in L])
                    print('EXACT',not np.any(ex),flush=True);return
        print('depth',depth,'best rank',score,'spaces',len(result),flush=True)
        candidates=list(result.values())
        if len(candidates)>maxstates:candidates=rng.sample(candidates,maxstates)
        rows=candidates[0][0]


if __name__=='__main__':
    import sys
    find(int(sys.argv[1]))
