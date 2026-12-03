"""Direct sum of a binary symplectic form and a plane over F_(2^r)."""
from argparse import ArgumentParser
from math import factorial
from scalar_counts import even_only
from cubic_counts import colored,multiply


def add_scaled(out, poly, shift, factor):
    if len(out)<len(poly)+shift:
        out.extend([0]*(len(poly)+shift-len(out)))
    for k,v in enumerate(poly):
        out[k+shift]+=factor*v


def power(a,m):
    p=[1]
    while m:
        if m%2:
            p=multiply(p,a)
        m//=2
        if m:
            a=multiply(a,a)
    return p


def counts(D,q,w):
    assert D%2==0 and q.bit_count()==1 and w>=2*q and w.bit_count()==1
    colors=q+1
    lift=w*(q-1)
    def layer(e):
        if e%2:
            base=colored(D-e-1,0,lift,1)
        else:
            base=even_only(D-e,lift)
            base[1]+=1
        return power(base,colors)
    total=layer(0)
    frames=1
    for e in range(1,D+2):
        j=e-1
        if j%2==0:
            value,rem=divmod(frames*w**e,factorial(e))
            assert not rem
            add_scaled(total,[1],e,value)
        if e<=D:
            frames*=2**(D-j)-(j%2==0)
            value,rem=divmod(frames*w**e,factorial(e))
            assert not rem
            add_scaled(total,layer(e),e,value)
    total[1]-=1
    assert total[1]==w*2**D*q*q-1
    return total


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("--maximum",type=int,default=12)
    p.add_argument("--field",type=int,nargs="+",default=[2,4,8])
    args=p.parse_args()
    for d in range(0,args.maximum+1,2):
        for q in args.field:
            w=2*q
            c=counts(d,q,w)
            # Further socle extension scales every rank >=2 by a power of two.
            for k in range(2,len(c)-1):
                if c[k-1]*c[k+1]<=c[k]*c[k]:
                    continue
                s=1
                while c[k+1]*s<=c[k]:
                    s*=2
                if c[k]*s<c[k-1]:
                    print("WITNESS",d,q,w,s,k,c[k-1:k+2],flush=True)
            print("checked",d,q,len(c)-1,flush=True)
