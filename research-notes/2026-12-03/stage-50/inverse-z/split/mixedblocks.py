"""Exact continuous quadratic optimization of all gaps on two subcode size boxes."""
from fractions import Fraction as F
from random import Random
from compute import one,uni
def box(r,n,aa,bb,M,N):
    u=uni(r,n)
    v,w=(one(r,a,h,n-h) for a,h in (aa,bb))
    v=[x-y for x,y in zip(v,u)]
    w=[x-y for x,y in zip(w,u)]
    for x,y in ((0,0),(M,0),(0,N),(M,N)):
        assert all(a+x*b+y*c>0 for a,b,c in zip(u,v,w))
    for i in range(1,r//2+1):
        def pol(p,q):return 2*p[i]*q[i]-p[i-1]*q[i+1]-p[i+1]*q[i-1]
        A=pol(v,v)//2
        B=pol(v,w)
        C=pol(w,w)//2
        D,E=pol(u,v),pol(u,w)
        G=pol(u,u)//2
        pts=[(0,0),(0,N),(M,0),(M,N)]
        if A>0:
            for y in (0,N):pts.append((F(-B*y-D,2*A),y))
        if C>0:
            for x in (0,M):pts.append((x,F(-B*x-E,2*C)))
        det=4*A*C-B*B
        if det:
            pts.append((F(B*E-2*C*D,det),F(B*D-2*A*E,det)))
        for x,y in pts:
            if 0<=x<=M and 0<=y<=N:
                gap=A*x*x+B*x*y+C*y*y+D*x+E*y+G
                assert gap>0,(r,n,aa,bb,M,N,x,y,i,gap)
if __name__=="__main__":
    rng=Random(93238)
    checks=0
    maxrank=0
    for _ in range(600):
        q=rng.choice([7,11,13,17,19,23,29,31,37,41,43])
        s=rng.randrange(5,q+1)
        j=rng.randrange(4,s)
        k=rng.randrange(2,j-1)
        c=rng.choice([0,1,3,9])
        h1,h2=c+s,c+j
        n=q*s+c
        a=rng.randrange(c+k,h1)
        b=rng.randrange(c+k,h2)
        top=2*min(a,b)-c-k+1
        if top<=max(a,b):continue
        r=rng.randrange(max(a,b)+1,top+1)
        M=q**(k-1)
        N=(q-1)*M
        cases=[(r,(a,h1),(b,h2)),(n-r,(n-h1-r+a,n-h1),(n-h2-r+b,n-h2))]
        for rank,aa,bb in cases:
            if rank>95:continue
            box(rank,n,aa,bb,M,N)
            maxrank=max(rank,maxrank)
            checks+=1
    print("Certified complete continuous boxes",checks,"maximum rank",maxrank)
