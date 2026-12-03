"""Inverse Z for the dual of a rank-two matroid with specified parallel classes."""
from theta import B,cycle_q,mul,theta
from itertools import combinations
from math import comb

def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0
def inverse_z(classes):
    n=sum(classes);r=n-2
    cross=sum(x*y for x,y in combinations(classes,2))
    s=[choose(n,d)-n*choose(n-1,d-1)+cross*choose(n-2,d-2) for d in range(n+1)]
    s[0]-=1
    for l in classes:
        for d,x in enumerate(B(l)):s[d]+=x
        for d,x in enumerate(mul(B(l),cycle_q(n-l))):s[d+1]+=x
    return [s[max(k,r-k)+2] for k in range(r+1)]
def parts(n,low=1):
    if not n:
        yield ()
    for x in range(low,n+1):
        for tail in parts(n-x,x):yield (x,)+tail
if __name__=='__main__':
    ncheck=0
    for n in range(3,31):
        for c in parts(n):
            if len(c)<2 or n-max(c)<2:continue
            row=inverse_z(c);assert min(row)>0
            assert all(b*b>a*d for a,b,d in zip(row,row[1:],row[2:])),c
            if len(c)==3:assert row==theta(c)
            ncheck+=1
    print('all dual rank-two parallel class partitions through size 30:',ncheck)
