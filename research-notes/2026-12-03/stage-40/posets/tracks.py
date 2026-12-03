"""Exact descent distributions for equal-length chains with additional rank covers."""

from argparse import ArgumentParser
from itertools import permutations
from math import comb
from random import Random
from time import perf_counter

from sympy import Poly, oo, symbols


def distribution(width, transitions, return_deletions=False):
    height = len(transitions) + 1
    size = width * height
    # Every extension is a word over at most width symbols. No coefficient carries.
    bits = size * width.bit_length() + 2
    limit = (1 << bits) - 1
    level = {(0,) * width: [1] + [0] * (width - 1)}
    def unpack(value):
        out = []
        while value:
            out.append(value & limit)
            value >>= bits
        return out
    for length in range(size):
        if return_deletions and length == size-1:
            deletions = [unpack(sum(level[tuple(height-(i==j) for i in range(width))]))
                         for j in range(width)]
        nxt = {}
        for counts, polys in level.items():
            for j, rank in enumerate(counts):
                if rank == height:
                    continue
                if rank and any(counts[i] < rank for i in transitions[rank-1][j]):
                    continue
                after = counts[:j] + (rank+1,) + counts[j+1:]
                target = nxt.setdefault(after, [0] * width)
                label = width*rank+j
                target[j] += sum(
                    poly << (bits if length and width*(counts[i]-1)+i > label else 0)
                    for i,poly in enumerate(polys))
        level = nxt
    coefs = unpack(sum(level[(height,) * width]))
    return (coefs,deletions) if return_deletions else coefs


def gamma(coefs):
    degree = len(coefs)-1
    assert coefs == coefs[::-1]
    out = []
    for i in range(degree//2 + 1):
        out.append(coefs[i]-sum(v*comb(degree-2*j, i-j) for j,v in enumerate(out)))
    assert all(v >= 0 for v in out)
    return out


def real_gamma(coefs):
    x = symbols("x")
    p = Poly.from_list(coefs[::-1], x)
    if p.degree() == 0:
        return True
    q = p.sqf_part()
    return q.count_roots(-oo,0) == q.degree()


def random_matrix(rng, width, rate):
    return [tuple(i for i in range(width) if i != j and rng.random() < rate)
            for j in range(width)]


def small_audit():
    width = 3
    trans = [[(1,),(),(0,)]]
    w = distribution(width, trans)
    direct = [0]*6
    edges = [(j,3+j) for j in range(3)]+[(1,3),(0,5)]
    for word in permutations(range(6)):
        if all(word.index(i)<word.index(j) for i,j in edges):
            direct[sum(a>b for a,b in zip(word,word[1:]))] += 1
    while direct[-1] == 0:
        direct.pop()
    assert w == direct
    assert real_gamma(gamma(w))
    assert not real_gamma([1,2,3])
    print("literal 6-element permutation audit", w, flush=True)


def main():
    p = ArgumentParser()
    p.add_argument("--width", type=int, default=3)
    p.add_argument("--height", type=int, default=8)
    p.add_argument("--samples", type=int, default=60)
    p.add_argument("--seed", type=int, default=20261130)
    args=p.parse_args()
    small_audit()
    rng=Random(args.seed)
    start=perf_counter()
    for j in range(args.samples):
        rates = (0.04,0.10,0.20,0.35,0.5,0.65)
        transitions=[random_matrix(rng,args.width,rates[j%len(rates)])
                     for _ in range(args.height-1)]
        w=distribution(args.width,transitions)
        g=gamma(w)
        if not real_gamma(g):
            print("NONREAL",j,transitions,w,g,flush=True)
            return
    print("all real by exact square-free root count",
          f"width={args.width} height={args.height} samples={args.samples} seed={args.seed}",
          f"seconds={perf_counter()-start:.2f}",flush=True)


if __name__=="__main__":
    main()
