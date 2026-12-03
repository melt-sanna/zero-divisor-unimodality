"""Optimize every integer subcode size in explicit primal and dual graph-block designs."""
from fractions import Fraction
from random import Random
from compute import uni,one
def nearest(A,B,lim):
    points={0,lim}
    if A>0:
        k=(-B)//(2*A)
        points.update(max(0,min(lim,v)) for v in (k,k+1))
    return points
def check_segment(r,n,a,h,lim):
    u=uni(r,n)
    v=one(r,a,h,n-h)
    d=[y-x for x,y in zip(u,v)]
    assert min(u[i]+lim*d[i] for i in range(r+1))>0
    total=0
    best=None
    for i in range(1,r//2+1):
        A=d[i]**2-d[i-1]*d[i+1]
        B=2*u[i]*d[i]-u[i-1]*d[i+1]-u[i+1]*d[i-1]
        C=u[i]**2-u[i-1]*u[i+1]
        for k in nearest(A,B,lim):
            gap=(A*k+B)*k+C
            assert gap>0,(r,n,a,h,k,i,gap)
            q=Fraction(gap,(u[i]+k*d[i])**2)
            if best is None or q<best[0]:best=(q,i,k)
        total+=1
    return best

if __name__=="__main__":
    rng=Random(348733)
    cnt=0
    best=(1,None)
    maxcard=0
    for _ in range(500):
        q=rng.choice([5,7,11,13,17,19,23,29,31,37,43])
        s=rng.randrange(3,q+1)
        k=rng.randrange(2,s)
        c=rng.choice([0,1,3,7,11])
        h=c+s
        n=c+q*s+rng.choice([0,1,7])
        a=rng.randrange(max(k+c,2),h)
        r=rng.randrange(a+1,2*a-(k-1+c)+1)
        card=q**k
        for rank,cap,size in [(r,a,h),(n-r,n-h-r+a,n-h)]:
            if rank>85 or cap<1:continue
            candidate=check_segment(rank,n,cap,size,card)
            if candidate[0]<best[0]:
                best=(candidate[0],(q,s,k,c,rank,n,cap,size,candidate[1:]))
            cnt+=1
            maxcard=max(card,maxcard)
    print("segments",cnt,"maximum certified code family cardinality",maxcard)
    print("smallest observed normalized gap at a tested extremizer",float(best[0]),best[1])
