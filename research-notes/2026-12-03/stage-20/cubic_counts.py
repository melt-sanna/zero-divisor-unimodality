"""Exact independent-set counts for a cubic local algebra with a 3-volume form."""
from functools import cache
from math import factorial
from argparse import ArgumentParser
from scalar_counts import even_only


def multiply(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,u in enumerate(b):
            c[i+j]+=u*v
    return c


@cache
def colored(dim,rad,t,power):
    a=even_only(dim-rad, (2**rad)*t)
    a[1]+=1
    split=[1]
    for k,v in enumerate(a,1):
        q,r=divmod(2*(2**dim)*t*v,k)
        assert not r
        split.append(q)
    total=[1]
    for _ in range(power):
        total=multiply(total,split)
    return total


def counts(D,w=2):
    if D<0 or D%2 or w<2 or w.bit_count()!=1:
        raise ValueError("D must be nonnegative even; w must be a power of two >=2")
    t=4*w
    total=colored(D,0,t,7).copy()
    def add(e,scale,poly):
        if len(total)<e+len(poly):
            total.extend([0]*(e+len(poly)-len(total)))
        for k,v in enumerate(poly):
            total[e+k]+=v*scale
    frames=1
    for e in range(1,D+2):
        j=e-1
        if j%2==0:
            dep,rem=divmod(frames,factorial(e))
            assert not rem
            scale=dep*8**(e-1)*w**e
            add(e,scale,[1])
            add(e,7*scale,colored(D-j,0,t,4))
        if e<=D:
            frames*=2**(D-j)-(j%2==0)
            indep,rem=divmod(frames,factorial(e))
            assert not rem
            add(e,indep*(8*w)**e,colored(D-e,e%2,t,7))
    total[1]-=1
    assert total[1]==(2**(6+D))*w-1
    return total


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--maximum",type=int,default=20)
    p.add_argument("--fiber",type=int,nargs="+",default=[2,4,8])
    args=p.parse_args()
    for D in range(0,args.maximum+1,2):
        for w in args.fiber:
            c=counts(D,w)
            drops=[i for i in range(1,len(c)) if c[i]<c[i-1]]
            rises=[i for i in range(1,len(c)) if c[i]>c[i-1]]
            lc=[k for k in range(1,len(c)-1) if c[k-1]*c[k+1]>c[k]**2]
            print(f"D={D} w={w} alpha={len(c)-1} first_drop={min(drops,default=len(c))} "
                  f"last_rise={max(rises,default=0)} logconcave_failure={lc[:3]}",flush=True)
