"""Upper-half flat sum for a theta graph, with integer coefficient arithmetic."""
from math import comb
from functools import cache
from itertools import combinations_with_replacement

@cache
def B(n):
    return [0]+[(d-1)*comb(n,d) for d in range(1,n+1)]
@cache
def A(n):
    return [d*comb(n,d) for d in range(n+1)]
@cache
def cycle_q(n):
    return [(n-1-2*k)*comb(n,k)//(k+1) for k in range(n//2)]
def mul(p,q):
    a=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        if x:
            for j,y in enumerate(q):a[i+j]+=x*y
    return a
def theta(lengths):
    n=sum(lengths);r=n-2
    b=[B(l) for l in lengths];a=[A(l) for l in lengths]
    p=mul(mul(a[0],a[1]),a[2]);v=mul(mul(b[0],b[1]),b[2])
    p=[x-y for x,y in zip(p,v)]
    for i,l in enumerate(lengths):
        for j,x in enumerate(mul(b[i-1],b[i-2])):p[j]+=x
        for j,x in enumerate(mul(b[i],cycle_q(n-l))):p[j+1]+=x
    return [p[2+max(k,r-k)] for k in range(r+1)]
if __name__=='__main__':
    count=0
    for ls in combinations_with_replacement(range(1,61),3):
        if sum(ls)>60:continue
        a=theta(ls)
        assert min(a)>0 and all(y*y>x*z for x,y,z in zip(a,a[1:],a[2:])),ls
        count+=1
    print('strict ordinary log-concavity, sum of lengths <= 60:',count)
    print('(3,4,5):',theta((3,4,5)))
