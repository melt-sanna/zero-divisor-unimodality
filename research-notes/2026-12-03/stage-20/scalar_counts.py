"""Exact independent-set counts for the scalar-product local rings in LOG.md."""
from functools import cache
from math import comb, factorial
from collections import defaultdict
from argparse import ArgumentParser


@cache
def gaussian(n, k):
    if k < 0 or k > n:
        return 0
    if k == 0:
        return 1
    return gaussian(n - 1, k - 1) + (1 << k) * gaussian(n - 1, k)


@cache
def alternating_spaces(n, k):
    if k < 0 or 2 * k > n:
        return 0
    top = bottom = 1
    for i in range(k):
        top *= 2 ** (n - i) - 2 ** i
        bottom *= 2 ** k - 2 ** i
    assert top % bottom == 0
    return top // bottom


def isotropic_spaces(n, alternating, k):
    if alternating:
        return alternating_spaces(n, k)
    if n % 2:
        return alternating_spaces(n - 1, k)
    return (1 << k) * alternating_spaces(n - 2, k) + alternating_spaces(n - 2, k - 1)


def choose_odd(n, alternating):
    if alternating:
        return []
    alternating_count = n % 2
    nonalternating_count = 2 ** (n - 1) - alternating_count
    return [(kind, count) for kind, count in
            [(True, alternating_count), (False, nonalternating_count)] if count]


def even_only(d, w):
    result = [1, w * 2 ** d - 1]
    if d == 0:
        return result
    # From rank two onwards there are no vertices in the radical.
    size = w * (2 ** d - 1)
    for k in range(1, d + 1):
        if k == 1 or k % 2 == 0:
            numerator = size * w * 2 ** (d - k)
            denominator = k + 1
        else:
            numerator = size * w * (2 ** (d - k + 1) - 1)
            denominator = 2 * (k + 1)
        assert numerator % denominator == 0
        size = numerator // denominator
        result.append(size)
    return result


def spanning_rows(w, max_rank):
    rows = []
    for r in range(max_rank + 1):
        n = w * (1 << r) - 1
        row = [1]
        for u in range(1, n + 1):
            row.append(row[-1] * (n + 1 - u) // u)
        for s, subrow in enumerate(rows):
            multiplicity = gaussian(r, s)
            for u, value in enumerate(subrow):
                row[u] -= multiplicity * value
        assert min(row) >= 0
        rows.append(row)
    return rows


def counts(d, w):
    if d < 1 or w < 2:
        raise ValueError("positive dimension and socle size at least two required")
    rows = spanning_rows(w, (d - 1) // 2)
    # Start with the marked odd vector. Marked vertices contribute w lifts.
    frames = dict(choose_odd(d, False))
    result = even_only(d - 1, w) if d % 2 else even_only(d - 2, 2 * w)
    for e in range(d):
        n = d - 1 - e
        next_frames = defaultdict(int)
        for kind, frame_count in frames.items():
            for k2, multiplicity in choose_odd(n, kind):
                next_frames[k2] += frame_count * multiplicity
        for r in range(n // 2 + 1):
            number = sum(c * isotropic_spaces(n, kind, r) for kind, c in frames.items())
            if not number:
                continue
            scale = number * w ** (e + 1)
            # Each coefficient has e unordered even vertices and u+1 possible odd roots.
            for u, ways in enumerate(rows[r]):
                k = 1 + e + u
                if len(result) <= k:
                    result.extend([0] * (k + 1 - len(result)))
                term, remainder = divmod(scale * ways, factorial(e) * (u + 1))
                assert remainder == 0, (d, w, e, r, u, remainder)
                result[k] += term
        frames = next_frames
        if not frames:
            break
    while result[-1] == 0:
        result.pop()
    assert result[1] == w * 2 ** d - 1
    return result


def literal(d, w):
    neighbors = []
    for a in range(1, w * 2 ** d):
        row = sum(1 << (b - 1) for b in range(a + 1, w * 2 ** d)
                  if ((a // w) & (b // w)).bit_count() % 2 == 1)
        neighbors.append(row)

    @cache
    def poly(mask):
        if not mask:
            return (1,)
        bit = mask & -mask
        rest = mask ^ bit
        omit, take = poly(rest), poly(rest & neighbors[bit.bit_length()-1])
        result = list(omit) + [0] * max(0, 1 + len(take) - len(omit))
        for k, num in enumerate(take):
            result[k+1] += num
        return tuple(result)

    return list(poly((1 << len(neighbors)) - 1))


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--dimension", type=int, nargs=2, default=[1, 14])
    p.add_argument("--fiber", type=int, nargs="+", default=[2, 4])
    p.add_argument("--literal-dimension", type=int, default=4)
    args = p.parse_args()
    for w in args.fiber:
        for d in range(args.dimension[0], args.dimension[1] + 1):
            a = counts(d, w)
            if d <= args.literal_dimension and (1 << d) * w <= 128:
                assert a == literal(d, w), (d, w)
            drops = [i for i in range(1, len(a)) if a[i] < a[i-1]]
            rises = [i for i in range(1, len(a)) if a[i] > a[i-1]]
            lc = [i for i in range(1, len(a)-1) if a[i]**2 < a[i-1]*a[i+1]]
            print(f"d={d} w={w} alpha={len(a)-1} unimodal={not drops or not rises or max(rises)<min(drops)} lc_fail={lc[:6]}")
