from fractions import Fraction
from collections import defaultdict

def partitions(n,m=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n,m or n),1-1,-1):
        for rest in partitions(n-a,a): yield (a,)+rest

def degree(p,q=2):
    n=sum(p)
    num=q**sum(i*v for i,v in enumerate(p))
    for j in range(1,n+1): num*=q**j-1
    den=1
    for i,row in enumerate(p):
        for j in range(row):
            hook=row-j+sum(1 for r in p[i+1:] if r>j)
            den*=q**hook-1
    assert num%den==0
    return num//den

for n in range(5,8):
    ds=defaultdict(list)
    for p in partitions(n): ds[degree(p)].append(p)
    print(f'n={n} unipotent degrees:')
    for d,ps in sorted(ds.items()): print(d,ps)
    print('unipotent degree collisions:',[(d,p) for d,p in ds.items() if len(p)>1])
