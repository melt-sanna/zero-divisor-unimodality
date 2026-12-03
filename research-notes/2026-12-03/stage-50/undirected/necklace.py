"""Exact undirected circuit partitions of a cycle with arbitrary edge multiplicities."""
from collections import defaultdict
from itertools import product
from math import comb, factorial, prod


def odd_factorial(pairs):
    return prod(range(1, 2 * pairs, 2))


def linear(poly, shift):
    result = [0] * (len(poly) + 1)
    for degree, count in enumerate(poly):
        result[degree] += shift * count
        result[degree + 1] += count
    return result


def closure(poly, stubs, loops):
    for i in range(loops):
        poly = linear(poly, stubs - 2 * (i + 1))
    return poly


def accumulate(target, summand, scale):
    target.extend([0] * (len(summand) - len(target)))
    for i, value in enumerate(summand):
        target[i] += value * scale


def necklace(widths):
    if len(widths) < 3 or min(widths) < 1 or len({w % 2 for w in widths}) != 1:
        raise ValueError("Use at least three positive widths of a common parity.")
    states = {widths[0]: [1]}
    for left, right in zip(widths, widths[1:]):
        following = defaultdict(list)
        for through, poly in states.items():
            reduced = closure(poly, left + right, (left - through) // 2)
            for new in range(through % 2, min(through, right) + 1, 2):
                ways = comb(through, new) * comb(right, new) * factorial(new)
                ways *= odd_factorial((through - new) // 2) * odd_factorial((right - new) // 2)
                accumulate(following[new], reduced, ways)
        states = following
    total = []
    for poly in states.values():
        accumulate(total, poly, 1)
    stubs = widths[0] + widths[-1]
    result = closure(total, stubs, stubs // 2)
    assert sum(result) == prod(odd_factorial((v + w) // 2)
                               for v, w in zip(widths, widths[1:] + widths[:1]))
    return result


def quotient_linear(poly, shift):
    remainder = poly.copy()
    result = [0] * (len(poly) - 1)
    for k in reversed(range(len(result))):
        result[k] = remainder[k + 1]
        remainder[k] -= shift * result[k]
    assert remainder[0] == 0
    return result


def narrow_necklace(widths):
    """Closed forms for a cyclic graph with minimum bundle width at most three."""
    start = widths.index(min(widths))
    widths = widths[start:] + widths[:start]
    m = widths[0]
    if m not in (1, 2, 3) or any(w < m or (w - m) % 2 for w in widths):
        raise ValueError("Expected a valid cycle with minimum width 1, 2 or 3.")
    common, powers, base = [1], [1], 1
    for r, s in zip(widths, widths[1:]):
        common = closure(common, r + s, (r - m) // 2)
        scalar = odd_factorial((s + 1) // 2)
        common = [v * scalar for v in common]
        if m > 1:
            powers = linear(powers, s + m - 2)
            base *= s - (m - 2)
    common = closure(common, widths[-1] + m, (widths[-1] + m) // 2)
    if m == 1:
        return common
    scale = 1 if m == 2 else 3
    powers = [scale * a for a in powers]
    powers[0] -= base
    powers[1] += base
    common = quotient_linear(common, 2 * (m - 2))
    result = [0] * (len(powers) + len(common) - 1)
    for i, a in enumerate(powers):
        for j, b in enumerate(common):
            result[i+j] += a*b
    return result


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1, len(items)):
        for rest in matchings(items[1:j] + items[j+1:]):
            yield ((items[0], items[j]),) + rest


def direct(widths):
    n = len(widths)
    stubs = [[] for _ in widths]
    edges = 0
    for v, width in enumerate(widths):
        for _ in range(width):
            stubs[v].append(2 * edges)
            stubs[(v + 1) % n].append(2 * edges + 1)
            edges += 1
    totals = []
    for transitions in product(*(matchings(h) for h in stubs)):
        adjacent = {}
        for pairs in transitions:
            for x, y in pairs:
                adjacent[x] = y
                adjacent[y] = x
        remaining = set(range(2 * edges))
        cycles = 0
        while remaining:
            x = next(iter(remaining))
            cycles += 1
            while x in remaining:
                remaining.remove(x)
                remaining.remove(x ^ 1)
                x = adjacent[x ^ 1]
        if len(totals) <= cycles:
            totals.extend([0] * (cycles + 1 - len(totals)))
        totals[cycles] += 1
    return totals


if __name__ == "__main__":
    for widths in ([1,1,1], [2,2,2], [2,4,2], [1,3,1,3], [3,3,3], [2]*6):
        assert necklace(widths) == direct(widths)
        print(widths, necklace(widths))
    for m in (1, 2, 3):
        for suffix in product((m, m + 2, m + 8, m + 22), repeat=4):
            widths = (m,) + suffix
            assert narrow_necklace(widths) == necklace(widths)
    print("narrow-necklace closed forms checked", 3 * 4**4)
    tested = 0
    failures = []
    for widths in product((2,4,6,8), repeat=6):
        if widths != min(widths[i:]+widths[:i] for i in range(len(widths))):
            continue
        p = necklace(widths)
        tested += 1
        if any(b*b < a*c for a,b,c in zip(p,p[1:],p[2:])):
            failures.append(widths)
    print("rotation classes tested", tested, "log-concavity failures", len(failures))
