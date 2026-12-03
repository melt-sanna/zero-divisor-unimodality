"""Exact carrier-phase minor comparison for a nonempty random cyclic subset."""
from itertools import combinations
from math import prod

from sympy import Rational, eye


def verify(rotations):
    n = len(rotations)
    ports = range(1, n+1)
    subsets = [s for k in range(n+1) for s in combinations(ports,k)]
    transform = eye(n+1)
    no_exchange = []
    for i, (x, y, hyp) in enumerate(rotations, start=1):
        assert x*x + y*y == hyp*hyp
        r, s = Rational(x,hyp), Rational(y,hyp)
        block = eye(n+1)
        block[0,0], block[i,i], block[0,i], block[i,0] = r, r, -s, s
        transform = block*transform
        no_exchange.append(r*r)
    a = transform[0,0]
    assert a*a == prod(no_exchange) < 1
    probabilities = {}
    for active in subsets[1:]:
        mapping = dict(zip(active, active[1:]+active[:1]))
        weight = prod(1-no_exchange[i-1] if i in active else no_exchange[i-1] for i in ports)
        for inputs in subsets:
            outputs = tuple(sorted(mapping.get(i,i) for i in inputs))
            pair = (inputs, outputs)
            probabilities[pair] = probabilities.get(pair,0) + weight
    count = 0
    for inputs in subsets:
        for outputs in combinations(ports,len(inputs)):
            d = transform.extract(outputs, inputs).det() if inputs else 1
            e = transform.extract((0,)+outputs, (0,)+inputs).det()
            assert d*d + e*e - 2*a*d*e == probabilities.get((inputs,outputs),0)
            count += 1
    return count


if __name__ == "__main__":
    rotations = [(3,4,5),(5,12,13),(8,15,17),(7,24,25),(20,21,29)]
    checks = [verify(rotations[:n]) for n in range(1,6)]
    checks.append(verify([(1,0,1),(0,1,1),(3,4,5),(1,0,1)]))
    print("All equal-size pairs of subsets per case:", checks)
    print("Exact probability/minor identities confirmed:", sum(checks))
