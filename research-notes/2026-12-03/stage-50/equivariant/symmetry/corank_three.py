from codual import *
from groups import lattice, flat_flags, bdim, affine_group, check as groupcheck
def representative(l,blocks):
    n=l*sum(j for j,p in blocks)
    g=[None]*n
    b=0
    for j,p in blocks:
        perm=[]
        for v in p:
            first=len(perm)
            perm.extend(first+(i+1)%v for i in range(v))
        for z in range(j):
            for a in range(l):
                g[l*(b+z)+a]=l*(b+(z+1)%j)+(perm[a] if z==j-1 else a)
        b+=j
    return g
def unif(l,m):
    c=3
    n=l*m
    r=n-c
    full=(1<<n)-1
    ms=[((1<<l)-1)<<(j*l) for j in range(m)]
    @cache
    def rank(s):return s.bit_count()-c+min(c,sum(bool((full^s)&t) for t in ms))
    flats=lattice(n,r,rank)
    cls,A,order=wreath(l,m)
    cs=[flat_flags(flats,r,representative(l,v)) for v in cls]
    gp=sp.Matrix([[v[i]*v[j]-v[i-1]*v[j+1] for i in range(1,r) for j in range(i,r-i+1)] for v in cs])
    prod=A*gp
    assert all(z>=0 and z%order==0 for z in prod)
    print("dual rank-three parallel uniform",l,m,"rank",r,"flats",len(flats),"classes",len(cls),"gaps",prod.cols,flush=True)

def pointed_fano(k):
    from itertools import permutations
    vs=[1]*k+list(range(2,8))
    n=len(vs)
    r=n-3
    @cache
    def rank(s):return s.bit_count()-3+bdim(v for i,v in enumerate(vs) if not s>>i&1)
    flats=lattice(n,r,rank)
    grp=[tuple(list(p)+[k+g[j]-1 for j in range(1,7)]) for g in affine_group(3,False) if g[0]==0 for p in permutations(range(k))]
    groupcheck("dual Fano with k="+str(k)+" copies at point 1",flats,r,grp)

if __name__=="__main__":
    for l,m in [(2,4),(2,5),(3,4),(2,6)]:unif(l,m)
    for k in [2,3,4,5]:pointed_fano(k)
