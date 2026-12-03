"""Compare all terminal coefficients by direct routings and the rooted-tree extraction."""
from collections import Counter
from itertools import combinations, product
from random import Random

from check_common_grove import Union
from bridge_stability import delta, table


def route_polynomial(n, port_count, edges):
    incident = [[] for _ in range(n + port_count)]
    for index, (a, b) in enumerate(edges):
        incident[a].append(2*index)
        incident[b].append(2*index + 1)
    coefficients = Counter()
    for switches in product(range(3), repeat=n):
        components = Union(2*len(edges))
        for i in range(len(edges)):
            components.join(2*i, 2*i+1)
        for ends, choice in zip(incident[:n], switches):
            partner = ends[choice+1]
            components.join(ends[0], partner)
            pair = [u for u in ends[1:] if u != partner]
            components.join(*pair)
        parts = {components.find(i) for i in range(2*len(edges))}
        if len(parts) != port_count//2:
            continue
        groups = {}
        for i, ends in enumerate(incident[n:]):
            groups.setdefault(components.find(ends[0]), []).append(i)
        for sinks in product(*groups.values()):
            coefficients[tuple(sorted(sinks))] += 1
    return coefficients


def tree_polynomial(n, port_count, edges):
    # First choose one incident half-edge at each internal vertex, independently.
    # Then test the remaining original edges and the star edges by union-find.
    incident = [[] for _ in range(n)]
    for i, edge in enumerate(edges):
        for vertex in edge:
            if vertex < n:
                incident[vertex].append(i)
    coefficients = Counter()
    for chosen in product(*incident):
        unused = set(chosen)
        if len(unused) != n:
            continue
        forest = Union(n + port_count)
        if any(not forest.join(*e) for i, e in enumerate(edges) if i not in unused):
            continue
        for sinks in combinations(range(port_count), port_count//2):
            if len({forest.find(n+i) for i in sinks}) == len(sinks):
                coefficients[sinks] += 1
    return coefficients


def main():
    rng = Random(4729)
    graphs = 0
    coefficient_tests = 0
    zero = 0
    for port_count in (2, 4, 6, 8, 10):
        for n in range(5):
            for _ in range(3):
                # Direct port-to-port edges, loops, and disconnected components
                # are permitted. The empty routing measure is checked as well.
                stubs = [v for v in range(n) for _ in range(4)]
                stubs.extend(range(n, n+port_count))
                rng.shuffle(stubs)
                edges = list(zip(stubs[::2], stubs[1::2]))
                direct = route_polynomial(n, port_count, edges)
                trees = tree_polynomial(n, port_count, edges)
                assert direct == trees, (n, edges, direct, trees)
                graphs += 1
                coefficient_tests += len(list(combinations(range(port_count), port_count//2)))
                zero += int(not direct)
    print(f"{graphs} exact graph comparisons; {coefficient_tests} terminal subset coefficients; {zero} zero polynomials.")
    coeff = delta(table(0, 1), [0, 0, -4, -1, 1, 0])
    assert coeff == [-17600, 39040, 196]
    print("Second Rayleigh certificate:", coeff, "(constant, linear, quadratic)")
    print("100 times maximum on [0,1/10]:", 100*coeff[0] + 10*coeff[1] + coeff[2])


if __name__ == "__main__":
    main()
