"""Check the two fixed closures and their formal mixture by two integer methods."""
from collections import Counter
from math import comb
from pathlib import Path
import sys

UNDIRECTED = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(UNDIRECTED / "data-audit"))
sys.path.insert(0, str(UNDIRECTED))
from reconstruct_small import counts
from check_hub_cycle import open_paths


def pair_cycles(first, second):
    """Number of alternating cycles in two matchings on the same labels."""
    remaining = set(first)
    cycles = 0
    while remaining:
        start = current = next(iter(remaining))
        while current in remaining:
            partner = first[current]
            remaining.remove(current)
            remaining.remove(partner)
            current = second[partner]
        assert current == start
        cycles += 1
    return cycles


def as_map(edges):
    return {x: y for a, b in edges for x, y in ((a, b), (b, a))}


def cross_row(offset):
    # The exposed leaves on each ring are indexed 2*i and 2*i+1.
    # The term x^h retains any circuit closed on that side before gluing.
    side = Counter((tuple(pairs), h) for pairs, h in open_paths(6))
    matching = {pairs: as_map(pairs) for pairs, _ in side}
    wiring = [2*((i+offset*j) % 6)+j for i in range(6) for j in (0, 1)]
    inverse = {right: left for left, right in enumerate(wiring)}
    pulled = {pairs: {a: inverse[mates[wiring[a]]] for a in range(12)}
              for pairs, mates in matching.items()}
    joint = Counter()
    for (first, h1), left_count in side.items():
        for (second, h2), right_count in side.items():
            k = h1+h2+pair_cycles(matching[first], pulled[second])
            joint[k] += left_count*right_count
    return [joint[k] for k in range(max(joint)+1)]


def boundary_maps(offset):
    # The edge between the two ports numbered 0 on their own side is the bridge.
    default = [(2*i, 2*i+1) for i in range(12) if i not in (0, 6)]
    default.append((1, 13))
    cross = [(2*i+j, 12+2*((i+offset*j) % 6)+j)
             for i in range(6) for j in (0, 1) if (i, j) != (0, 0)]
    return as_map(default), as_map(cross)


def verify():
    rings = [(s+i, s+(i+1) % 6) for s in (0, 6) for i in range(6)]
    local = [(i, i) for i in range(12) if i not in (0, 6)]
    reference = [0]+[comb(12, j)*2**(12-j) for j in range(13)]
    assert counts(12, rings+local+[(0, 6)]*2) == reference
    print("default closed graph", reference, "systems", sum(reference))
    for offset in [2, 3]:
        cross = [(i, 6+(i+s) % 6) for i in range(6) for s in (0, offset)]
        row = cross_row(offset)
        assert row == counts(12, rings+cross)
        assert sum(row) == 3**12
        mixed = [2*v+(row[k] if k < len(row) else 0)
                 for k, v in enumerate(reference)]
        assert mixed[2] > mixed[3] < mixed[4]
        values = {x: sum(v*x**k for k, v in enumerate(mixed))
                  for x in (-4, -1, 1, 2)}
        assert values[1] == 3**13 and values[-4] and values[-1]
        valuation = (values[2] & -values[2]).bit_length()-1
        assert valuation == {2: 13, 3: 14}[offset]
        a, b = boundary_maps(offset)
        distance = 11-pair_cycles(a, b)
        assert (sum(k<12<=v for k, v in a.items()),
                sum(k<12<=v for k, v in b.items())) == (1, 11)
        print("shift", offset, "cross graph", row, "systems", sum(row))
        print("formal mixture degrees 2,3,4", mixed[2:5],
              "evaluations", values, "v2 at 2", valuation,
              "boundary switch distance", distance)


if __name__ == "__main__":
    verify()
