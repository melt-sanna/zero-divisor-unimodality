"""Enumerate full labelled transition systems and count actual circuits."""
from collections import Counter
from itertools import product
from math import prod


def matchings(stubs):
    if not stubs:
        yield ()
    else:
        a, *rest = stubs
        for j, b in enumerate(rest):
            for tail in matchings(rest[:j] + rest[j+1:]):
                yield ((a,b),) + tail


def local_map(settings):
    return {a:b for pairs in settings for p,q in pairs for a,b in ((p,q),(q,p))}


def direct_circuits(edges, matching):
    # Alternate edge mates and local mates, crossing each labelled edge once.
    remaining = set(range(len(edges)))
    count = 0
    while remaining:
        stub = 2 * next(iter(remaining))
        while stub//2 in remaining:
            remaining.remove(stub//2)
            stub = matching[stub ^ 1]
        count += 1
    return count


def mixed_pairs(ports, interior):
    blue = set(ports[1])
    mixed = 0
    for red in ports[0]:
        end = red ^ 1
        while end in interior:
            end = interior[end] ^ 1
        mixed += end in blue
    assert mixed % 2 == 0
    return mixed//2


def conditional(a,b,t,free):
    row = [0]*free + [prod(range(1, 2*t, 2))]
    for i in [*range(a), *range(t,b)]:
        row = [2*i*p+q for p,q in zip(row+[0],[0]+row)]
    return Counter({k:v for k,v in enumerate(row) if v})


def check(name, vertices, edges, free=0):
    ports = [[] for _ in range(vertices)]
    for e,(u,v) in enumerate(edges):
        ports[u].append(2*e)
        ports[v].append(2*e+1)
    assert all(len(p)%2 == 0 for p in ports)
    a,b = sorted((len(ports[0])//2,len(ports[1])//2),reverse=True)
    choices = [list(matchings(p)) for p in ports]
    hist = Counter()
    total = Counter()
    for outside in product(*choices[2:]):
        t = mixed_pairs(ports, local_map(outside))
        hist[t] += 1
        exact = Counter()
        for closure in product(*choices[:2]):
            exact[free+direct_circuits(edges,local_map(closure+outside))] += 1
        assert exact == conditional(a,b,t,free), (name,t,exact)
        total.update(exact)
    assert sum(total.values()) == prod(map(len,choices))
    seq = [total[i] for i in range(max(total)+1)]
    peak = seq.index(max(seq))
    assert seq[:peak+1] == sorted(seq[:peak+1]) and seq[peak:] == sorted(seq[peak:],reverse=True)
    print(f"{name}: half-degrees={a},{b} mixed-pair settings={dict(sorted(hist.items()))} "
          f"full settings={sum(seq)} coefficients={seq}")


if __name__ == "__main__":
    check("empty",2,[])
    check("isolates and free circles",5,[],3)
    check("one active terminal",3,[(0,0)]*2+[(0,2)]*2)
    check("terminal loops without mixed paths",3,[(0,0)]*2+[(1,1)],1)
    check("fixed mixed paths with unequal degrees",2,[(0,1)]*4+[(1,1)]*2)
    check("six mixed paths attainable",3,[(0,1)]*4+[(0,2)]*2+[(1,2)]*2)
    check("six-valent interior with odd red count",3,[(0,2)]*3+[(1,2)]*3+[(0,1)])
    check("eight-valent interior",3,[(0,2)]*4+[(1,2)]*4)
    check("two connected tree vertices",4,[(2,3),(2,0),(2,1),(2,1),(3,1),(3,0),(3,0),(0,1)])
    check("mixed tree and single-color component",5,[(0,2)]*2+[(1,2)]*2+[(0,3)]*2
          +[(1,4)]*2+[(0,0)])
    check("two mixed trees and a free circle",4,[(0,2)]*2+[(1,2)]*2+[(0,3)]*2+[(1,3)]*2,1)
