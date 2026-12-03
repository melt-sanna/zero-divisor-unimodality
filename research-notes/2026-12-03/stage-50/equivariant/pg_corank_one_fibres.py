"""Exact Fourier-fibre check, n=5,k=4,q=2,i=j=1, shared a=0."""
from itertools import permutations, product, combinations
from functools import cache
from fractions import Fraction


def gl(n):
    vectors = range(1, 2**n)
    for basis in permutations(vectors, n):
        images = [0]
        for col in basis:
            images += [x ^ col for x in images]
        if len(set(images)) == 2**n:
            yield tuple(images)


def compose(g, h):
    return tuple(g[x] for x in h)


def inv(g):
    return tuple(g.index(x) for x in range(len(g)))


def st2(nonzero, g):
    return sum(g[x] == x for x in nonzero) - 1


planes = sorted({tuple(sorted((x, y, x ^ y))) for x, y in combinations(range(1, 8), 2)})


@cache
def fixed_planes(h):
    return tuple(p for p in planes if tuple(sorted(h[x] for x in p)) == p)


@cache
def st3(h):
    ps = fixed_planes(h)
    flags = sum(sum(h[x] == x for x in p) for p in ps)
    return 1 - sum(h[x] == x for x in range(1, 8)) - len(ps) + flags


def character(g, h, xi):
    s = st3(h)
    def marks(image):
        return sum(st2(p,h) for p in fixed_planes(h) if all(not x or x in p for x in image))
    hook = marks(()) - s
    lines = [x for x in range(1,4) if g[x] == x]
    balanced = sum(marks([xi[x]]) * marks([xi[y]]) for x,y in permutations(lines,2))
    t = st2(range(1,4),g)
    endpoint = hook * t * (s + t * marks(xi))
    return balanced - endpoint


def psd_rank(mat):
    # Exact symmetric Gaussian elimination. A zero diagonal in a PSD
    # matrix forces the entire corresponding row to vanish.
    a = [list(map(Fraction,row)) for row in mat]
    rank = 0
    while a:
        d = a[0][0]
        if d < 0 or (not d and any(a[0])):
            return None
        if d:
            rank += 1
        a = [[a[i][j] - (a[i][0]*a[0][j]/d if d else 0)
              for j in range(1,len(a))] for i in range(1,len(a))]
    return rank


if __name__ == '__main__':
    for rank, xi in [(1,(0,1,0,1)),(2,(0,1,2,3))]:
        stab = [(g,h) for g,h in product(gl(2),gl(3)) if compose(xi,g)==compose(h,xi)]
        chars = {(g,h):character(g,h,xi) for g,h in stab}
        kernel = [[chars[compose(inv(g),j),compose(inv(h),k)] for j,k in stab] for g,h in stab]
        print('rank',rank,'group',len(stab),'character degree',kernel[0][0],'PSD rank',psd_rank(kernel))
