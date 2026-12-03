"""Exact circuit counts from local transition systems and the triangle formula."""

from itertools import permutations, product
from math import factorial, prod


def circuit_counts(arcs):
    vertices = set(x for e in arcs for x in e)
    incoming = [[i for i,e in enumerate(arcs) if e[1] == v] for v in sorted(vertices)]
    outgoing = [[i for i,e in enumerate(arcs) if e[0] == v] for v in sorted(vertices)]
    assert all(len(a) == len(b) for a,b in zip(incoming,outgoing))
    counts = [0]*(len(arcs)+1)
    for order in product(*(permutations(group) for group in outgoing)):
        successor = [0]*len(arcs)
        for source, dest in zip(incoming,order):
            for i,j in zip(source,dest):
                successor[i] = j
        unseen = set(range(len(arcs)))
        cycles = 0
        while unseen:
            i = next(iter(unseen))
            while i in unseen:
                unseen.remove(i)
                i = successor[i]
            cycles += 1
        counts[cycles] += 1
    while len(counts)>1 and not counts[-1]:
        counts.pop()
    return counts


def multiply_linear(poly, constant):
    return [a*constant+b for a,b in zip(poly+[0], [0]+poly)]


def triangle_arcs(a, h):
    return [(i, (i+1)%3) for i in range(3) for _ in range(a[i]+h)] + [
        ((i+1)%3, i) for i in range(3) for _ in range(a[i])]


def triangle_polynomial(a, h):
    from fractions import Fraction
    degree = sum(a)+h
    scales = prod(factorial(k)*factorial(k+h) for k in a)
    coefficients = [Fraction(0)]*(degree+1)
    for t in range(min(a)+1):
        denominator = factorial(t)*factorial(t+h)*prod(factorial(k-t) for k in a)
        weight = Fraction(scales,denominator)
        rising = [1]
        for k in range(degree-t):
            rising = multiply_linear(rising,k)
        for i,v in enumerate(rising):
            coefficients[i] += weight*v
    assert all(v.denominator == 1 for v in coefficients)
    return [int(v) for v in coefficients]


if __name__ == "__main__":
    tests = 0
    for a in product(range(3), repeat=3):
        for h in range(3):
            arcs = triangle_arcs(a,h)
            ways = prod(factorial(sum(x == i for x,_ in arcs)) for i in range(3))
            if ways <= 50000:
                assert circuit_counts(arcs) == triangle_polynomial(a,h)
                tests += 1
    print("triangle parameters checked by all local bijections:", tests)
    # An Euler circuit whose chord diagram is the three-leaf star.
    word = [0,1,2,3,0,3,2,1]
    arcs = list(zip(word,word[1:]+word[:1]))
    four = circuit_counts(arcs)
    assert four == [0,4,7,4,1]
    print("4-vertex circuit coefficients, degree 0 first:", four)
    assert 3*3 - 4*4 == -7
