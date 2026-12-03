"""Exact checks of the two-largest-parts identity and the central rank window."""

from collections import Counter
from itertools import product
from words import multiply, poly


def add(*terms):
    out = [0] * max(len(term) for term in terms)
    for term in terms:
        for i, value in enumerate(term):
            out[i] += value
    return out


def negative(p):
    return [-x for x in p]


def shift(p, by):
    return [0] * by + p


def check(w, counts):
    # Reverse if the chosen largest component follows the second.
    first, second = sorted(range(len(w)), key=lambda i: -w[i])[:2]
    if first > second:
        n = len(w)
        w = w[::-1]
        first, second = n - 1 - first, n - 1 - second
    h, k = w[first], w[second]
    a, b, c = poly(w[:first]), poly(w[first + 1:second]), poly(w[second + 1:])
    total = sum(w)
    rest = total - h - k
    d = [1, -1]
    bc = multiply(b, c)
    p = multiply(a, bc)
    b0 = add(b, c, negative(bc))
    a0 = add([1], negative(a))
    f0 = add(a, multiply(a0, b0))
    eh, ek = multiply(a, b0), multiply(a0, bc)
    low = add(multiply([1, -2, 1], f0), shift(multiply(d, add(eh, ek)), 1), shift(p, 2))
    qh = multiply(a, add(multiply(d, add(b, c)), multiply([-1, 2], bc)))
    qk = multiply(bc, add(d, multiply([-1, 2], a)))
    assert min(qh) >= 0 and min(qk) >= 0
    assert not any(low[rest + 3:])
    actual = poly(w)
    second_differences = multiply([1, -2, 1], actual)
    predicted = add(low, negative(shift(qh, h + 1)), negative(shift(qk, k + 1)),
                    shift(p, h + k + 2))
    assert predicted == second_differences
    assert all(x <= 0 for x in second_differences[rest + 3:h + k + 2])
    lower, upper = (total + 1) // 2, (total + len(w)) // 2
    first_differences = multiply(d, actual)
    assert min(first_differences[:lower + 1]) >= 0 and max(first_differences[upper + 1:]) <= 0
    counts["identities"] += 1
    if len(w) >= 4 and h + k >= rest + len(w) - 3:
        middle = first_differences[lower + 1:upper + 1]
        assert all(left >= right for left, right in zip(middle, middle[1:]))
        counts["two-largest criterion"] += 1


if __name__ == "__main__":
    counts = Counter()
    for n in range(2, 8):
        for w in product(range(1, 5 if n <= 6 else 4), repeat=n):
            check(w, counts)
    for w in ((1, 100, 2, 90, 1, 4, 2), (5, 11, 5, 7, 21, 11, 1, 1, 3),
              (2, 3, 31, 2, 1, 37, 2, 35, 3, 36, 1)):
        check(w, counts)
    for key, value in counts.items():
        print(key, value)
