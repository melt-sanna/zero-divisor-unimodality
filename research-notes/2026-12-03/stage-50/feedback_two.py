"""Exact independent replay on two-terminal acyclic routing networks."""
from collections import Counter
from itertools import permutations, product
from math import factorial

from directed import circuit_counts, multiply_linear


def graph_and_crossings(a, b, groups, ends):
    tails = [0] * a + [1] * b
    colors = Counter({tuple(tails): 1})
    arcs = []
    for vertex, group in enumerate(groups, start=2):
        arcs.extend((tails[w], vertex) for w in group)
        for w in group:
            tails[w] = vertex
        following = Counter()
        for state, count in colors.items():
            for perm in permutations(group):
                after = list(state)
                for src, dst in zip(group, perm):
                    after[dst] = state[src]
                following[tuple(after)] += count
        colors = following
    arcs.extend(zip(tails, ends))
    crossing = Counter()
    for state, count in colors.items():
        crossing[sum(c == 0 and dst == 1 for c, dst in zip(state, ends))] += count
    return arcs, crossing


def conditional_counts(a, b, crossing):
    total = [0] * (a + b + 1)
    for t, count in crossing.items():
        row = [count * factorial(t)]
        for shift in (*range(a), *range(t, b)):
            row = multiply_linear(row, shift)
        for k, value in enumerate(row):
            total[k] += value
    while len(total) > 1 and not total[-1]:
        total.pop()
    return total


if __name__ == "__main__":
    fixtures = [
        (2, 0, ((0, 1),)),
        (2, 2, ()),
        (2, 2, ((0, 2), (1, 3))),
        (3, 2, ((1, 2, 4), (0, 3), (0, 1))),
        (3, 3, ((0, 3), (1, 4), (2, 5))),
        (4, 2, ((0, 1, 4), (2, 5))),
    ]
    checks = 0
    for a, b, groups in fixtures:
        for ends in product(range(2), repeat=a + b):
            if sum(ends) != b:
                continue
            arcs, crossing = graph_and_crossings(a, b, groups, ends)
            counts = conditional_counts(a, b, crossing)
            assert counts == circuit_counts(arcs)
            assert all(c * c >= l * r for l, c, r in zip(counts, counts[1:], counts[2:]))
            assert sum(counts) == sum(crossing.values()) * factorial(a) * factorial(b)
            checks += 1
    print("endpoint assignments checked by independent circuit enumeration:", checks)
    a, b = 3, 3
    arcs, crossing = graph_and_crossings(a, b, ((0, 3), (1, 4), (2, 5)), (0, 0, 0, 1, 1, 1))
    print("three disjoint switches, crossing count multiplicities:", sorted(crossing.items()))
    print("circuit coefficients, constant term first:", circuit_counts(arcs))
