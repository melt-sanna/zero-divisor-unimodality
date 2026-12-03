"""Exact mean circuit counts conditional on the *full* face-length multiset."""
from collections import Counter
from math import comb, factorial
from fractions import Fraction
import sys


def transitions(shape):
    counts=Counter(shape)
    parts=sorted(counts)
    def change(remove,add):
        ls=list(shape)
        for value in remove:
            ls.remove(value)
        return tuple(sorted(ls+add))
    for i,L in enumerate(parts):
        multiplicity=counts[L]
        yield change([L],[1,L+1]),L*multiplicity
        for h in range(1,L//2+1):
            ways=(L//2 if 2*h==L else L)*multiplicity
            yield change([L],[h+1,L-h+1]),ways
        for M in parts[i:]:
            pairs=comb(multiplicity,2) if L==M else multiplicity*counts[M]
            if pairs:
                yield change([L,M],[L+M+2]),pairs*L*M


def exact(n):
    # Large digits separately store all circuit counts; no carried coefficients.
    total=factorial(2*n)//(2**n*factorial(n))*factorial(n-1)
    bits=(total*(1<<n)).bit_length()+1
    mask=(1<<bits)-1
    states={(1,1):(1,(1<<bits)+(n<<(2*bits)))}
    for m in range(1,n):
        nxt={}
        weight=comb(n,m+1)
        for shape,(cnt,poly) in states.items():
            for target,mult in transitions(shape):
                c,p=nxt.get(target,(0,0))
                nxt[target]=(c+mult*cnt,p+mult*poly)
        states={s:(c,p+((weight*c)<<(len(s)*bits))) for s,(c,p) in nxt.items()}
    assert sum(c for c,p in states.values())==total
    all_poly=sum(p for c,p in states.values())
    stir=[1]
    for k in range(n+1):
        stir=[k*a+b for a,b in zip(stir+[0],[0]+stir)]
    for k in range(n+2):
        assert Fraction((all_poly>>(bits*k))&mask,total)==Fraction((1<<n)*stir[k],factorial(n+1))
    misses=lc_misses=0
    for s,(c,p) in states.items():
        a=[(p>>(i*bits))&mask for i in range(n+2)]
        assert sum(a)==c<<n
        if any(min(max(a[:j]),max(a[j+1:]))>a[j] for j in range(1,n+1)):
            misses+=1
        if any(a[j]*a[j]<a[j-1]*a[j+1] for j in range(1,n+1)):
            lc_misses+=1
    print(n,'full face shapes',len(states),'conditional mean nonunimodal',misses,'non-logconcave',lc_misses,flush=True)
    return states,bits


if __name__=='__main__':
    for arg in sys.argv[1:]:
        exact(int(arg))
