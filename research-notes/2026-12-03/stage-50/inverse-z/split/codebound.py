"""Upper-bound every constant-weight code size before testing inverse-Z gaps."""
from functools import cache
from compute import C,one,uni
from codeblocks import nearest
from random import Random
@cache
def bound(n,h,t):
    # Use Johnson recursion in both shortening directions, plus Plotkin bound.
    d=h-t
    h=min(h,n-h)
    t=h-d
    if t<0:return 1
    if d==1:return C(n,h)
    z=C(n,t+1)//C(h,t+1)
    if h*h>n*t:z=min(z,n*(h-t)//(h*h-n*t))
    if h+t>0:z=min(z,n*bound(n-1,h-1,t-1)//h)
    if n<=90:z=min(z,n*bound(n-1,h,t)//(n-h))
    return z
if __name__=="__main__":
    passes=0
    first=None
    rng=Random(186208)
    for _ in range(6000):
        r=rng.randrange(4,60)
        n=r+rng.randrange(2,80)
        a=rng.randrange((r+1)//2,r)
        h=rng.randrange(a+1,n-r+a)
        t=2*a-r
        L=bound(n,h,t)
        for j in range(min(h-t-1,(n-t-1)//2)+1):
            b=t+1+2*j
            family=sum(C(b,i)*C(n-b,h-i) for i in range(t+1+j,min(b,h)+1))
            if family:L=min(L,C(n,h)//family)
        u=uni(r,n)
        p=one(r,a,h,n-h)
        d=[b-x for b,x in zip(p,u)]
        bad=None
        for i in range(1,r//2+1):
            A=d[i]*d[i]-d[i-1]*d[i+1]
            B=2*u[i]*d[i]-u[i-1]*d[i+1]-d[i-1]*u[i+1]
            G=u[i]**2-u[i-1]*u[i+1]
            for k in nearest(A,B,L):
                if (A*k+B)*k+G<=0 or u[i]+k*d[i]<=0:
                    bad=(r,n,a,h,L,k,i)
                    break
            if bad:break
        if bad:
            if first is None:first=bad
        else:passes+=1
    print("Exact homogeneous code upper-bound certifications:",passes,"of 6000; first unresolved",first)

