"""Adjoin one rank-two alternating coordinate to the non-log-concave example."""
from blocks import rep,glue
from packed import adjacent
from native import spectrum
import itertools
f=glue([rep(1,0),rep(2,3)])
seen=set()
tested=0
for p,q in itertools.combinations(range(1,64),2):
    if q>p^q: continue
    m=[[f[i][j] | (4 * (((p>>i)&(q>>j)^(q>>i)&(p>>j))&1))
        for j in range(6)] for i in range(6)]
    a=spectrum(adjacent(6,m))
    tested+=1
    if tuple(a) in seen:continue
    seen.add(tuple(a))
    for k in range(2,len(a)-1):
        if a[k-1]*a[k+1]<=a[k]**2:continue
        t=8
        while t*a[k+1]<=a[k]:t*=2
        print('dip',p,q,k,a[k]/a[k+1],a[k-1]/a[k],flush=True)
        if t*a[k]<a[k-1]:
            print('WITNESS',t,m,a);quit()
print('tested',tested,'distinct',len(seen))
