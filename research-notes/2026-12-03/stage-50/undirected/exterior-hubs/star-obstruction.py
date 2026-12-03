"""Two independent integer counts of internal circuits in a star of rings."""
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] /
                       "three-terminals" / "layers"))
from cyclic_open import table


def formula(n, private):
    good_weight = 1
    bad_weight = 3**private - 1
    a = 2*good_weight + 3*bad_weight
    b = 2*good_weight + bad_weight
    return [
        comb(n, k)*(a**(n-k) - b**(n-k))
        + (comb(n, k-1)*b**(n+1-k) if k else 0)
        for k in range(n+1)
    ] + [1]


def graph(n, private):
    edges = [(i, (i+1) % n) for i in range(n)]
    colors = [[] for _ in range(n)]
    for i in range(n):
        start = len(colors)
        colors.extend([["R", "R"] for _ in range(private)])
        ring = [i, *range(start, start+private)]
        edges.extend(zip(ring, ring[1:]+ring[:1]))
    return edges, colors


def verify():
    for n, private in [(3, 1), (3, 2), (4, 1)]:
        histogram = table(*graph(n, private))
        row = formula(n, private)
        assert row == [histogram[h, 0] for h in range(len(row))]
        assert sum(row) == 3**(n*(private+1))
        print(f"direct graph n={n}, private={private}, systems={sum(row)}, row={row}")
    n, private = 6, 3
    row = formula(n, private)
    # A second computation adds each leaf's 81 local choices conditional on
    # whether the distinguished central component still has no break.
    clean, dirty = [1], [0]
    for _ in range(n):
        nxt_clean, nxt_dirty = [0]*(len(clean)+1), [0]*(len(clean)+1)
        for k, (g, d) in enumerate(zip(clean, dirty)):
            nxt_clean[k+1] += g
            nxt_clean[k] += 28*g
            nxt_dirty[k] += 52*g + 80*d
            nxt_dirty[k+1] += d
        clean, dirty = nxt_clean, nxt_dirty
    assert row == [g+d for g, d in zip([0]+clean, dirty+[0])]
    assert sum(row) == 3**24
    minor = row[3]**2-row[2]*row[4]
    assert minor == -8922889687040
    print("n=6, private=3, exact row", row)
    print("systems", sum(row), "coefficients 2..4", row[2:5], "minor", minor)
    print("strictly decreasing", all(a>b for a,b in zip(row,row[1:])))


if __name__ == "__main__":
    verify()
