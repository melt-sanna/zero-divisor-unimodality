"""Finish the remaining loopless quartic case on at most 12 vertices."""
import sys
from collections import Counter
from pathlib import Path

from enumerate_touch import contraction, evaluate, kernels, lengths, quartic

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data-audit"))
from reconstruct_small import counts


def main():
    distinct = set()
    total = Counter()
    for degrees in [(4,), (3, 3)]:
        summary = Counter()
        for groups, pairing, loops in kernels(degrees):
            signature = contraction(groups, pairing)
            summary["kernels"] += 1
            direct = None
            for subdivision in lengths([2 if loop else 1 for loop in loops], 12):
                row = evaluate(signature, subdivision)
                assert sum(row) == 3**12 and row[0] == 0 and len(row) >= 12
                peak = row.index(max(row))
                assert all(a <= b for a, b in zip(row[:peak], row[1:peak+1]))
                assert all(a >= b for a, b in zip(row[peak:], row[peak+1:]))
                distinct.add(row)
                summary["assignments"] += 1
                direct = subdivision, row
            subdivision, row = direct
            assert tuple(counts(12, quartic(groups, pairing, subdivision))) == row
            summary["direct"] += 1
        total.update(summary)
        print("degrees", degrees, dict(summary))
    print("combined", dict(total), "distinct histograms", len(distinct), "valleys", 0)


if __name__ == "__main__":
    main()
