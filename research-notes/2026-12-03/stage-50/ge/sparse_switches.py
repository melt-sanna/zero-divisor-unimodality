"""Compare a four-port routing expansion with its two-root forest invariants."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
import random


def components(n, edges):
    labels = list(range(n))
    for u, v in edges:
        old, new = labels[v], labels[u]
        if old != new:
            labels = [new if i == old else i for i in labels]
    return labels


def forest_data(q, contacts, weights):
    """Weighted spanning rooted forests, trees, and unicycles through both roots."""
    h = q - 2
    layers = [0, 0, 0]
    for j in range(3):
        for active in combinations(range(len(contacts)), h+j):
            edges = [contacts[v] for v in active]
            parts = components(q, edges)
            if j == 0:
                admissible = len(set(parts)) == 2 and parts[0] != parts[1]
            elif j == 1:
                admissible = len(set(parts)) == 1
            else:
                degrees = Counter(x for edge in edges for x in edge)
                # Peel leaves; roots must be on the surviving unique cycle.
                while any(d == 1 for d in degrees.values()):
                    tip = next(v for v, d in degrees.items() if d == 1)
                    edge = next(e for e in edges if tip in e)
                    edges.remove(edge)
                    degrees.subtract(edge)
                admissible = len(set(parts)) == 1 and degrees[0] == degrees[1] == 2
            if admissible:
                layers[j] += prod(weights[v] for v in active)
    return layers


def enumerated(words, weights):
    n = len(weights)
    # The first two words are paths, the others are cycles of visited vertices.
    # Occurrences 0 and 1 at vertex v provide half-edges 4v+0,1 and 4v+2,3.
    visits = defaultdict(list)
    wiring = {}
    for k, word in enumerate(words):
        walk = []
        for v in word:
            first = 4*v + 2*len(visits[v])
            visits[v].append(k)
            walk.extend([first, first+1])
        if k < 2:
            walk = [4*n+2*k] + walk + [4*n+2*k+1]
        else:
            walk = walk[1:] + walk[:1]
        # For an open path, successive entries at indices (0,1),(2,3) are wires.
        for a, b in zip(walk[::2], walk[1::2]):
            wiring[a], wiring[b] = b, a
    contacts = [visits[v] for v in range(n)]
    assert all(len(x) == 2 for x in contacts)
    assert len(wiring) == 4*n+4
    by_pair = [[0]*(n+3) for _ in range(3)]
    for masks in product((1, 2, 3), repeat=n):
        seen = set()
        destinations = {}
        for root in (0, 1, 2, 3):
            if root in destinations:
                continue
            here = wiring[4*n+root]
            while here < 4*n:
                assert here not in seen
                mate = here ^ masks[here//4]
                seen.update((here, mate))
                here = wiring[mate]
            terminal = here-4*n
            destinations[root], destinations[terminal] = terminal, root
        if len(seen) != 4*n:
            continue
        flips = [i for i, m in enumerate(masks) if m != 1]
        by_pair[destinations[0]-1][len(flips)] += prod(weights[i] for i in flips)
    return contacts, by_pair


def check(words, weights, display=False):
    contacts, (a, b, c) = enumerated(words, weights)
    h = len(words)-2
    f, tree, unicycle = forest_data(len(words), contacts, weights)
    assert f*tree > 0
    assert not any(a[:h]+b[:h+1]+c[:h+1])
    assert a[h] == 2**h*f and b[h+1] == c[h+1] == 2**h*tree
    signed = b[h+2]-c[h+2]
    assert abs(signed) <= 2**(h+1)*unicycle
    assert tree**2 > 2*f*unicycle
    margin = (2**h*tree)**2 - a[h]*abs(signed)
    assert margin > 0
    if display:
        print("words", words, "weights", weights)
        print("h F T U", h, f, tree, unicycle, "signed difference", signed,
              "leading margin", margin)
        print("A,B,C by switch degree", a[:len(weights)+1], b[:len(weights)+1],
              c[:len(weights)+1])
    return h


def main():
    check([[0,1,2],[0,1,2]], [1,2,3], True)
    check([[0,3,2],[1,3,4],[0,1,2,4]], [1,2,1,3,2], True)
    check([[0,5,2],[4,3,5],[0,1,2],[1,3,4]], [1,1,2,1,2,3], True)
    rng = random.Random(5019)
    counts = Counter()
    for n in range(2, 8):
        for _ in range(12):
            h = rng.randrange(min(n-1, 4))
            q = h + 2
            # A random tree ensures every contact graph is connected.
            edges = [(v, rng.randrange(v)) for v in range(1, q)]
            edges += [(rng.randrange(q), rng.randrange(q)) for _ in range(n+1-q)]
            words = [[] for _ in range(q)]
            for v, (s, t) in enumerate(edges):
                words[s].append(v)
                words[t].append(v)
            for word in words:
                rng.shuffle(word)
            counts[check(words, [rng.randrange(1, 5) for _ in range(n)])] += 1
    print("fixed-seed additional checks by number of initial circuits", dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
