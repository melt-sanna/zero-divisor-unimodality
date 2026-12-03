"""Direct lattice audit, starting from explicit independent bases."""
from itertools import combinations
from math import comb
from fractions import Fraction

def subs(n,k):
    return [sum(1<<i for i in s) for s in combinations(range(n),k)]

def audit(n,r,blocks):
    stressed=[sum(1<<i for i in s) for s in blocks]
    assert all((a&b).bit_count()<=r-2 for a,b in combinations(stressed,2))
    bases=[s for s in subs(n,r) if not any(s&h==s for h in stressed)]
    # Rank of a subset follows from the bases; enumerate closures via
    # intersections of closed hyperplanes found by extending independent sets.
    def closure(ind):
        growing=0
        for basis in bases:
            if ind&basis==ind:
                growing |= basis^ind
        return ((1<<n)-1)^growing
    ranks={closure(s):k for k in range(r) for s in subs(n,k)}
    top=(1<<n)-1
    ranks[top]=r
    flats=sorted(ranks,key=ranks.get)
    mu={}
    qs={}
    for F in flats:
        j=ranks[F]
        below=[G for G in flats if G!=F and G&F==G]
        mu[F,F]=1
        for G in reversed(below):
            mu[G,F]=-sum(mu[G,K] for K in below if G&K==G)
        proper=[0]*(j+1)
        for G in below:
            for k,value in enumerate(qs[G]):
                proper[j-ranks[G]+k]+=abs(mu[G,F])*value
        qs[F]=([proper[j-k]-proper[k] for k in range((j-1)//2+1)] if j else [1])
    actual=proper[:]
    for i,v in enumerate(qs[top]):
        actual[i]+=v
    hs=[F.bit_count() for F in flats if ranks[F]==r-1]
    def uniform(i):
        return comb(n,i)*comb(n-i-1,n-r)
    predicted=[]
    for i in range(r//2+1):
        v=uniform(i)-sum(comb(h,i)*comb(h-i-1,h-r) for h in hs if h>=r)
        if 2*i==r:
            v+=sum(Fraction(comb(h,r-1)*comb(r-1,i)*(h-r+1),(h-i)*(h-i+1)) for h in hs)
        predicted.append(v)
    assert actual==[predicted[min(i,r-i)] for i in range(r+1)]
    assert all(actual[i]**2>actual[i-1]*actual[i+1] for i in range(1,r))
    print(f"rank {r}, size {n}, stressed sizes {[len(h) for h in blocks]}, {len(flats)} flats: {actual}")

audit(12,4,[range(11)])
audit(10,4,[range(7),[0,1,7,8,9]])
audit(9,6,[range(8)])
audit(9,6,[range(7),[0,1,2,3,7,8]])
audit(10,5,[range(8),[0,1,2,8,9]])
