"""Bounded search of connected pure skew shapes via Kreweras determinants."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
import json
import random
import sys
from flint import fmpz_mat

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"width"))
from exact import ideals,test


def cells(lam,mu):
    return [(i,j) for i in range(len(lam)) for j in range(mu[i],lam[i])]


def pointed(lam,mu):
    return all(a>b for a,b in zip(lam,mu)) and all(lam[i+1]>mu[i] for i in range(len(lam)-1))


def kreweras(lam,mu,m):
    r=len(lam)
    entries=[]
    for i,a in enumerate(lam):
        for j,b in enumerate(mu):
            k=a-b-i+j
            entries.append(comb(m+a-b,k) if 0<=k<=m+a-b else 0)
    return int(fmpz_mat(r,r,entries).det())


def numerator(lam,mu):
    # Compute all n+1 terms, with no use of palindromic extension.
    n=sum(lam)-sum(mu)
    a=[kreweras(lam,mu,m) for m in range(n+1)]
    signed=[(-1)**j*comb(n+1,j) for j in range(n+1)]
    w=[sum(signed[i]*a[k-i] for i in range(k+1)) for k in range(n+1)]
    while not w[-1]:w.pop()
    return tuple(w)


def validate():
    count=0
    for r in range(1,4):
        sides=list(combinations_with_replacement(range(5),r))
        for a in sides:
            for b in sides:
                l,m=a[::-1],b[::-1]
                if m[-1] or not pointed(l,m):continue
                points=cells(l,m)
                if len(points)>10:continue
                pre=[sum(1<<j for j,(u,v) in enumerate(points) if (u,v) in ((x-1,y),(x,y-1))) for x,y in points]
                assert ideals(pre)==numerator(l,m),(l,m)
                count+=1
    print("independent full coefficient checks",count,flush=True)


def profiles(r,w):
    for mask in range(1<<(r-1)):
        breaks=[i for i in range(1,r) if mask>>(i-1)&1]
        starts=[0]+breaks
        ends=breaks+[r]
        # Last cell of each constant outer run has equal row+column.
        l=tuple(w+ends[0]-b for a,b in zip(starts,ends) for _ in range(a,b))
        # First cell of each constant inner run has equal row+column.
        m=tuple(starts[-1]-a for a,b in zip(starts,ends) for _ in range(a,b))
        yield l,m


def check(l,m):
    t=cells(l,m);s=set(t)
    lows={a+b for a,b in s if (a-1,b) not in s and (a,b-1) not in s}
    highs={a+b for a,b in s if (a+1,b) not in s and (a,b+1) not in s}
    assert len(lows)==len(highs)==1
    w=numerator(l,m)
    assert w==w[::-1] and len(w)-1==len(t)-(max(highs)-min(lows)+1)
    if not test(w):
        Path(__file__).with_name("candidate.json").write_text(json.dumps(dict(lam=l,mu=m,w=w)))
        raise RuntimeError((l,m))


def main():
    validate()
    total=0;maxsize=0
    for r in range(1,6):
        for w in range(1,8):
            profiles_r=list(profiles(r,w))
            for l,_ in profiles_r:
                for _,m in profiles_r:
                    if not pointed(l,m):continue
                    check(l,m)
                    total+=1
                    maxsize=max(maxsize,sum(l)-sum(m))
    print("exhaustive normalized connected pure skew diagrams, rows<=5, columns<=7",total,maxsize,flush=True)
    rng=random.Random(902741)
    chosen=set()
    while len(chosen)<60:
        r=rng.randint(7,12); w=rng.randint(8,16)
        pairs=list(profiles(r,w))
        l,_=rng.choice(pairs);_,m=rng.choice(pairs)
        n=sum(l)-sum(m)
        if 73<=n<=100 and pointed(l,m):chosen.add((l,m))
    for l,m in sorted(chosen):check(l,m)
    print("distinct random pure diagrams of size 73..100",len(chosen),min(sum(l)-sum(m) for l,m in chosen),max(sum(l)-sum(m) for l,m in chosen),flush=True)

if __name__=="__main__":main()
