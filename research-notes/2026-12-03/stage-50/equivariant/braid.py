"""Exact character calculation for the braid matroid with its full vertex action."""
from collections import Counter
from functools import cache
from itertools import product
from math import comb, factorial, gcd, prod
from sys import argv


@cache
def shapes(n, cap):
    if n == 0:
        return ((),)
    return tuple((a,)+s for a in range(1,min(n,cap)+1) for s in shapes(n-a,a))


@cache
def partitions(n):
    return shapes(n,n)


@cache
def symmetric_character(shape, cycles):
    if not cycles:
        return int(not shape)
    h, tail = cycles[0],cycles[1:]
    k = len(shape)
    beads = [s+k-1-i for i,s in enumerate(shape)]
    total = 0
    for i, bead in enumerate(beads):
        target = bead-h
        if target<0 or target in beads:
            continue
        steps = sum(target<x<bead for x in beads)
        after = sorted(beads[:i]+beads[i+1:]+[target], reverse=True)
        small = tuple(x-(k-1-j) for j,x in enumerate(after) if x>k-1-j)
        total += (-1)**steps * symmetric_character(small,tail)
    return total


def center_order(cycles):
    return prod(v**k*factorial(k) for v,k in Counter(cycles).items())


@cache
def arithmetic_mu(n):
    if n==1:
        return 1
    return -sum(arithmetic_mu(d) for d in range(1,n) if n%d==0)


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


@cache
def split_first(cycles):
    """Divide labeled cycles into a block containing the first cycle, and its complement."""
    first,*rest = cycles
    counts = tuple(Counter(rest).items())
    ans = []
    for ns in product(*(range(k+1) for _,k in counts)):
        group = [first]
        rest = []
        num = 1
        for (v,k),c in zip(counts,ns):
            group.extend([v]*c)
            rest.extend([v]*(k-c))
            num *= comb(k,c)
        ans.append((tuple(group),tuple(rest),num))
    return tuple(ans)


@cache
def grouped(cycles,m):
    if m==1:
        return braid(cycles)[0]
    if m>len(cycles):
        return ()
    out = [0]*(sum(cycles)+1)
    for group,rest,num in split_first(cycles):
        if len(rest)<m-1:
            continue
        for i,a in enumerate(multiply(braid(group)[0],grouped(rest,m-1))):
            out[i] += num*a
    while len(out)>1 and out[-1]==0:
        out.pop()
    return tuple(out)


@cache
def braid(cycles):
    n = sum(cycles)
    if n==1:
        return (1,),(1,)
    c = [0]*n
    for l in range(1,gcd(*cycles)+1):
        if any(a%l for a in cycles) or not arithmetic_mu(l):
            continue
        scaled = tuple(a//l for a in cycles)
        weight = (-1)**((l-1)*(n//l))*arithmetic_mu(l)*l**(len(cycles)-1)
        for m in range(2 if l==1 else 1,len(cycles)+1):
            for i,v in enumerate(grouped(scaled,m)):
                c[l*m-1+l*i] += weight*factorial(m-1)*v
    y = tuple(c[max(i,n-1-i)] for i in range(n))
    return tuple(y[i]-c[i] for i in range(n//2)),y


def inspect(n):
    pts = partitions(n)
    w = [factorial(n)//center_order(s) for s in pts]
    assert sum(w)==factorial(n)
    y = [braid(s)[1] for s in pts]
    ys = list(zip(*y))
    r = n-1
    tests = [(i,j) for i in range(1,r) for j in range(i,r)
             if i+j<=r]
    gaps = [[weight*(a*b-c*d) for weight,a,b,c,d in zip(w,ys[i],ys[j],ys[i-1],ys[j+1])]
            for i,j in tests]
    zeros = 0
    for lam in pts:
        chi = [symmetric_character(lam,g) for g in pts]
        assert sum(v*c*c for v,c in zip(w,chi))==factorial(n)
        for (i,j), values in zip(tests,gaps):
            total = sum(a*b for a,b in zip(chi,values))
            assert total%factorial(n)==0
            if total<0:
                return i,j,lam,total//factorial(n)
            zeros += total==0
    return len(tests)*len(pts),zeros


if __name__=='__main__':
    for n in range(2,int(argv[1]) + 1 if len(argv)>1 else 17):
        result = inspect(n)
        print('vertices',n,'result',result,flush=True)
        if len(result)>2:
            break
