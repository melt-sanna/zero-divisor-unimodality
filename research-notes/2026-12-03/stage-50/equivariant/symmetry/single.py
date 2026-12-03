"""Exact character tables for a stressed hyperplane with its full product action."""
from functools import cache
from math import factorial,prod
from collections import Counter
from itertools import product
import sympy as sp

@cache
def parts(n,cap=None):
    if n==0:return [()]
    if cap is None:cap=n
    return [(a,)+tail for a in range(min(cap,n),0,-1) for tail in parts(n-a,a)]

@cache
def char(lam,mu):
    if not mu:return int(not lam)
    L=len(lam)
    beta=[a+L-i-1 for i,a in enumerate(lam)]
    ans=0
    k=mu[0]
    for i,b in enumerate(beta):
        z=b-k
        if z<0 or z in beta:continue
        bs=sorted(beta[:i]+[z]+beta[i+1:],reverse=True)
        new=tuple(t for j,v in enumerate(bs) if (t:=v-L+j+1))
        ans+=(-1)**sum(z<v<b for v in beta)*char(new,mu[1:])
    return ans

@cache
def uniform(r,mu):
    n=sum(mu)
    # sign for each chosen full collection of cycles, followed by hook on complement.
    from itertools import combinations
    out=[0]*(r+1)
    def visit(j,i,sgn,rest):
        if i>r//2:return
        if j==len(mu):
            hook=(n-r+1,)+(1,)*(r-i-1)
            out[i]+=sgn*char(hook,tuple(rest))
            return
        visit(j+1,i,sgn,rest+[mu[j]])
        visit(j+1,i+mu[j],sgn*(-1)**(mu[j]-1),rest)
    visit(0,0,1,[])
    return tuple(out[min(i,r-i)] for i in range(r+1))

@cache
def table(n):
    p=parts(n)
    return sp.Matrix([[char(lam,mu)*factorial(n)//prod(c**m*factorial(m) for c,m in Counter(mu).items()) for mu in p] for lam in p])

def test(r,h,d):
    ph,pd=parts(h),parts(d)
    T,S=table(h),table(d)
    chars=[]
    for u in ph:
        row=[]
        for v in pd:
            y=uniform(r,tuple(sorted(u+v,reverse=True)))
            q=uniform(r,u)
            row.append([a-q[i]+(char((h-r+2,)+(2,)*(r//2-1),u) if 2*i==r else 0) for i,a in enumerate(y)])
        chars.append(row)
    for i in range(1,r):
        for j in range(i,r):
            # Mirror swaps i,j to r-j,r-i.
            if i+j>r:continue
            gap=sp.Matrix([[v[i]*v[j]-v[i-1]*v[j+1] for v in row] for row in chars])
            coeff=T*gap*S.T
            assert all(z>=0 and z%(factorial(h)*factorial(d))==0 for z in coeff),(r,h,d,i,j,min(coeff))
if __name__=="__main__":
    ct=0
    for h in range(4,11):
        for d in range(2,6):
            for r in range(3,h+1):
                test(r,h,d)
                ct+=1
    print("All product-group checks passed on",ct,"single-hyperplane matroids.")
