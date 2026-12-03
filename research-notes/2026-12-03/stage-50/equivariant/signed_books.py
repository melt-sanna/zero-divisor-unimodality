"""Hyperoctahedral character checks for parallel-connected three-point lines."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, factorial
from sys import argv
from braid import center_order, multiply, partitions, symmetric_character


@cache
def cycle_splits(plus,minus):
    blocks = tuple((a, k, eps) for c,eps in ((plus,1),(minus,-1)) for a,k in Counter(c).items())
    answers = []
    for chosen in product(*(range(k+1) for _,k,_ in blocks)):
        left, right, weight = [], [], 1
        for u,(a,k,eps) in zip(chosen,blocks):
            left.extend([a]*u)
            right.extend([a]*(k-u))
            weight *= comb(k,u)*eps**u
        answers.append((tuple(sorted(left,reverse=True)),tuple(sorted(right,reverse=True)),weight))
    return tuple(answers)


@cache
def subset_row(cycles):
    p = [1]
    for l in cycles:
        p = [a+b for a,b in zip(p+[0]*l,[0]*l+p)]
    return tuple(p)


@cache
def characters(plus,minus):
    n = sum(plus)+sum(minus)
    values = [0]*(n+2)
    for chosen,other,w in cycle_splits(plus,minus):
        s = sum(chosen)
        raw = subset_row(chosen)
        row = [raw[min(i,s+1-i)] for i in range(s+2)]
        for i,v in enumerate(multiply(row,subset_row(other))):
            values[i] += w*v
    # Common permutation sign twist cancels from all tensor-product tests.
    return tuple(values)


def bipartitions(n):
    return [(a,b) for k in range(n+1) for a in partitions(k) for b in partitions(n-k)]


def run(n):
    group = 2**n*factorial(n)
    types = bipartitions(n)
    weights = [group//(2**(len(p)+len(m))*center_order(p)*center_order(m)) for p,m in types]
    assert sum(weights)==group
    ys = list(zip(*(characters(p,m) for p,m in types)))
    r=n+1
    pairs=[(i,j) for i in range(1,r) for j in range(i,r) if i+j<=r]
    gaps = [[z*(a*b-c*d) for z,a,b,c,d in zip(weights,ys[i],ys[j],ys[i-1],ys[j+1])]
            for i,j in pairs]
    splits=[[[] for _ in range(n+1)] for p,m in types]
    for rows,(p,m) in zip(splits,types):
        for chosen,other,w in cycle_splits(p,m):
            rows[sum(chosen)].append((chosen,other,w))
    zero=0
    for lam,mu in types:
        chi=[sum(w*symmetric_character(mu,c)*symmetric_character(lam,d) for c,d,w in rows[sum(mu)])
             for rows in splits]
        assert sum(z*v*v for z,v in zip(weights,chi))==group
        for loc,values in zip(pairs,gaps):
            total=sum(a*b for a,b in zip(chi,values))
            assert total%group==0
            if total<0:
                return 'NEGATIVE',loc,(lam,mu),total//group
            zero += total==0
    return len(pairs)*len(types),zero


if __name__=='__main__':
    for n in range(1,1+(int(argv[1]) if len(argv)>1 else 9)):
        record=run(n)
        print('pages',n,'result',record,flush=True)
        if len(record)>2:
            break
