"""Exact, reproducible stress test for irregular bundles with one or two large widths."""
from itertools import product
from necklace import necklace


def inspect(widths):
    u = widths.index(min(widths))
    p = necklace(widths[u:]+widths[:u])
    assert all(a > 0 for a in p[1:])
    lc = [i for i in range(2, len(p)-1) if p[i]**2 < p[i-1]*p[i+1]]
    equal = [i for i in range(2, len(p)-1) if p[i]**2 == p[i-1]*p[i+1]]
    falling = False
    valley = False
    for a, b in zip(p, p[1:]):
        valley |= falling and a < b
        falling |= a > b
    return lc, equal, valley


if __name__ == "__main__":
    counts = [0, 0, 0, 0]
    for n, m, h in product((3, 4, 6, 10, 18), (2, 3, 4, 5, 6, 8, 12), (10, 30, 80)):
        for j in range(1, n // 2 + 1):
            widths = [m] * n
            widths[0] += 2*h
            widths[j] += 4*h
            lc, equal, valley = inspect(widths)
            counts[0] += 1
            counts[1] += bool(lc)
            counts[2] += bool(equal)
            counts[3] += valley
            if lc or valley:
                print("witness", widths, lc, equal, valley, flush=True)
    print("cases, failed LC, interior LC equality, failed unimodality", counts)


