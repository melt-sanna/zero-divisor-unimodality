"""Exact independence polynomial of the nonzero zero-divisor graph of Z/nZ."""
import argparse
from collections import Counter
from functools import cache
from math import gcd, isqrt


def divisors(n):
    small = [i for i in range(1, isqrt(n) + 1) if n % i == 0]
    return sorted(set(small) | {n // i for i in small})


@cache
def phi(n):
    result, left = n, n
    for prime in range(2, isqrt(n) + 1):
        if left % prime == 0:
            result -= result // prime
            while left % prime == 0:
                left //= prime
    if left > 1:
        result -= result // left
    return result


def compressed(n):
    # Class s is the set of residues of additive order s.
    orders = divisors(n)[1:-1]
    weights = [phi(s) for s in orders]
    complete = [n % (s * s) == 0 for s in orders]
    neighbors = [
        sum(1 << j for j, t in enumerate(orders) if i != j and n % (s * t) == 0)
        for i, s in enumerate(orders)
    ]

    @cache
    def visit(mask):
        if not mask:
            return ((0, 1),)
        present = [i for i in range(len(orders)) if mask & (1 << i)]
        i = max(present, key=lambda v: (neighbors[v] & mask).bit_count())
        if not (neighbors[i] & mask):
            free = sum(weights[v] for v in present if not complete[v])
            cliques = [weights[v] for v in present if complete[v]]
            # All internally complete classes are mutually adjacent.
            assert len(cliques) <= 1
            if cliques:
                w = cliques[0]
                return ((free, 1 - w), (free + 1, w))
            return ((free, 1),)
        rest = mask ^ (1 << i)
        result = Counter(dict(visit(rest)))
        # In y=1+x, a nonempty choice in a class contributes y^w-1 or w(y-1).
        shift = 1 if complete[i] else weights[i]
        scale = weights[i] if complete[i] else 1
        for degree, coefficient in visit(rest & ~neighbors[i]):
            result[degree + shift] += scale * coefficient
            result[degree] -= scale * coefficient
        return tuple(sorted((d, c) for d, c in result.items() if c))

    return dict(visit((1 << len(orders)) - 1))


def coefficients(terms):
    result = [0] * (max(terms) + 1)
    for degree, multiplier in terms.items():
        choose = 1
        for k in range(degree + 1):
            result[k] += multiplier * choose
            choose = choose * (degree - k) // (k + 1)
    return result


def literal(n):
    vertices = [v for v in range(1, n) if gcd(v, n) > 1]
    counts = [0] * (len(vertices) + 1)

    def extend(start, chosen):
        counts[len(chosen)] += 1
        for i in range(start, len(vertices)):
            v = vertices[i]
            if all(v * u % n for u in chosen):
                extend(i + 1, chosen + (v,))

    extend(0, ())
    while not counts[-1]:
        counts.pop()
    return counts


def scan(first, last, direct):
    failures, lc_failures, crosschecks = [], [], 0
    for n in range(first, last + 1):
        values = coefficients(compressed(n))
        assert values[0] == 1 and all(x > 0 for x in values)
        if n <= direct:
            assert values == literal(n), n
            crosschecks += 1
        decreasing = False
        for i in range(1, len(values)):
            if decreasing and values[i] > values[i - 1]:
                failures.append((n, i))
                break
            decreasing |= values[i] < values[i - 1]
        if any(b*b < a*c for a, b, c in zip(values, values[1:], values[2:])):
            lc_failures.append(n)
    print(f'n={first}..{last}; literal crosschecks={crosschecks}')
    print(f'unimodality failures={failures}')
    print(f'log-concavity failures={len(lc_failures)}; first ten={lc_failures[:10]}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first', type=int, default=2)
    parser.add_argument('--last', type=int, default=1000)
    parser.add_argument('--direct', type=int, default=30)
    args = parser.parse_args()
    if args.first < 2 or args.last < args.first:
        parser.error('require 2 <= first <= last')
    scan(args.first, args.last, args.direct)

