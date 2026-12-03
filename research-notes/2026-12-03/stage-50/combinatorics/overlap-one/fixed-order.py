"""Unbounded-gap, fixed-order certificates for both leading Hankel determinants."""

from argparse import ArgumentParser
from functools import lru_cache
from math import comb


def counts(a, b, g, end):
    """State index s is the number of elements above the last join."""
    d = a + b + g
    state = [0] * b + [1]
    result = [1]
    maximum = (end + 1) * b
    upper = [comb(t, b) for t in range(maximum + 1)]
    gaps = [comb(g + i - 1, i) for i in range(maximum + 1)]
    for j in range(1, end + 1):
        new = [0] * (len(state) + b)
        for t in range(b, len(state)):
            weight = state[t] * comb(j * d - t + a, a)
            for used in range(t + 1):
                new[t + b - used] += weight * gaps[used]
        state = [x * upper[t] for t, x in enumerate(new)]
        result.append(sum(state))
    return result


def determinant(values, order, shift):
    matrix = [[values[i + j + shift] for j in range(order)] for i in range(order)]
    previous = 1
    sign = 1
    for i in range(order - 1):
        if matrix[i][i] == 0:
            row = next((j for j in range(i + 1, order) if matrix[j][i]), None)
            if row is None:
                return 0
            matrix[i], matrix[row] = matrix[row], matrix[i]
            sign = -sign
        pivot = matrix[i][i]
        for j in range(i + 1, order):
            for k in range(i + 1, order):
                numerator = matrix[j][k] * pivot - matrix[j][i] * matrix[i][k]
                quotient, remainder = divmod(numerator, previous)
                assert not remainder
                matrix[j][k] = quotient
        previous = pivot
    return sign * matrix[-1][-1]


def threshold(order):
    # Worst ratio index at shift 1 is 2*order-2. The ratio bound is >
    # (1 + 1/(2*order-3/2))^max(a,b), and a value >=5 suffices.
    denominator = 4 * order - 3
    a = 1
    while (denominator + 2) ** a < 5 * denominator ** a:
        a += 1
    return a


def first_newton_coefficients(values):
    while values:
        yield values[0]
        values = [v - u for u, v in zip(values, values[1:])]


def certify(order, gap_start=3):
    cutoff = threshold(order)
    checked = 0
    largest_degree = 0
    for a in range(1, cutoff):
        for b in range(1, a + 1):
            @lru_cache(maxsize=None)
            def row(g):
                return counts(a, b, g, 2 * order - 1)
            for shift in (0, 1):
                degree = (a + b) * order * (order - 1 + shift)
                largest_degree = max(largest_degree, degree)
                column = [determinant(row(g), order, shift)
                          for g in range(gap_start, gap_start + degree + 1)]
                newton = list(first_newton_coefficients(column))
                if newton[0] <= 0 or min(newton) < 0:
                    raise ArithmeticError(("uncertified", a, b, order, shift,
                                           next(i for i, x in enumerate(newton) if x <= 0)))
                checked += 1
            row.cache_clear()
    print("order", order, "large-branch cutoff", cutoff,
          "integer polynomials certified", checked, "maximum degree", largest_degree, flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("orders", nargs="*", type=int, default=[3, 4])
    args = parser.parse_args()
    for order in args.orders:
        if order < 2:
            parser.error("order must be at least 2")
        certify(order)
