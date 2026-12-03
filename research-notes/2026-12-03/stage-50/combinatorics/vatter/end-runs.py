"""Directly check the two-end rectangle decomposition against greedy word counting."""

from itertools import product
from words import poly


def core_profiles(host):
    # Enumerate all reduced subwords by the defining position choices.
    profiles = {}
    for values in product(*(range(value + 1) for value in host)):
        used = [(i, value) for i, value in enumerate(values) if value]
        if not used or used[0][1] == 1 or used[-1][1] == 1:
            continue
        core = tuple(value for _, value in used)
        margins = used[0][0], len(host) - 1 - used[-1][0]
        profiles.setdefault(core, set()).add(margins)
    return profiles


def verify():
    cases = 0
    for size in range(5):
        for host in product(range(1, 5), repeat=size):
            profiles = core_profiles(host)
            weight = sum(host)
            for p, q in product(range(5), repeat=2):
                ranks = poly((1,) * p + host + (1,) * q)
                limit = len(ranks)
                exact = [int(i <= p + q + size) for i in range(limit)]
                boxes = list(exact)
                for core, margins in profiles.items():
                    alpha, beta = map(max, zip(*margins))
                    shift = sum(core)
                    for i in range(p + alpha + 1):
                        for j in range(q + beta + 1):
                            index = shift + i + j
                            if index < limit:
                                boxes[index] += 1
                                if any(i <= p + x and j <= q + y for x, y in margins):
                                    exact[index] += 1
                assert ranks == exact
                assert ranks[:p + q + 4] == boxes[:p + q + 4]
                diffs = [ranks[0]] + [y - x for x, y in zip(ranks, ranks[1:])]
                if size >= 2:
                    mid = diffs[weight:p + q + 4]
                    assert all(x >= y for x, y in zip(mid, mid[1:]))
                if max(p, q) >= weight - 3:
                    peak = ranks.index(max(ranks))
                    assert ranks[:peak + 1] == sorted(ranks[:peak + 1])
                    assert ranks[peak:] == sorted(ranks[peak:], reverse=True)
                cases += 1
    print("greedy rank vectors and endpoint rectangles", cases)


if __name__ == "__main__":
    verify()
