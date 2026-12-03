"""Full page-swap wreath product. Exact arrays; see accompanying proof."""
from functools import cache
from math import factorial
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"symmetry"))
from single import table,parts
from groups import flat_flags,lattice

def local(d,cy,keep):
    # P[u,i] is the signed permutation trace of all selected u-subsets,
    # with a second marked stable i-subset inside the first.
    p={(0,0):1}
    for c in cy:
        q=p.copy()
        for (u,i),v in p.items():
            if u+c>=d:continue
            a=(-1)**(c-1)*v
            for key in [(u+c,i),(u+c,i+c)]:q[key]=q.get(key,0)+a
        p=q
    # Uniform full-flat trace via the sign/standard exterior power formula.
    q={(0,0):1}
    for c in cy+(1,)*keep:
        qq=q.copy()
        for (i,j),v in q.items():
            if i+j+c>=d:continue
            a=(-1)**(c-1)*v
            for key in [(i+c,j),(i,j+c)]:qq[key]=qq.get(key,0)+a
        q=qq
    low=[sum((-1)**(d-1-i-j)*q.get((i,j),0) for j in range(d-i)) for i in range(d//2+1)]
    return p,[low[min(i,d-i)] for i in range(d+1)]

def rows(d,h,keep,r):
    cs=parts(h)
    loc=[local(d,c,keep) for c in cs]
    L=len(cs)
    tw=np.zeros((r//2+1,L),dtype=object)
    base=np.zeros((r//2+1,L,L),dtype=object)
    arr={(u,i):np.array([p.get((u,i),0) for p,f in loc],dtype=object) for u in range(d) for i in range(u+1)}
    for (u,i),v in arr.items():
        # Two pages displaced by a swap; the stable selected u-subsets on the
        # first page determine their entire two-page orbit.
        for extra in range(1+keep):
            k=2*u+extra
            if k>=r or (extra and u>=d-1):continue
            for z in range(extra+1):
                j=2*i+z
                if 2*j<=r:tw[j]+=(-1)**(r-1-k+u)*v
        for (w,j),v2 in arr.items():
            if i+j>r//2 or u+w>=r:continue
            term=v[:,None]*v2[None,:]
            base[i+j]+=(-1)**(r-1-u-w)*term
            if keep and max(u,w)<d-1 and u+w+1<r:
                for z in [0,1]:
                    if 2*(i+j+z)<=r:base[i+j+z]+=(-1)**(r-2-u-w)*term
        if u>=d-1 or u+d>=r:continue
        for j in range(min(d,r//2-i)+1):
            a=np.array([f[j] for p,f in loc],dtype=object)
            term=v[:,None]*a[None,:]
            base[i+j]+=(-1)**(r-1-d-u)*(term+term.T)
    return base,tw

def direct():
    checks=0
    for d,h in [(2,3),(3,3),(3,4),(4,4)]:
        for keep in [0,1]:
            n=2*h+keep
            for r in range(2,2*d):
                def rank(s):
                    a=(s&((1<<h)-1)).bit_count()
                    b=(s>>h&((1<<h)-1)).bit_count()
                    e=(s>>(2*h))&1
                    return min(r,min(a,d)+min(b,d)-(a>=d and b>=d)+(e and max(a,b)<d))
                flats=lattice(n,r,rank)
                base,tw=rows(d,h,keep,r)
                def perm(mu):
                    a=[]
                    for j in mu:
                        i=len(a);a+=list(range(i+1,i+j))+[i]
                    return a
                for i,mu in enumerate(parts(h)):
                    q=perm(mu)
                    g=list(range(h,2*h))+q+([2*h] if keep else [])
                    assert np.array_equal(tw[:,i],flat_flags(flats,r,g)[:r//2+1])
                    checks+=1
                    for j,nu in enumerate(parts(h)):
                        g=q+[h+x for x in perm(nu)]+([2*h] if keep else [])
                        assert np.array_equal(base[:,i,j],flat_flags(flats,r,g)[:r//2+1])
                        checks+=1
    print("Direct fixed-flat checks",checks,flush=True)

def survey(d):
    total=0;cases=0
    for h in range(d,4*(d-1)+1):
        T=np.vectorize(int,otypes=[object])(np.array(table(h).tolist(),dtype=object))
        order=factorial(h)
        for r in range(2,2*d):
            for keep in (0,1):
                B,S=rows(d,h,keep,r)
                cases+=1
                index=lambda z:min(z,r-z)
                for i in range(1,r):
                    for j in range(i,r-i+1):
                        p,q,a,b=map(index,(i,j,i-1,j+1))
                        g=B[p]*B[q]-B[a]*B[b]
                        if len(T)>75:
                            # Each floating dot product sums <232 integer products
                            # smaller than 2^40 and is therefore exact.
                            from sympy import prevprime
                            M=1
                            Bnd=max(B[p,-1,-1]*B[q,-1,-1],B[a,-1,-1]*B[b,-1,-1])
                            assert len(T)<232 and 2*Bnd<2**59
                            acc=np.zeros(g.shape,dtype=np.int64)
                            prime=2**20
                            while M<=2*Bnd:
                                prime=int(prevprime(prime))
                                U=np.asarray(T%prime,dtype=np.float64)
                                V=np.asarray(g%prime,dtype=np.float64)
                                tmp=np.asarray(U@V,dtype=np.int64)%prime
                                res=np.asarray(tmp.astype(np.float64)@U.T,dtype=np.int64)%prime
                                res=res*pow(order**2,-1,prime)%prime
                                add=((res-acc%prime)*pow(M,-1,prime))%prime
                                acc+=M*add
                                M*=prime
                            base=np.where(acc>M//2,acc-M,acc)
                            assert np.all(np.abs(base)<=Bnd)
                        else:
                            num=T@g@T.T
                            assert np.all(num%(order**2)==0)
                            base=num//(order**2)
                        delta=T@(S[p]*S[q]-S[a]*S[b])
                        assert np.all(delta%order==0)
                        delta=delta//order
                        diagonal=base.diagonal()
                        assert base.min()>=0 and np.all(diagonal>=np.abs(delta)) and np.all((diagonal-delta)%2==0),(d,h,keep,r,i,j)
                        t=len(T)
                        total+=t*(t-1)//2+2*t
    print("d",d,"all h >=",d,"r=2..",2*d-1,"grids",cases,"irreducible gap checks",total,flush=True)
if __name__=="__main__":
    direct()
    for d in map(int,sys.argv[1:] or [2,3,4,5]):survey(d)
