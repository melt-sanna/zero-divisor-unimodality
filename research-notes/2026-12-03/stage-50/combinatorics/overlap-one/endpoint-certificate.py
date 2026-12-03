"""Exact endpoint-conditioned witness for the overlap-one pattern (1,1,3)."""

from fractions import Fraction
from math import factorial

from hankel import counts


# Q(t) is evaluated at t=x/1200.
COEFFICIENTS = (1, -15, 63, -98, 62, -15, 1)


def conditioned(left, right):
    # In the coordinate t=(x-left)/(right-left), expand x(1-x).
    length = right - left
    weight = (left * (1 - left), length * (1 - 2 * left), -(length**2))
    # Entries are coefficients in the basis t^j/j!.
    coefficients = {2: Fraction(1)}
    result = []
    for r in range(2 * len(COEFFICIENTS) - 1):
        value_at_one = sum(c / factorial(j) for j, c in coefficients.items())
        result.append(length ** (3 * r) * factorial(5 * r + 6) * value_at_one / 360)
        updated = {}
        for j, c in coefficients.items():
            for i, w in enumerate(weight):
                degree = i + j + 3
                term = c * w * (factorial(i + j) // factorial(j))
                updated[degree] = updated.get(degree, 0) + term
        coefficients = updated
    assert result[0] == 1
    return result


def mean_square(moments):
    return sum(
        Fraction(a * b, 1200 ** (i + j)) * moments[i + j]
        for i, a in enumerate(COEFFICIENTS)
        for j, b in enumerate(COEFFICIENTS)
    )


if __name__ == "__main__":
    full = conditioned(Fraction(0), Fraction(1))
    inner = conditioned(Fraction(1, 256), Fraction(255, 256))
    original = counts(1, 1, 3, 12)
    inside_value = mean_square(inner)
    assert -Fraction(1, 10000) < inside_value < -Fraction(9, 100000)
    assert mean_square(full) < 0 < mean_square(original)
    print("conditional endpoints 0 and 1:", mean_square(full))
    print("conditional endpoints 1/256 and 255/256: -1/10000 < form < -9/100000")
    print("original packing moments:", mean_square(original))
