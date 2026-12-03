"""Exact checks for colored quartic paths/stars; each leaf coloring is covered."""
from itertools import product
from collections import Counter
from sympy import Poly, symbols
q = symbols("q")
for edges in [[], [(0, 1)], [(0, 1), (1, 2)], [(0, 1), (1, 2), (2, 3)],
              [(0, 1), (0, 2), (0, 3)]]:
    n = len(edges) + 1
    ends = [[] for _ in range(n)]
    for a, b in edges:
        ends[a].append((a, b))
        ends[b].append((b, a))
    leaves = []
    for a in range(n):
        for i in range(4-len(ends[a])):
            leaf = (a, -1-i)
            ends[a].append(leaf)
            leaves.append(leaf)
    partitions = []
    for choices in product(range(1, 4), repeat=n):
        mate = {}
        for row, i in zip(ends, choices):
            order = [0, i] + [j for j in (1, 2, 3) if j != i]
            for j, k in zip(order[::2], order[1::2]):
                mate[row[j]], mate[row[k]] = row[k], row[j]
        paths = []
        for i, leaf in enumerate(leaves):
            a, b = mate[leaf]
            while b >= 0:
                a, b = mate[b, a]
            j = leaves.index((a, b))
            if i < j:
                paths.append((i, j))
        partitions.append(paths)
    seen = set()
    for colors in product(range(2), repeat=len(leaves)):
        counts = Counter(sum(colors[i] != colors[j] for i, j in paths)//2
                         for paths in partitions)
        key = tuple(sorted(counts.items()))
        if key in seen:
            continue
        seen.add(key)
        poly = Poly(sum(c*q**i for i,c in key), q)
        for factor, exponent in poly.sqf_list()[1]:
            assert factor.count_roots(-float("inf"), 0) == factor.degree()
    print(n, edges, 2**len(leaves), len(seen))
