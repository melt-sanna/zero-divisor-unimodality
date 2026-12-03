"""Independent rational checks of the two estimates in log-window.md."""

from fractions import Fraction
from math import comb, factorial

from hankel import counts


def inverse(matrix):
    size = len(matrix)
    rows = [
        [Fraction(value) for value in row] + [Fraction(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for i in range(size):
        pivot = rows[i][i]
        assert pivot > 0
        rows[i] = [value / pivot for value in rows[i]]
        for j in range(size):
            if i != j:
                multiplier = rows[j][i]
                rows[j] = [x - multiplier * y for x, y in zip(rows[j], rows[i])]
    return [row[size:] for row in rows]


def check_laguerre_trace(q, shift):
    gram = [[factorial(i + j + shift) for j in range(q)] for i in range(q)]
    dual = inverse(gram)
    trace = sum(dual[i][i] * gram[i][i] for i in range(q))
    laguerre = sum(
        Fraction(
            factorial(k) * comb(k + shift, i + shift) ** 2 * factorial(2 * i + shift),
            factorial(k + shift) * factorial(i) ** 2,
        )
        for k in range(q)
        for i in range(k + 1)
    )
    assert trace == laguerre and trace < 9**q


if __name__ == "__main__":
    for q in range(2, 16):
        for shift in (0, 1):
            check_laguerre_trace(q, shift)
    print("Laguerre inverse traces and bounds verified: 28")

    checks = 0
    for a in range(1, 5):
        for b in range(1, 5):
            p = a + b
            for g in (1, 2, 3, 11, 10**20):
                for r, value in enumerate(counts(a, b, g, 8)):
                    polynomial = (factorial(a) * factorial(b)) ** r * value
                    leading = factorial(r) ** p
                    assert leading * g ** (p * r) <= polynomial
                    assert polynomial <= leading * (g + p * r + p + 1) ** (p * r)
                    checks += 1
    print("two-sided integer moment bounds verified:", checks)
