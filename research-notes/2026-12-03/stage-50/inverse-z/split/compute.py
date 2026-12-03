"""Polynomial-time exact inverse Z for one split inequality and compatible collections."""
from math import comb
from functools import cache

def C(n,k):
    return comb(n,k) if 0<=k<=n else 0

@cache
def uni(r,n):
    return tuple(C(n,min(i,r-i))*C(n-min(i,r-i)-1,r-min(i,r-i)-1) for i in range(r+1))

@cache
def iq(a,h):
    return tuple(uni(a,h)[i]-C(h,a-i)*C(h-a+i-1,i-1) for i in range((a-1)//2+1))

@cache
def one(R,a,h,d):
    # Proper flats of Tr_R(U_(a,h) + B_d), evaluated at powers >=R/2.
    p=[0]*(R+1)
    for x in range(a+1):
        for y in range(min(d,R-1-x)+1):
            r=R-x-y
            if x==a:
                mu=C(d-y-1,r-1)
                count=C(d,y)
                q=iq(a,h)
            else:
                # Divide the OS polynomial of U_(a-x,h-x) by 1+t, then convolve.
                mu=sum(C(h-x-1,j)*C(d-y,r-1-j) for j in range(a-x))
                count=C(h,x)*C(d,y)
                q=(1,)
            for i,term in enumerate(q):
                p[r+i]+=mu*count*term
    return tuple(p[max(i,R-i)] for i in range(R+1))

def many(r,n,blocks):
    base=uni(r,n)
    y=list(base)
    for a,h,count in blocks:
        single=one(r,a,h,n-h)
        for i in range(r+1):
            y[i]+=count*(single[i]-base[i])
    return y

def check(y):
    return all(v>0 for v in y) and all(v*v>u*w for u,v,w in zip(y,y[1:],y[2:]))

if __name__=="__main__":
    from random import Random
    gen=Random(551)
    tests=0
    for _ in range(3500):
        r=gen.randrange(3,25)
        a=gen.randrange(1,r)
        h=a+gen.choice([1,2,5,20,101,1000,10**5])
        d=r-a+gen.choice([1,2,10,100,1000,10**5])
        y=one(r,a,h,d)
        assert check(y),(r,a,h,d)
        tests+=1
    print("Exact one-block tests passed:",tests)
    tests=0
    # Disjoint blocks, pairwise ranks sum to at least r, hence compatible.
    for _ in range(2000):
        r=gen.randrange(4,19)
        small=gen.randrange(1,r-1)
        h=small+gen.choice([1,2,50,1000,10**5])
        blocks=[(small,h,1)]
        n=h+gen.randrange(3)
        for j in range(gen.randrange(1,6)):
            a=gen.randrange(max(r-small,(r+1)//2),r)
            h=a+gen.choice([1,2,10,100,500])
            count=gen.choice([1,2,5,20])
            blocks.append((a,h,count))
            n+=h*count
        y=many(r,n,blocks)
        assert check(y),(r,n,blocks)
        tests+=1
    print("Exact compatible multiblock tests passed:",tests)
