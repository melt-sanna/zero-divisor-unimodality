"""Exact integer/rational check of conditioning on a middle packing window."""

from fractions import Fraction
from itertools import product
from math import comb, factorial
from hankel import counts


def profiles(a, b, g, limit):
    d = a + b + g
    # Use divided powers and direct integration to obtain the endpoint densities.
    # If P_i(u,1-u) is the conditional endpoint polynomial, the next one is
    # (1-u)^b/b! times the g-fold integral of u^a/a! times P_i.
    out = [[Fraction(1)]]
    for _ in range(limit):
        old = out[-1]
        poly = [Fraction(0)] * (len(old) + d)
        for k, v in enumerate(old):
            base = v * Fraction(factorial(k + a), factorial(k + a + g) * factorial(a) * factorial(b))
            for j in range(b + 1):
                poly[k + a + g + j] += base * (-1) ** j * comb(b, j)
        out.append(poly)
    return out


def rising(x, n):
    return factorial(x + n - 1) // factorial(x - 1)


def verify(a, b, g):
    d = a + b + g
    total_shape = d + 2
    left, right = profiles(a, b, g, 3), profiles(b, a, g, 3)
    actual = counts(a, b, g, 6)
    for i, p in enumerate(left):
        for j, q in enumerate(right):
            # Dirichlet mixed moments E[U^h V^k].
            expectation = sum(x * y * Fraction(rising(a + 1, h) * rising(b + 1, k),
                                                 rising(total_shape, h + k))
                              for h, x in enumerate(p) if x
                              for k, y in enumerate(q) if y)
            assert expectation * rising(total_shape, d * (i + j)) == actual[i + j]
    return len(left) * len(right)


if __name__ == "__main__":
    print("central-window identities",
          sum(verify(a, b, g) for a, b, g in product(range(3), range(3), range(1, 6))))
