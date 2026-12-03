"""Exact flat counts and inverse invariants for two disjoint projective deletions."""
from collections import defaultdict
from functools import cache
from itertools import accumulate
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from flag_inverse import compositions, gaps, invariants
from truncated_products import gaussian


gauss = cache(gaussian)


def flat_spans(q, r, a, b):
    # Delete all points of an a-space and the complement of a hyperplane
    # in a disjoint b-space. A missing chart is encoded as b=0.
    if not r:
        return True
    if r == a or r == b:
        return False
    return not (q == 2 and r == 2 and a == b == 1)


@cache
def avoiding(q, r, a, b, k):
    """k-spaces avoiding both specified disjoint subspaces of dimensions a,b."""
    if k<0 or k>r-max(a,b):
        return 0
    total=0
    for i in range(min(a,k)+1):
        for j in range(min(b,k-i)+1):
            mu=(-1)**(i+j)*q**(i*(i-1)//2+j*(j-1)//2)
            total+=mu*gauss(a,i,q)*gauss(b,j,q)*gauss(r-i-j,k-i-j,q)
    return total


@cache
def subflats(q, typ, h):
    r,a,b=typ
    counts=defaultdict(int)
    for i in range(min(a,h)+1):
        for j in range(min(b,h-i)+1):
            lifts=gauss(a,i,q)*avoiding(q,r-i-j,a-i,b-j,h-i-j)
            all_j=gauss(b,j,q)
            in_h=gauss(b-1,j,q) if b else 1
            for tag,choices in ((0,in_h),(j,all_j-in_h)):
                if lifts and choices and flat_spans(q,h,i,tag):
                    counts[h,i,tag]+=lifts*choices
    return dict(counts)


@cache
def inverse_row(q, typ):
    # Aggregate the Mobius function with a fixed top and specified bottom type.
    row={typ:1}
    for h in range(typ[0]):
        for sub,number in subflats(q,typ,h).items():
            for lower,mu in inverse_row(q,sub).items():
                row[lower]=row.get(lower,0)-number*mu
    return row


@cache
def inverse_polys(q,typ):
    r=typ[0]
    if not r:
        return (1,), (1,)
    c=[0]*(r+1)
    for lower,mu in inverse_row(q,typ).items():
        if lower==typ:
            continue
        corank=r-lower[0]
        value=mu*(-1)**corank
        assert value>=0
        for i,v in enumerate(inverse_polys(q,lower)[0]):
            c[corank+i]+=value*v
    y=tuple(c[max(i,r-i)] for i in range(r+1))
    ikl=tuple(y[i]-c[i] for i in range((r+1)//2))
    assert min(ikl)>=0
    return ikl,y


@cache
def flag_count(q,typ,ranks):
    if not ranks:
        return 1
    return sum(n*flag_count(q,sub,ranks[:-1]) for sub,n in subflats(q,typ,ranks[-1]).items())


def binary_direct(r,a,b):
    """Small-size check directly spans all surviving vector subsets by adding atoms."""
    mask_a=(1<<a)-1
    mask_b=((1<<b)-1)<<a
    points=[p for p in range(1,1<<r)
            if p & ~mask_a and not (b and not p & ~mask_b and p & (1<<(a+b-1)))]
    if not flat_spans(2,r,a,b):
        return
    spaces={frozenset({0})}
    for p in points:
        spaces.update([s.union(v^p for v in s) for s in spaces if p not in s])
    by_dim=[[v for v in spaces if len(v)==1<<h] for h in range(r+1)]
    for word in compositions(r):
        ranks=tuple(accumulate(word[:-1]))
        counts={frozenset({0}):1}
        for h in ranks:
            counts={s:sum(n for sub,n in counts.items() if sub<=s) for s in by_dim[h]}
        assert sum(counts.values())==flag_count(2,(r,a,b),ranks)


if __name__ == "__main__":
    for r in range(1,6):
        for a in range(r+1):
            for b in range(r-a+1):
                binary_direct(r,a,b)
    print("All binary deletion types through ambient rank 5: every flag checked from vectors.")
    typ=(10,3,7)
    ikl,y=inverse_polys(2,typ)
    assert ikl[:4]==(30307166191616,4194859712512,609014784,89280) and not any(ikl[4:])
    assert tuple(invariants(10,lambda ranks:flag_count(2,typ,ranks))[1])==y
    print("Published rank-10 inverse KL:",ikl)
    print("Rank-10 inverse Z:",y)
    print("Inverse-Z half-row LC gaps:",gaps(y)[:5])
