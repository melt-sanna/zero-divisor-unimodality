"""Exact checks for the two-hub cycle theorem. Run with Python and SymPy."""
from collections import Counter
from itertools import product
from math import prod
from sympy import Poly, oo, symbols

q = symbols("q")


def pairings(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for i, second in enumerate(rest):
        for tail in pairings(rest[:i] + rest[i+1:]):
            yield ((first, second),) + tail


def open_paths(n):
    """Ports at a rim vertex are predecessor, successor, leaf 0, leaf 1."""
    options = list(pairings(list(range(4))))
    states = []
    for setting in product(options, repeat=n):
        mate = {}
        for i, pairs in enumerate(setting):
            for a, b in pairs:
                mate[4*i+a], mate[4*i+b] = 4*i+b, 4*i+a
        paths = []
        for leaf in range(2*n):
            end = mate[4*(leaf//2)+2+leaf%2]
            while end % 4 < 2:
                vertex, port = divmod(end, 4)
                other = ((vertex+(1 if port else -1)) % n)*4+1-port
                end = mate[other]
            other_leaf = 2*(end//4)+end%4-2
            if leaf < other_leaf:
                paths.append((leaf, other_leaf))
        # A leftover circuit requires the two rim ports paired at every vertex.
        h = int(all(mate[4*i] == 4*i+1 for i in range(n)))
        states.append((paths, h))
    return states


def trace(word, s):
    matrices = {"R": (3, 2*s, 0, 1), "B": (1, 0, 2*s, 3), "M": (2*s, 1, 1, 2*s)}
    a, b, c, d = 1, 0, 0, 1
    for letter in word:
        e, f, g, h = matrices[letter]
        a, b, c, d = a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h
    return a+d


def times_linear(poly, shift):
    out = [0]*(len(poly)+1)
    for i, c in enumerate(poly):
        out[i] += shift*c
        out[i+1] += c
    return out


def add_scaled(target, source, scale, offset=0):
    for i, coefficient in enumerate(source, offset):
        target[i] += scale*coefficient


def rose(start, stop):
    out = [1]
    for j in range(start, stop):
        out = times_linear(out, 2*j)
    return out


def direct_graph(word, colors):
    """Enumerate perfect matchings at every original vertex, then traverse edges."""
    n = len(word)
    hubs = [[], []]
    edge = {}
    for i in range(n):
        left, right = 4*i, 4*((i-1) % n)+1
        edge[left], edge[right] = right, left
        for j in range(2):
            leaf, hub = 4*i+2+j, 4*n+2*i+j
            hubs[int(colors[2*i+j])].append(hub)
            edge[leaf], edge[hub] = hub, leaf
    groups = [list(range(4*i, 4*i+4)) for i in range(n)] + hubs
    histogram = Counter()
    for setting in product(*(tuple(pairings(group)) for group in groups)):
        mate = {}
        for pairs in setting:
            for a, b in pairs:
                mate[a], mate[b] = b, a
        visited = set()
        circuits = 0
        for start in edge:
            if start in visited:
                continue
            circuits += 1
            p = start
            while p not in visited:
                visited.update((p, edge[p]))
                p = mate[edge[p]]
        histogram[circuits] += 1
    return histogram


def main():
    seen = set()
    samples = {"RRR", "RBB", "RMM", "RRBB", "RBRB", "RBMM", "MMMM", "RMMMM"}
    for n in range(3, 7):
        states = open_paths(n)
        even = checked = 0
        for letters in product("RBM", repeat=n):
            word = "".join(letters)
            m = word.count("M")
            colors = "".join({"R":"00", "B":"11", "M":"01"}[c] for c in word)
            counts = Counter((sum(colors[i] != colors[j] for i,j in paths), h)
                             for paths,h in states)
            K = [sum((2**h)*counts[c,h] for h in (0,1)) for c in range(n+1)]
            assert all(sum(v*s**i for i,v in enumerate(K)) == trace(word,s)
                       for s in range(n+1))
            checked += 1
            if m % 2:
                continue
            even += 1
            a,b = sorted((colors.count("0")//2,colors.count("1")//2), reverse=True)
            rows = [[v*prod(range(1,2*t,2)) for v in rose(t,b)] for t in range(b+1)]
            residual = [0]*(b+2)
            for (c,h), v in counts.items():
                add_scaled(residual, rows[c//2], v, h)
            effective = K[::2][:b+1]
            effective.extend([0]*(b+1-len(effective)))
            if m:
                effective[m//2-1] += m-1
                effective[m//2] -= m
            else:
                effective[0] -= 2
            assert min(effective) >= 0 and sum(effective) == 3**n-int(m==0)
            # Recover each coefficient by triangular elimination on the raw closure.
            remaining = residual.copy()
            if not m:
                add_scaled(remaining, rows[0], -1, 1)
            for t, row in enumerate(rows):
                coefficient, rest = divmod(remaining[b-t], row[-1])
                assert rest == 0 and coefficient == effective[t]
                add_scaled(remaining,row,-coefficient)
            assert not any(remaining)
            key = tuple(effective)
            if key not in seen:
                polynomial = Poly(sum(v*q**i for i,v in enumerate(key)), q)
                for factor,_ in polynomial.sqf_list()[1]:
                    assert factor.count_roots(-oo, 0) == factor.degree()
                seen.add(key)
            closed = residual
            for j in range(a):
                closed = times_linear(closed, 2*j)
            assert all(closed[i] >= closed[i+1] for i in range(closed.index(max(closed)),len(closed)-1))
            assert all(closed[i] <= closed[i+1] for i in range(closed.index(max(closed))))
            if word in samples:
                actual = direct_graph(word, colors)
                predicted = {i:v for i,v in enumerate(closed) if v}
                assert actual == predicted
                print(f"  {word} complete systems={sum(actual.values())}, J degrees 1..max={[actual[k] for k in range(1,max(actual)+1)]}")
        print(f"n={n}: all labeled words={checked}, even-hub words={even}, open settings per word={len(states)}")
    print(f"Exact nonpositive-root certificates (distinct coefficient tuples)={len(seen)}")


if __name__ == "__main__":
    main()
