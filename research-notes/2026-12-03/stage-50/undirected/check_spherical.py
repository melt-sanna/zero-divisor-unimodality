"""Verify the spherical necklace formula against the independent matching transfer."""
from fractions import Fraction
from math import comb, factorial, prod

from necklace import necklace


def rose(d, x):
    return prod(x + 2 * j for j in range(d))


def spectral(widths, x):
    trace = Fraction(0)
    for degree in range(min(widths) % 2, min(widths) + 1, 2):
        dimension = comb(x + degree - 1, degree)
        if degree >= 2:
            dimension -= comb(x + degree - 3, degree - 2)
        weight = Fraction(dimension)
        for width in widths:
            pairs = (width - degree) // 2
            denominator = 2**pairs * factorial(pairs) * rose(width - pairs, x)
            weight *= Fraction(factorial(width), denominator)
        trace += weight
    return trace * prod(rose((w + widths[i - 1]) // 2, x)
                        for i, w in enumerate(widths))


if __name__ == "__main__":
    examples = [(1, 3, 5), (2, 4, 2, 6), (4, 6, 8, 10), (4, 8, 6, 10),
                (5, 7, 9, 11), (6, 6, 6), (8, 12, 10, 14)]
    for widths in examples:
        coeffs = necklace(widths)
        # More than |E| exact checks; both sides are polynomials by the proof.
        for x in range(3, sum(widths) + 4):
            assert spectral(widths, x) == sum(c * x**i for i, c in enumerate(coeffs))
    print(f"All {len(examples)} examples agree at |E|+1 integer dimensions each.")
