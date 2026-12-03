from fractions import Fraction


def certify(degree, residual):
    coeff = [1]
    for offset in range(degree):
        coeff = [offset * a + b for a, b in zip(coeff + [0], [0] + coeff)]

    def at(k):
        return coeff[k] if 0 <= k < len(coeff) else 0

    def difference(k):
        return at(k) - at(k - 1)

    mode = coeff.index(max(coeff))
    assert all(difference(k) >= 0 for k in range(mode + 1))
    assert all(difference(k) <= 0 for k in range(mode + 1, degree + 2))
    for k in range(mode + 1, mode + residual):
        pairs = [(difference(k - j), difference(k + 1 - j)) for j in range(residual + 1)]
        multiplier = max([Fraction(0)] + [Fraction(b, a) for a, b in pairs if a > 0])
        assert all(b <= multiplier * a for a, b in pairs)
        print(f"d={degree} r={residual} k={k} t={multiplier}")


if __name__ == "__main__":
    certify(17, 3)
    certify(114, 4)
