"""Exact alternating-pencil search using Kronecker substitution for clique polynomials."""
import functools
import itertools
import random
import sys

def adjacent(n, form):
    count = 2**n
    rows = [[0]*count for _ in range(n)]
    for i in range(n):
        for v in range(1,count):
            bit=v&-v
            rows[i][v]=rows[i][v^bit]^form[i][bit.bit_length()-1]
    adj=[]
    for v in range(1,count):
        mask=0
        for u in range(1,count):
            value=0
            for i in range(n):
                if v>>i&1: value ^= rows[i][u]
            if value: mask |= 1<<(u-1)
        adj.append(mask)
    return adj

def spectrum(adj):
    digits=len(adj)+1
    @functools.lru_cache(maxsize=400000)
    def rec(mask):
        if not mask: return 1
        bit=mask&-mask
        rest=mask^bit
        return rec(rest)+(rec(rest & adj[bit.bit_length()-1])<<digits)
    packed=rec((1<<len(adj))-1)
    a=[]
    mod=(1<<digits)-1
    while packed:
        a.append(packed&mod); packed>>=digits
    rec.cache_clear()
    return a

def check(n,w,f,tag):
    a=spectrum(adjacent(n,f))
    for k in range(2,len(a)-1):
        if a[k-1]*a[k+1] > a[k]**2:
            t=2**w
            while t*a[k+1]<=a[k]: t*=2
            if t*a[k]<a[k-1]:
                print('WITNESS',tag,n,w,t,k,f,a,flush=True)
                return True
            print('dip',tag,k,round(a[k]/a[k+1],3),round(a[k-1]/a[k],3),flush=True)
    return False

if __name__=='__main__':
    n,w,trials,seed=map(int,sys.argv[1:])
    rng=random.Random(seed)
    for j in range(trials):
        f=[[0]*n for i in range(n)]
        for i,k in itertools.combinations(range(n),2):
            f[i][k]=f[k][i]=rng.randrange(2**w)
        if check(n,w,f,j): break
        print('done',j,flush=True)
