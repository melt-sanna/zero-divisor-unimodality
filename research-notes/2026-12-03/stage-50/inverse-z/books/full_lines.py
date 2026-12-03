"""Check the symmetric-function formula against the two flat sectors."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb,prod


def formula(pages):
    n=len(pages)
    es=[1]
    for a in pages:
        es=[x+y*(a-1) for x,y in zip(es+[0],[0]+es)]
    out=[0]*(n+2)
    for s,w in enumerate(es):
        for i in range(s+2):
            for j in range(n-s+1):
                out[i+j]+=w*comb(s,min(i,s+1-i))*comb(n-s,j)
    return tuple(out)


@cache
def sectors(pages):
    n=len(pages)
    rank=n+1
    c=[0]+[prod(pages)*comb(n,j) for j in range(n+1)]
    for h in range(n):
        for subset in combinations(pages,h):
            for j,a in enumerate(sectors(subset)[1]):
                c[n-h+j]+=a
    y=tuple(c[max(i,rank-i)] for i in range(rank+1))
    return y,tuple(y[i]-c[i] for i in range((rank-1)//2+1))


if __name__=='__main__':
    checked=0
    for n in range(9):
        for pages in combinations_with_replacement([1,2,3,7],n):
            y=formula(pages)
            assert y==sectors(pages)[0]
            assert all(y[i]**2>y[i-1]*y[i+1] for i in range(1,n+1))
            checked+=1
    print('Full formula agrees with flat sectors; strict internal gaps:',checked,'page multisets.')
