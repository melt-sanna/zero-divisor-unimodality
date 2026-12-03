"""Verify the one-end marginalization and the Gamma/Beta boundary by fractions."""

from fractions import Fraction
from math import comb, factorial, prod

from hankel import counts


def conditional_polynomials(a, b, g, max_r):
    e, d = g + b, g + a + b
    coefficients = [Fraction(1, factorial(e))]
    for r in range(max_r + 1):
        n = r + 1
        scalar = Fraction(factorial(d * n + 1) * factorial(e), factorial(d + 1))
        yield [scalar * c for c in coefficients]
        new = [Fraction(0)] * (len(coefficients) + a)
        for k, c in enumerate(coefficients):
            for j in range(a + 1):
                power = e * n + k + b + j
                new[k + j] += c * (-1) ** j * comb(a, j) * Fraction(
                    factorial(power), factorial(power + g)
                )
        coefficients = new


def check(a, b, g, max_r):
    e, d = g + b, g + a + b
    expected = counts(a, b, g, max_r)
    for r, polynomial in enumerate(conditional_polynomials(a, b, g, max_r)):
        n = r + 1
        # Integral of z^(e*n+k) (1-z)^a.
        integrated = sum(
            c * Fraction(factorial(e * n + k) * factorial(a), factorial(e * n + k + a + 1))
            for k, c in enumerate(polynomial)
        )
        scale = Fraction(
            factorial(d + 1), factorial(a) * factorial(e) * (factorial(a) * factorial(b)) ** r
        )
        assert integrated * scale == expected[r]
        expected_tip = Fraction(factorial(d * n + 1) * factorial(e), factorial(d + 1) * factorial(e * n))
        for i in range(1, n):
            expected_tip *= prod(range(e * i + 1, e * i + b + 1))
        assert polynomial[0] == expected_tip


if __name__ == "__main__":
    for a in range(1, 4):
        for b in range(1, 4):
            for g in range(1, 7):
                check(a, b, g, 6)
    print("one-end beta integrals against original integer counts: 378")
    print("one-end boundary product identities: 378")
