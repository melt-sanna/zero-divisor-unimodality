"""A three-index convolution for inverse Z of every rank truncation of a direct sum."""
from collections import defaultdict
from functools import cache
from itertools import accumulate
from math import comb

from flag_inverse import affine, compositions, klein_square
from flag_palindromy import inverse_kl


def interval_table(rank, flag):
    out = defaultdict(int)
    for f in range(rank+1):
        for v in range(rank-f+1):
            for w in compositions(f):
                for b in compositions(v):
                    ranks = tuple(h for h in accumulate(w+b) if h<rank)
                    flags = flag(ranks)
                    for degree, value in enumerate(inverse_kl(w)):
                        out[f,v,degree] += value * (-1)**(len(b)+v) * flags
    assert min(out.values())>=0
    return {k:value for k,value in out.items() if value}


def multiply(a,b):
    out = defaultdict(int)
    for (f,v,d),x in a.items():
        for (g,w,e),y in b.items():
            out[f+g,v+w,d+e] += x*y
    return out


def truncations(table, rank):
    # Key f-d is the bottom-half output index i, and h=f+v.
    # The alternating prefix at ranks h<r is the Möbius number of the new top.
    sums = defaultdict(int)
    for (f,v,d),value in table.items():
        sums[f-d,f+v] += value
    partial = [0]*(rank+1)
    for r in range(1,rank+1):
        for i in range(rank+1):
            partial[i] = sums[i,r-1]-partial[i]
        yield tuple(partial[min(i,r-i)] for i in range(r+1))


def gaussian(n,k,q):
    if k>n or k<0:
        return 0
    p = 1
    for i in range(1,k+1):
        p = p*(q**(n-i+1)-1)//(q**i-1)
    return p


@cache
def factor(kind,rank,q):
    if kind=="Klein" or kind=="packing":
        assert rank==4
        flag=affine(q,(q*q+1)//2 if kind=="Klein" else q*q+q+1)
    else:
        def flag(ranks):
            value = 1
            a = 0
            for b in ranks:
                if kind=="uniform":
                    value *= comb(q-a,b-a)
                elif kind=="projective":
                    value *= gaussian(rank-a,b-a,q)
                else:
                    raise ValueError(kind)
                a=b
            return value
    return interval_table(rank,flag)


def main():
    for q in (3,5,97):
        m = factor("Klein",4,q)
        for r,y in enumerate(truncations(multiply(m,m),8),start=1):
            assert y==tuple(klein_square(q,r)[1])
    print("Independent convolution agrees for all 24 double-Klein truncations.")
    # Finite family of differently ranked/nonisomorphic factors. Repetition
    # counts describe an exact experiment, not a proof for arbitrary products.
    from itertools import combinations_with_replacement
    from fractions import Fraction
    library = [("Klein",4,97),("packing",4,8),("projective",3,97),
               ("projective",5,9),("uniform",2,97),("uniform",3,23),
               ("uniform",4,11),("uniform",1,1)]
    smallest = None
    total = 0
    for indices in combinations_with_replacement(range(len(library)),3):
        tab = {(0,0,0):1}
        rank = 0
        for j in indices:
            args=library[j]
            tab=multiply(tab,factor(*args))
            rank+=args[1]
        for r,y in enumerate(truncations(tab,rank),start=1):
            assert min(y)>0
            for k in range(1,r//2+1):
                ratio=Fraction(y[k]**2,y[k-1]*y[k+1])
                record=(ratio,indices,r,k)
                if smallest is None or record<smallest:
                    smallest=record
                assert ratio>1,record
            total+=1
    print("Three-factor rank truncations tested:",total)
    print("Smallest observed adjacent ratio:",smallest)


if __name__ == "__main__":
    main()
