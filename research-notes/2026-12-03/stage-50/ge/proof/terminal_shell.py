"""Enumerate the twelve internal half-edges at four ordinary terminal vertices."""
from collections import Counter
from itertools import permutations, product
from math import prod
from fractions import Fraction


def matchings(ends):
    if not ends:
        yield ()
        return
    first,*rest = ends
    for k,other in enumerate(rest):
        for tail in matchings(rest[:k]+rest[k+1:]):
            yield ((first,other),)+tail


def canonical(edges):
    return min(tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in edges))
               for p in permutations(range(4)))


def counts(matching):
    # Choose the interior arm reached first by each terminal. The other two
    # arms at that vertex must be joined. Vertices 12..15 denote terminals.
    exterior = {u:v for e in matching for u,v in (e,e[::-1])}
    result = [0,0,0]
    for choices in product(range(3),repeat=4):
        local = {}
        for i,pick in enumerate(choices):
            t = 3*i+pick
            local[12+i],local[t] = t,12+i
            x,y = (3*i+j for j in range(3) if j != pick)
            local[x],local[y] = y,x
        def walk(i):
            p = local[12+i]
            used = 0
            while p < 12:
                p = local[exterior[p]]
                used += 1
            return p-12,used
        mate,left = walk(0)
        _,right = walk(2 if mate==1 else 1)
        if left+right == 6:
            result[mate-1] += 1
    return tuple(result)


def exp_interval(x,n=30):
    """Taylor bounds for exp(x), x >= 0, with geometric upper tail."""
    s = term = Fraction(1)
    for i in range(1,n+1):
        term *= x/i
        s += term
    ratio = x/(n+1)
    assert 0 <= ratio < 1
    return s,s+term*ratio/(1-ratio)


def verify_threshold(lo,hi):
    # At c, near the sharp crossing, t=(2-2c)/(1+c).
    # c < f((1-c)/2) iff exp(t) > (1+c)/(1-3c).
    for c,direction in ((lo,1),(hi,-1)):
        l,u = exp_interval((2-2*c)/(1+c))
        bound = (1+c)/(1-3*c)
        assert (l > bound if direction == 1 else u < bound)


def main():
    equivalent = {}
    classes = Counter()
    examples = {}
    for m in matchings(list(range(12))):
        edges = tuple(sorted(tuple(sorted((u//3,v//3))) for u,v in m))
        if edges not in equivalent:
            equivalent[edges] = canonical(edges)
        rep = equivalent[edges]
        classes[rep] += 1
        if edges == rep:
            examples.setdefault(rep,m)
    assert sum(classes.values()) == prod(range(1,12,2)) == 10395
    print('stub matchings',sum(classes.values()),'labelled cubic multigraphs',
          len(equivalent),'isomorphism classes',len(classes))
    for rep in sorted(classes):
        row = counts(examples[rep])
        connected = {0}
        for _ in range(3):
            connected |= {j for e in rep for i,j in (e,e[::-1]) if i in connected}
        if len(connected) == 4:
            assert 4*min(row)>=sum(row)>0
        else:
            assert min(row)==0 and max(row)==sum(row)>0
        print(' '.join(str(u)+str(v) for u,v in rep),'matchings',classes[rep],
              'counts',row,'connected',len(connected)==4)
    # A reproducible six-decimal enclosure, located using rational bisection.
    lo,hi = Fraction(1,5),Fraction(1,4)
    for _ in range(35):
        mid = (lo+hi)/2
        l,u = exp_interval((2-2*mid)/(1+mid))
        bound = (1+mid)/(1-3*mid)
        if l > bound:
            lo = mid
        elif u < bound:
            hi = mid
        else:
            raise AssertionError('Increase the Taylor degree.')
    scale = 10**6
    lo,hi = Fraction((lo*scale).__floor__(),scale),Fraction((hi*scale).__ceil__(),scale)
    verify_threshold(lo,hi)
    print('certified open intervals: c*',lo,hi,'disconnected threshold',
          1-4*hi,1-4*lo)


if __name__ == '__main__':
    main()
