"""Exhaustive 9x9 length-18 classification by exact perimeter budgets."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "obstruction"))
from dual_low9 import edges, equal_bonds, ferrers, g, length, perimeter, small_at_corner

def candidates():
    left = small_at_corner(False)
    right = small_at_corner(True)
    for b in left:
        for c in right:
            if b & c:
                continue
            a = g.all ^ (b | c)
            if a & 257 == 257 and perimeter(a) == 28 and g.connected(a):
                yield a,b,c
    # Reflect the board to put the perimeter-22 district at bottom left.
    for h in product(range(1,5), repeat=9):
        if sum(h) != 27 or max(h) != 4:
            continue
        if any(h[i] < min(max(h[:i]),max(h[i+1:])) for i in range(1,8)):
            continue
        a = sum(1 << (9*r+c) for c in range(9) for r in range(h[c]))
        assert perimeter(a) == 26
        for b in left:
            if a & b:
                continue
            c = g.all ^ (a | b)
            if c >> 80 and perimeter(c) == 24 and g.connected(c):
                yield a,b,c

@lru_cache(None)
def exact(u, limit):
    return equal_bonds(u,limit)[1]

def main():
    histogram = Counter()
    non = 0
    trapped = 0
    witnesses = []
    for state in candidates():
        assert length(state) == 18
        ideals = sum(map(ferrers,state))
        histogram[perimeter(state[0]),ideals] += 1
        if ideals:
            continue
        non += 1
        for a,b in combinations(state,2):
            old = edges(a|b)-edges(a)-edges(b)
            if old > 1 and exact(a|b,old-1):
                break
        else:
            trapped += 1
            witnesses.append(state)
    print("normalized state counts by (top perimeter, number of corner ideals)", sorted(histogram.items()))
    print("no ideal",non,"with no strict descent",trapped)
    print("witnesses",witnesses[:10])

if __name__ == "__main__":
    main()
