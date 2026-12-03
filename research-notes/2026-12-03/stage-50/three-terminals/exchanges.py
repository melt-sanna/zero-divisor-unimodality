"""Three marked vertices with independent two-color exchange batches."""
import sys
from pathlib import Path
from functools import lru_cache
from itertools import permutations, product
from math import comb, factorial, prod
from random import Random
from fractions import Fraction
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from directed import circuit_counts, triangle_polynomial

W=1024
X=1<<W
rng=Random(580403)
perms=list(permutations(range(3)))


@lru_cache(maxsize=8192)
def triangle(a,h):
    p=0
    for c in reversed(triangle_polynomial(a,h)):
        p=(p<<W)+c
    return p


@lru_cache(maxsize=8192)
def linear_run(d,m):
    return prod(X+i for i in range(d,d+m))


def contract(mat):
    deg=[sum(mat[3*i:3*i+3]) for i in range(3)]
    assert all(deg[i]==sum(mat[i::3]) for i in range(3))
    f=[mat[1],mat[5],mat[6]]
    rev=[mat[3],mat[7],mat[2]]
    h=abs(f[0]-rev[0])
    a=tuple(sorted(map(min,f,rev)))
    p=triangle(a,h)
    for i in range(3):
        loops=mat[4*i]
        p*=linear_run(deg[i]-loops,loops)
    return p


def network(batches,extras,direct=False):
    mat=[0]*9
    for a,b in extras:
        mat[3*a+b]+=1
    arcs=list(extras)
    choices=[]
    ways=1
    for a,b,c,d,k,pooled in batches:
        # k copies of a->c and b->d, with either k disjoint or one pooled vertex.
        mat[3*a+c]+=k
        mat[3*b+d]+=k
        delta=[0]*9
        for u,v,s in ((a,c,-1),(b,d,-1),(a,d,1),(b,c,1)):
            delta[3*u+v]+=s
        if pooled:
            mult=[comb(k,j)**2*factorial(k)**2 for j in range(k+1)]
        else:
            mult=[comb(k,j) for j in range(k+1)]
        choices.append([(tuple(t*j for t in delta),weight) for j,weight in enumerate(mult)])
        ways*=sum(mult)
    ways*=prod(factorial(sum(mat[3*i:3*i+3])) for i in range(3))
    assert ways.bit_length()<W
    packed=0
    for settings in product(*choices):
        result=mat.copy()
        weight=1
        for change,amt in settings:
            result=[u+v for u,v in zip(result,change)]
            weight*=amt
        packed+=weight*contract(result)
    data=packed.to_bytes((packed.bit_length()+7)//8,'little')
    seq=[int.from_bytes(data[i:i+W//8],'little') for i in range(0,len(data),W//8)]
    assert sum(seq)==ways
    if direct:
        nxt=3
        for a,b,c,d,k,pooled in batches:
            for i in range(k):
                v=nxt if pooled else nxt+i
                arcs.extend([(a,v),(b,v),(v,c),(v,d)])
            nxt+=1 if pooled else k
        assert seq==circuit_counts(arcs)
    return seq


def build(groups,extra,complete):
    batches=[]
    extras=list(extra)
    for pair,perm,k,pooled in groups:
        a,b=pair,(pair+1)%3
        c,d=perm[a],perm[b]
        batches.append((a,b,c,d,k,pooled))
        # Complete the underlying permutation to ensure an Eulerian network.
        z=(b+1)%3
        if complete:
            extras.extend([(z,perm[z])]*k)
    return batches,extras


def main():
    counts=[0,0,0,0]
    high=Fraction(0)
    high_valley=Fraction(0)
    peak=0
    max_verts=0
    def check(groups,extra,brute=False,complete=True):
        nonlocal high,high_valley,peak,max_verts
        bs,es=build(groups,extra,complete)
        a=network(bs,es,brute)
        peak=max(peak,len(a)-1)
        max_verts=max(max_verts,3+sum(1 if pooled else k for _,_,_,_,k,pooled in bs))
        counts[0]+=1
        counts[1]+=brute
        counts[2]+=all((v,v) in es for v in range(3))
        lo=next(i for i,v in enumerate(a) if v)
        for j in range(lo+1,len(a)-1):
            val=Fraction(min(max(a[:j]),max(a[j+1:])),a[j])
            if val>1:
                raise RuntimeError(('valley',groups,extra,j,a))
            high_valley=max(high_valley,val)
            ratio=Fraction(a[j-1]*a[j+1],a[j]**2)
            if ratio>high:
                high=ratio
                witness=(groups,extra,complete,j,a[j-1:j+2])
                check.witness=witness
        if any(a[j-1]*a[j+1]>a[j]**2 for j in range(lo+1,len(a)-1)):
            counts[3]+=1
    for p in perms:
        for q in perms:
            check([(0,p,1,False),(1,q,1,False)],[],True)
    for p in perms:
        check([(1,p,2,True)],[],True)
        check([(1,p,2,False)],[],True)
        check([(1,p,1,False)],[(i,i) for i in range(3)],True)
    for p in perms:
        for k in (2,4,7):
            for pooled in (False,True):
                for baseline in (0,1):
                    check([(j,p,k,pooled) for j in range(3)],
                          [(i,(i+baseline)%3) for i in range(3)])
    for p in perms:
        for k in (2,5,9,13):
            for pooled in (False,True):
                check([(j,p,k,pooled) for j in range(3)],[],complete=False)
    for t in range(700):
        groups=[(rng.randrange(3),rng.choice(perms),rng.randint(1,5),bool(rng.randrange(2)))
                for _ in range(rng.randint(2,4))]
        extra=[]
        for _ in range(rng.randrange(4)):
            p=rng.choice(perms)
            extra.extend(enumerate(p))
        if t%3==0:
            extra.extend((i,i) for i in range(3))
        check(groups,extra)
    print('networks / direct checks / certified FVS exactly 3 / non-LC:',counts)
    print('largest circuit index:',peak,'largest vertex count:',max_verts)
    print('largest valley ratio:',float(high_valley),high_valley)
    print('largest adjacent product / center squared:',float(high), high)
    print('LC witness groups, extras, completed permutation batches, index, triple:',check.witness)


if __name__=='__main__':
    main()

