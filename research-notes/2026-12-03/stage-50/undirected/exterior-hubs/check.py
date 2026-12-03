"""All two-hub closures of the marked six-cycle bridge, with labelled leaves."""
import sys
from pathlib import Path
from itertools import product, combinations_with_replacement
from collections import Counter
from math import prod, factorial
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check_hub_cycle import open_paths, times_linear

N = 6
# Pack a monomial z^cross x^h into a private integer digit. h<=2 on two sides.
BITS = 24
SHIFT = 4
MASK = (1 << BITS)-1


def signatures():
    settings = open_paths(N)
    # 0 is the marked stub; compress symmetric swaps at each unmarked vertex.
    classes = Counter()
    for marked, *pairs in product(range(2), *([range(3)]*(N-1))):
        leaves = [None, marked]
        for p in pairs:
            leaves.extend(((0,0),(0,1),(1,1))[p])
        by_end = [0,0]
        for paths, h in settings:
            cross = 0
            for a,b in paths:
                if a == 0:
                    end = leaves[b]
                else:
                    cross += leaves[a] != leaves[b]
            by_end[end] += 1 << (BITS*(SHIFT*cross+h))
        classes[(sum(leaves[1:]), *by_end)] += 2**pairs.count(1)
    return classes


def closure_rows(blue):
    a,b = sorted((blue//2, (4*N-2-blue)//2),reverse=True)
    rows = []
    for t in range(b+1):
        row = [prod(range(1,2*t,2))]
        for j in [*range(a), *range(t,b)]:
            row = times_linear(row,2*j)
        rows.append(row)
    return rows


def main():
    states = signatures()
    assert sum(states.values()) == 2**(2*N-1)
    rows = {b:closure_rows(b) for b in range(0,4*N-1,2)}
    total = cases = 0
    distinct = set()
    non_lc = 0
    for left,right in combinations_with_replacement(states,2):
        blue,l0,l1 = left
        red,r0,r1 = right
        degree = blue+red
        if degree%2:
            continue
        packed = l0*r0+l1*r1+((l0*r1+l1*r0) << (BITS*SHIFT))
        poly = [0]*(2*N+2)
        for t,row in enumerate(rows[degree]):
            digit = packed >> (BITS*SHIFT*2*t)
            for h in range(3):
                count = digit & MASK
                for k,c in enumerate(row,h):
                    poly[k] += count*c
                digit >>= BITS
        assert sum(poly) == 3**(2*N)*prod(range(1,degree,2))*prod(range(1,4*N-2-degree,2))
        assert not any(poly[i]>poly[i+1] and max(poly[i+1:])>poly[i+1] for i in range(len(poly)-1))
        non_lc += any(b*b<a*c for a,b,c in zip(poly,poly[1:],poly[2:]))
        distinct.add(tuple(poly))
        cases += 1
        total += states[left]*states[right]*(1 if left==right else 2)
    assert total == 2**(4*N-3)
    print('side signatures',len(states),'unordered pairs tested',cases,'labelled even colorings',total,'distinct histograms',len(distinct),'non-log-concave pairs',non_lc)


if __name__ == '__main__':
    main()
