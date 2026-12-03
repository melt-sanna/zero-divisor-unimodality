"""Inverse Z of nested matroids and all terminal free-extension multiplicities."""
from math import comb


def add_coloop(rows):
    out = [[0] * (h + 1) for h in range(len(rows) + 1)]
    for h, p in enumerate(rows):
        for i, a in enumerate(p):
            out[h][i] += a
            out[h + 1][i] += a
            out[h + 1][i + 1] += a
    return out


def extend(rows, count):
    if count == 0:
        return rows
    rank = len(rows) - 1
    lower = [[0] * (h + 1) for h in range(rank)]
    for h, p in enumerate(rows[:-1]):
        for j in range(min(rank - 1 - h, count) + 1):
            scale = comb(count, j)
            for k in range(j + 1):
                factor = scale * comb(j, k)
                for i, a in enumerate(p):
                    lower[h+j][i+k] += factor * a
    sums = [0] * (rank + 1)
    for h, p in enumerate(lower):
        for i, a in enumerate(p):
            sums[i] += (-1)**(rank-1-h) * a
    return lower + [[sums[min(i, rank-i)] for i in range(rank+1)]]


def tests(p):
    r = len(p) - 1
    yield p[0]
    for i in range(1, (r+1)//2):
        yield p[i]**2 - p[i-1]*p[i+1]
    if r >= 2:
        yield p[r//2] - p[r//2-1]


def certificate(rows):
    r = len(rows)-1
    values = [list(tests(extend(rows, n)[-1])) for n in range(2*r-1)]
    for column in zip(*values):
        diffs = list(column)
        assert diffs[0] > 0, (rows, diffs)
        while diffs:
            assert diffs[0] >= 0, (rows, diffs)
            diffs = [b-a for a,b in zip(diffs,diffs[1:])]


def search(max_rank, prefix_bound):
    counts = [0] * (max_rank+1)
    def visit(rows):
        rows = add_coloop(rows)
        r = len(rows)-1
        certificate(rows)
        counts[r] += 1
        if r < max_rank:
            for n in range(1 if r == 1 else prefix_bound+1):
                visit(extend(rows, n))
    visit([[1]])
    return counts[1:]


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('rank', type=int)
    parser.add_argument('bound', type=int)
    args = parser.parse_args()
    print('Counts by rank, all terminal multiplicities certified:', search(args.rank,args.bound))
