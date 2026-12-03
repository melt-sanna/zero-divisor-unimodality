"""Ranks of the mod-two placement invariants, including absolute positions."""

import argparse
from collections import defaultdict
from itertools import combinations


DIRS = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def triangle(side):
    return [(x, y) for x in range(side) for y in range(side-x)]


class Basis:
    def __init__(self):
        self.pivots = {}

    def add(self, row):
        while row:
            lead = row.bit_length() - 1
            if lead not in self.pivots:
                self.pivots[lead] = row
                return
            row ^= self.pivots[lead]

    def __len__(self):
        return len(self.pivots)


def generate(side):
    points = triangle(side)
    index = {p: i for i,p in enumerate(points)}
    neighbours = []
    for x,y in points:
        neighbours.append({index[x+dx,y+dy] for dx,dy in DIRS if (x+dx,y+dy) in index})
    placed = sorted({sum(1 << j for j in (a,b,c)) for a,nb in enumerate(neighbours)
                     for b,c in combinations(nb,2)})
    contains = defaultdict(list)
    masks = []
    for i,t in enumerate(placed):
        cells = [k for k in range(len(points)) if t >> k & 1]
        masks.append(cells)
        for k in cells:
            contains[k].append(i)
    covers = defaultdict(list)
    for i,cells in enumerate(masks):
        adjacent = set.union(*(neighbours[k] for k in cells))
        nearby = {j for k in adjacent for j in contains[k] if j>i}
        for j in nearby:
            if not placed[i] & placed[j]:
                covers[placed[i] | placed[j]].append((i,j))
    return points, placed, contains, covers


def analyze(side):
    points, placed, contains, covers = generate(side)
    tile_incidence = Basis()
    for row in placed:
        tile_incidence.add(row)
    swaps = Basis()
    relations = 0
    for pairs in covers.values():
        i,j = pairs[0]
        for k,l in pairs[1:]:
            swaps.add((1 << i) ^ (1 << j) ^ (1 << k) ^ (1 << l))
            relations += 1
    extra = len(placed) - len(swaps) - len(tile_incidence)
    print(f"side={side} cells={len(points)} placements={len(placed)} "
          f"relations={relations} swap_rank={len(swaps)} cell_rank={len(tile_incidence)} "
          f"extra_F2={extra}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sides", type=int, nargs="+")
    for n in parser.parse_args().sides:
        analyze(n)
