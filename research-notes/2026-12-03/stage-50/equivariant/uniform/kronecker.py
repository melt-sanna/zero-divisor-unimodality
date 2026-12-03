"""Kronecker tests in Rep(S_n) using exact class scalar products."""
from functools import cache
from math import comb,factorial,prod
from collections import Counter
import sys


def partitions(n,bound=None):
    if not n:
        yield ()
        return
    for a in range(min(n,bound or n),0,-1):
        for tail in partitions(n-a,a):
            yield (a,)+tail


@cache
def removals(lam,m):
    size=len(lam)
    beta=[v+size-j-1 for j,v in enumerate(lam)]
    out=[]
    for j,v in enumerate(beta):
        if v<m or v-m in beta:
            continue
        moved=sorted(beta[:j]+[v-m]+beta[j+1:],reverse=True)
        target=tuple(w-size+i+1 for i,w in enumerate(moved) if w-size+i+1)
        height=sum(v-m<b<v for b in beta)
        out.append(((-1)**height,target))
    return out


@cache
def character(lam,mu):
    if not mu:
        return int(not lam)
    return sum(s*character(t,mu[1:]) for s,t in removals(lam,mu[0]))


def terms(r,n,i):
    if n==r:
        return [(2,)*j+(1,)*(r-2*j) for j in range(i+1)]
    return ([(n-r+1,)+(2,)*j+(1,)*(r-1-2*j) for j in range(i+1) if r>=2*j+1] +
            [(n-r+2,)+(2,)*j+(1,)*(r-2-2*j) for j in range(i) if r>=2*j+2])


def verify(n):
    parts=list(partitions(n))
    table=[[character(lam,mu) for mu in parts] for lam in parts]
    idx={p:i for i,p in enumerate(parts)}
    fact=factorial(n)
    sizes=[fact//prod(a**m*factorial(m) for a,m in Counter(p).items()) for p in parts]
    adj=component=0
    for r in range(2,n+1):
        cs=[]
        for i in range(r//2+1):
            ts=terms(r,n,i)
            v=[sum(table[idx[t]][h] for t in ts) for h in range(len(parts))]
            dim=comb(n,i)*comb(n-i-1,r-i-1) if n>r else comb(n,i)
            assert v[-1]==dim
            cs.append(v)
        # For the left half r odd, a step ending at its central pair is automatic
        # by equivariant unimodality, as is every interval crossing the middle.
        for i in range(1,r//2):
            for j in range(i,r//2):
                delta=[(a*b-c*d)*size for a,b,c,d,size in
                       zip(cs[i],cs[j],cs[i-1],cs[j+1],sizes)]
                for lam,chi in zip(parts,table):
                    v,rem=divmod(sum(x*y for x,y in zip(delta,chi)),fact)
                    assert not rem
                    if v<0:
                        raise AssertionError((n,r,i,j,lam,v))
                adj+=1
                component+=len(parts)
    character.cache_clear()
    removals.cache_clear()
    return adj,component


if __name__=='__main__':
    for n in range(2,int(sys.argv[1])+1):
        a,b=verify(n)
        print('n',n,'nonautomatic adjacent tensor differences',a,'irreducible multiplicities',b,flush=True)
