"""Exact independence-polynomial search for bilinear local F2 algebras."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import comb
import random


def quotient_counts(n, form):
    """Number of compatible supports with a anisotropic and b isotropic classes."""
    vectors = range(1, 2**n)
    adj = [0] * len(vectors)
    diagonal = []
    for i, u in enumerate(vectors):
        row = [0] * n
        for h in range(n):
            if u >> h & 1:
                for j in range(n):
                    row[j] ^= form[h][j]
        def value(v):
            z = 0
            for j in range(n):
                if v >> j & 1:
                    z ^= row[j]
            return z
        diagonal.append(bool(value(u)))
        for j, v in enumerate(vectors):
            if u != v and value(v):
                adj[i] |= 1 << j

    @lru_cache(None)
    def count(mask):
        if not mask:
            return Counter({(0, 0): 1})
        bit = mask & -mask
        v = bit.bit_length() - 1
        rest = mask ^ bit
        out = count(rest).copy()
        for (a, b), number in count(rest & adj[v]).items():
            out[a + diagonal[v], b + (not diagonal[v])] += number
        return out
    return count((1 << len(vectors)) - 1)


def coefficients(counts, t):
    """Expand with inclusion-exclusion for the nonempty fiber choices."""
    total = Counter()
    for (a, b), number in counts.items():
        for j in range(a + 1):
            total[j, b] += (-1)**(a-j) * comb(a, j) * number * t**b
    coeff = [0] * (1 + max(a*t+b for a,b in counts))
    for (j, b), number in total.items():
        if number:
            c = 1
            for k in range(j*t+1):
                coeff[b+k] += number*c
                c = c*(j*t-k)//(k+1)
    coeff[1] += t-1
    return coeff


def valley(seq):
    fell = False
    for k in range(1, len(seq)):
        if fell and seq[k] > seq[k-1]:
            return k
        fell |= seq[k] < seq[k-1]


def search(n, w, trials):
    rng = random.Random(20261130 + 10*n+w)
    for sample in range(trials):
        form = [[0]*n for _ in range(n)]
        for i,j in combinations_with_replacement(range(n), 2):
            form[i][j] = form[j][i] = (0 if i==j and sample%3==0
                                        else rng.randrange(2**w))
        counts = quotient_counts(n, form)
        for t in (2**w, 2**(w+1)):
            seq = coefficients(counts, t)
            k = valley(seq)
            if k:
                print(n,w,t,form,k,seq[k-2:k+1],flush=True)
                return
    print('no witness',n,w,trials,flush=True)


if __name__ == '__main__':
    import sys
    search(*map(int,sys.argv[1:]))
