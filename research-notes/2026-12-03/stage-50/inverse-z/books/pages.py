"""Projective spaces glued along a common subspace, followed by arbitrary truncation."""
from collections import Counter
from functools import cache
from itertools import product
from math import prod, comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from truncated_products import gaussian


def canonical(k,ds):
    ds=tuple(sorted(d for d in ds if d))
    if len(ds)<=1:
        return (k+sum(ds),())
    return k,ds


def subtypes(q,k,ds):
    # Group equal pages: choose how many extend by 0,1,...,d dimensions.
    assert tuple(sorted(ds)) == ds
    def allocations(d,n,start=0):
        if n==0:
            yield (),1
        else:
            for nxt in range(start,d+1):
                for tail,c in allocations(d,n-1,nxt):
                    yield (nxt,)+tail,c*n//(tail.count(nxt)+1)
    blocks = []
    for d,n in Counter(ds).items():
        blocks.append([(bs,mult*prod(gaussian(d,b,q) for b in bs))
                       for bs,mult in allocations(d,n)])
    for choices in product(*blocks):
        b=tuple(v for bs,mult in choices for v in bs)
        rem=tuple(d-i for d,i in zip(ds,b))
        for a in range(k+1):
            n=gaussian(k,a,q)*q**((k-a)*sum(b))*prod(m for bs,m in choices)
            yield canonical(a,b),canonical(k-a,rem),n


def moebius_exponent(typ):
    k,ds=typ
    return k*(k-1)//2+k*sum(ds)+sum(d*(d-1)//2 for d in ds)


@cache
def polynomials(q,k,ds):
    rank=k+sum(ds)
    if not rank:
        return (1,),(1,)
    if not ds:
        mu=q**(rank*(rank-1)//2)
        return ((mu,),tuple(gaussian(rank,i,q)*q**(comb(i,2)+comb(rank-i,2)) for i in range(rank+1)))
    c=[0]*(rank+1)
    for lower,upper,n in counts(q,k,ds):
        cr=upper[0]+sum(upper[1])
        if cr:
            w=n*q**moebius_exponent(upper)
            for j,v in enumerate(polynomials(q,*lower)[0]):
                c[cr+j]+=v*w
    y=tuple(c[max(i,rank-i)] for i in range(rank+1))
    ikl=tuple(y[i]-c[i] for i in range((rank+1)//2))
    assert ikl[0]==q**moebius_exponent((k,ds)) and min(ikl)>=0
    return ikl,y


@cache
def counts(q,k,ds):
    return tuple(subtypes(q,k,ds))


def all_truncations(q,k,ds):
    r=k+sum(ds)
    a=[[0]*(r+1) for h in range(r+1)]
    for lower,upper,n in counts(q,k,ds):
        h=lower[0]+sum(lower[1])
        for i,v in enumerate(polynomials(q,*lower)[1]):
            a[h][i]+=n*v
    partial=[0]*(r+1)
    for m in range(1,r+1):
        partial=[s-x for s,x in zip(a[m-1],partial)]
        yield tuple(partial[min(i,m-i)] for i in range(m+1))


if __name__=="__main__":
    total=0
    for q in (2,3,5,16,97):
        for k in (1,2,5,10):
            for ds in [(1,2),(2,3),(1,2,4),(3,3,3),(1,)*12]:
                last=None
                for last in all_truncations(q,k,ds):
                    assert min(last)>0 and all(b*b>a*c for a,b,c in zip(last,last[1:],last[2:])),(q,k,ds,last)
                    total+=1
                assert last==polynomials(q,k,ds)[1]
    print("Checked all truncations of projective joins in the test grid:",total)
