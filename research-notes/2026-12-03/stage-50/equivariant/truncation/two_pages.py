"""Inverse-Z tensor character differences for a parallel connection of two uniforms."""
from functools import cache
from itertools import product
from math import factorial
from pathlib import Path
import sys

import numpy as np

from wreath import central, character, multiply, partitions, single


@cache
def page(d, perm, keep):
    values = single(d, perm)
    top = single(d, tuple(sorted(perm + (1,) * keep, reverse=True)))
    return ({k: v for k, v in values.items() if k[0] < d},
            {k: v for k, v in values.items() if k[0] < d - 1},
            {(d, i): top[d, i] for i in range(d + 1)})


def proper_terms(a, b, keep):
    ordinary_a, short_a, full_a = a
    ordinary_b, short_b, full_b = b
    result = multiply(ordinary_a, ordinary_b)
    if keep:
        result.update(multiply({(1, 0): 1, (1, 1): 1}, multiply(short_a, short_b)))
    result.update(multiply(full_a, short_b))
    result.update(multiply(short_a, full_b))
    return result


def row(values, r):
    low = [sum((-1) ** (r-1-h) * values.get((h, i), 0) for h in range(r))
           for i in range(r // 2 + 1)]
    return [low[min(i, r-i)] for i in range(r + 1)]


@cache
def group_data(h):
    types = tuple(partitions(h))
    order = factorial(h)
    table = np.array([[character(lam, mu) * (order // central(mu)) for mu in types]
                      for lam in types], dtype=object)
    return types, order, table


def survey(d1, d2, max_rank):
    tests = grids = 0
    ranks = range(5, min(max_rank, d1 + d2 - 1) + 1)
    for h1 in range(d1, 4 * (d1 - 1) + 1):
        types1, order1, table1 = group_data(h1)
        for h2 in range(d2, 4 * (d2 - 1) + 1):
            if d1 == d2 and h2 > h1:
                continue
            types2, order2, table2 = group_data(h2)
            for keep in (0, 1):
                flats = [proper_terms(page(d1, a, keep), page(d2, b, keep), keep)
                         for a, b in product(types1, types2)]
                for r in ranks:
                    rows = np.array([row(E, r) for E in flats], dtype=object)
                    for i in range(1, r):
                        for j in range(i, r-i+1):
                            delta = (rows[:, i] * rows[:, j] - rows[:, i-1] * rows[:, j+1])
                            weighted = table1 @ delta.reshape(len(types1), len(types2)) @ table2.T
                            assert not np.any(weighted % (order1 * order2))
                            if np.any(weighted < 0):
                                x, y = map(int, np.argwhere(weighted < 0)[0])
                                raise AssertionError((d1, d2, h1, h2, keep, r, i, j,
                                                      types1[x], types2[y],
                                                      weighted[x,y] // (order1 * order2)))
                            tests += weighted.size
                    grids += 1
    print('page ranks', d1, d2, 'truncation ranks', list(ranks), 'size/keep/rank cases',
          grids, 'exact irreducible multiplicities', tests, flush=True)


def cycle_permutation(cycles, offset):
    perm = []
    for k in cycles:
        perm.extend(list(range(offset + 1, offset + k)) + [offset])
        offset += k
    return perm


def crosscheck():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'symmetry'))
    from groups import lattice, flat_flags
    count = 0
    for d1, h1, d2, h2 in ((2, 3, 3, 4), (3, 4, 3, 4), (4, 4, 2, 3)):
        for keep in (0, 1):
            n = h1 + h2 + keep
            for r in range(2, d1 + d2):
                def rank(mask):
                    a = (mask & ((1 << h1) - 1)).bit_count()
                    b = ((mask >> h1) & ((1 << h2) - 1)).bit_count()
                    center = bool(mask >> (h1 + h2))
                    span = int(a >= d1) + int(b >= d2)
                    return min(r, min(d1, a) + min(d2, b) - int(span == 2)
                               + int(center and span == 0))
                flats = lattice(n, r, rank)
                for a, b in product(partitions(h1), partitions(h2)):
                    g = cycle_permutation(a, 0) + cycle_permutation(b, h1)
                    if keep:
                        g.append(n-1)
                    expected = flat_flags(flats, r, g)
                    actual = row(proper_terms(page(d1, a, keep), page(d2, b, keep), keep), r)
                    assert actual == expected, (d1, d2, keep, r, a, b, actual, expected)
                    count += 1
    print('independent fixed-flat class/rank comparisons', count, flush=True)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        crosscheck()
    else:
        survey(*map(int, sys.argv[1:]))
