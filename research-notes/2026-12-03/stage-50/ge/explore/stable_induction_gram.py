from itertools import combinations,product
from collections import Counter
from fractions import Fraction


from induction import match
from sympy import Matrix

p=[1,12,1,5,5,85,5,8,9,5,2,9,1,8,4]
# Integer entries of the doubled Gram at the first two complementary positions.
free_entries=iter([(2205,-87),(24628,21173),(4641,2843),(-711,-714),(384,192),
                   (630,156),(350,-188),(-328,1363),(2615,20986),(-156,-142),
                   (3581,787),(-92,234),(22238,605),(1970,491),(-47,-289)])
for i,j in combinations(range(6),2):
    h=[Counter() for _ in range(4)]
    for m,w in zip(match(range(6)),p):
        for s in product(*m):
            h[(i in s)+2*(j in s)][tuple(sorted(set(s)-{i,j}))]+=w
    poly=Counter()
    for k,l,sign in [(1,2,1),(0,3,-1)]:
        for a,x in h[k].items():
            for b,y in h[l].items():
                poly[tuple(sorted(a+b))]+=sign*x*y
    mons=list(combinations(sorted(set(range(6))-{i,j}),2))
    g=Matrix.zeros(6)
    free=[]
    for a,b in combinations(range(6),2):
        key=tuple(sorted(mons[a]+mons[b]))
        if len(set(key))==4: free.append((a,b))
        else: g[a,b]=g[b,a]=poly[key]
    for a,k in enumerate(mons): g[a,a]=2*poly[tuple(sorted(k+k))]
    u,v=next(free_entries)
    total=poly[tuple(sorted(set(range(6))-{i,j}))]
    for (a,b),s in zip(free,[u,v,total-u-v]):
        g[a,b]=g[b,a]=s
    actual=Counter()
    for a,b in product(range(6),repeat=2):
        actual[tuple(sorted(mons[a]+mons[b]))]+=g[a,b]
    assert all(actual[k]==2*poly[k] for k in actual.keys()|poly.keys())
    dets=[g[:k,:k].det() for k in range(1,7)]
    assert min(dets)>0
    print((i,j), 'smallest leading principal determinant:',min(dets))
