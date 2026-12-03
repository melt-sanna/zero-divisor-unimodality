"""Exact coefficients and real-root counts; ascending coefficient convention."""
from math import comb, factorial
from flint import fmpq_poly

def unpack(value,bits):
    result=[];mask=(1<<bits)-1
    while value:result.append(value&mask);value>>=bits
    return tuple(result)

def gamma(w):
    d=len(w)-1
    assert w==w[::-1]
    g=[]
    for j in range(d//2+1):
        g.append(w[j]-sum(g[i]*comb(d-2*i,j-i) for i in range(j)))
    while len(g)>1 and not g[-1]:g.pop()
    return tuple(g)

def real_count(coeffs):
    """Return distinct real root count and square-free degree by exact Sturm variations."""
    p=fmpq_poly(list(coeffs))
    p=p//p.gcd(p.derivative())
    if p.degree()==0:return 0,0
    seq=[p,p.derivative()]
    while seq[-1]:
        r=-(seq[-2]%seq[-1])
        if not r:break
        seq.append(r/abs(r.leading_coefficient()))
    def V(minus):
        signs=[(f.leading_coefficient()>0) != bool(minus and f.degree()%2) for f in seq]
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    return V(True)-V(False),p.degree()

def test(w):
    g=gamma(w)
    assert min(g)>=0
    roots,degree=real_count(g)
    return roots==degree

class Budget(Exception):pass
def ideals(pre,limit=50000):
    """DP over order ideals and last labels. pre gives predecessor masks in natural order."""
    n=len(pre);bits=factorial(n).bit_length()+1
    states={0:{-1:1}};visited=0
    for _ in range(n):
        nex={}
        for mask,last in states.items():
            for x,p in enumerate(pre):
                bit=1<<x
                if mask&bit or p&~mask:continue
                val=sum(v<<(bits if j>x else 0) for j,v in last.items())
                dest=nex.setdefault(mask|bit,{})
                dest[x]=dest.get(x,0)+val
        visited+=len(nex)
        if visited>limit:raise Budget
        states=nex
    return unpack(sum(next(iter(states.values())).values()),bits)
