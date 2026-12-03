"""Inverse Z after simultaneous rank drops on projective/free blocks."""
from fractions import Fraction
from functools import cache
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from truncated_products import gaussian


@cache
def subspaces(s, a, q):
    return gaussian(s, a, q)


@cache
def pg_with_coloops(q, a, j):
    pg = [subspaces(a, i, q) * q ** (comb(i, 2) + comb(a-i, 2)) for i in range(a+1)]
    return tuple(sum(pg[i] * comb(j, k-i) for i in range(max(k-j, 0), min(k, a)+1))
                 for k in range(a+j+1))


@cache
def layer(q, s, m, h):
    values = [0] * (h+1)
    for a in range(max(0, h-m), min(s, h)+1):
        n = subspaces(s, a, q) * comb(m, h-a)
        for i, v in enumerate(pg_with_coloops(q, a, h-a)):
            values[i] += n*v
    return tuple(values)


@cache
def truncation(q, s, m, r):
    assert 1 <= r <= s+m
    a = [0] * (r//2+1)
    for h in range(r):
        sign = (-1)**(r-1-h)
        for i, v in enumerate(layer(q, s, m, h)[:len(a)]):
            a[i] += sign*v
    return tuple(a[min(i,r-i)] for i in range(r+1))


@cache
def block_delta(q, d, j):
    r = d+j
    before = layer(q, d, j, r-1)
    after = truncation(q, d, j, r-1)
    return tuple(after[min(i,r-i)] - before[min(i,r-i)] for i in range(r+1))


def at(base, delta, t):
    return tuple(a+t*b for a,b in zip(base,delta))


def minimum_gap_points(base, delta, bound, i):
    """Endpoints and the two nearest integers to the quadratic's minimum."""
    b, d = base, delta
    a2 = d[i]**2 - d[i-1]*d[i+1]
    a1 = 2*b[i]*d[i] - b[i-1]*d[i+1] - d[i-1]*b[i+1]
    points = {0, bound}
    if a2 > 0:
        near = -a1//(2*a2)
        points.update(n for n in (near, near+1) if 0 <= n <= bound)
    return points


def run():
    q, d, j, b = 17, 4, 1, 4
    known = at(truncation(q, d+b, q**4, 5), block_delta(q, d, j), q**16)
    assert known[:3] == (1367432169863264385040621589,1604275384447811244361679510,
                         1648248575127069559732389010)
    print("Public coalescence witness at q=17, inverse Z:",known)
    best, cells, indices = None, 0, 0
    for q in (2,3,5,17,97):
        for d in range(1,9):
            for j in range(1,7):
                r = d+j
                for b in sorted({1,2,d,2*d}):
                    colors = q**max(d,b)
                    for m in {j, max(j,colors//2), colors}:
                        if not j <= m <= colors:
                            continue
                        base = truncation(q, d+b, m, r)
                        delta = block_delta(q,d,j)
                        cap = comb(m,j)*q**(d*b-max(d,b))
                        for i in range(1,r//2+1):
                            for n in minimum_gap_points(base,delta,cap,i):
                                y = at(base,delta,n)
                                gap = y[i]**2 - y[i-1]*y[i+1]
                                assert min(y)>0 and gap>0, (q,d,j,b,m,n,i,y)
                            y = at(base,delta,cap)
                            ratio = Fraction(y[i]**2, y[i-1]*y[i+1])
                            if best is None or ratio < best[0]:
                                best = ratio,(q,d,j,b,m,cap,i)
                            indices += 1
                        cells += 1
    print("Parameter boxes tested, allowing all integer block counts from zero to each cap:",cells)
    print("Quadratic determinant ranges checked:",indices)
    ratio, case = best
    print("Closest full-code case by ratio, (q,d,j,b,m,B,i):",case)
    print("Its excess over one, numerator / denominator:",ratio.numerator-ratio.denominator,
          "/",ratio.denominator)


if __name__ == "__main__":
    run()
