"""Count partial ovoids in binary symplectic spaces over F2 or F4.

Adjacency below means that two projective representatives may occur in
the same independent set of the corresponding local ring graph.
"""
from functools import cache
from itertools import product
from argparse import ArgumentParser


def mul(x, y, q):
    answer = 0
    reduction = {2: 3, 4: 7, 8: 11}[q]
    while y:
        if y & 1:
            answer ^= x
        y >>= 1
        x <<= 1
        if x & q:
            x ^= reduction
    return answer


def points_and_graph(d, q):
    pts = [p for p in product(range(q), repeat=d) if next((x for x in p if x),0)==1]
    nbr = []
    for a in pts:
        row = 0
        for i,b in enumerate(pts):
            value = 0
            for h in range(d):
                value ^= mul(a[h], b[h ^ 1], q)
            if value:
                row |= 1 << i
        nbr.append(row)
    return pts,nbr


def fixed_pair(d, q):
    pts,nbr = points_and_graph(d,q)
    v = next(i for i in range(len(pts)) if (nbr[0]>>i)&1)
    live = nbr[0] & nbr[v]
    @cache
    def cliques(mask):
        if mask==0:
            return (1,)
        bit = mask & -mask
        remaining = mask ^ bit
        skip = cliques(remaining)
        take = cliques(remaining & nbr[bit.bit_length()-1])
        res = list(skip)+[0]*max(0,len(take)+1-len(skip))
        for i,c in enumerate(take):
            res[i+1] += c
        return tuple(res)
    coeff = cliques(live)
    res = [1,len(pts)]
    # Sp is transitive on ordered nonorthogonal projective pairs:
    # normalize their pairing to 1, then complete each to a symplectic basis.
    ordered_edges = len(pts)*nbr[0].bit_count()
    for i, num in enumerate(coeff,2):
        c,rem = divmod(num*ordered_edges, i*(i-1))
        assert rem == 0
        res.append(c)
    return res


def ring_counts(a,q,w):
    assert w >= q and w.bit_count()==1
    size=(q-1)*w
    result=[v*size**i for i,v in enumerate(a)]
    result[1] += w-1
    return result


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("dimension",type=int)
    p.add_argument("field",type=int,choices=[2,4,8])
    args=p.parse_args()
    assert args.dimension >= 2 and args.dimension % 2 == 0
    a=fixed_pair(args.dimension,args.field)
    print("projective counts",a,flush=True)
    for h in range(8):
        w=args.field*2**h
        c=ring_counts(a,args.field,w)
        dips=[k for k in range(1,len(c)-1) if c[k-1]>c[k]<c[k+1]]
        print(w,"strict valleys",dips)
