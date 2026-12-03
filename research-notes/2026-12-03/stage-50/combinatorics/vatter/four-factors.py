"""Unbounded integer checks and independent finite coefficient checks for four factors."""

from itertools import combinations_with_replacement

from z3 import And, If, Ints, SolverFor, get_version_string, unsat


a, b, c, d, k = Ints("a b c d k")


def positive(x):
    return If(x > 0, x, 0)


def indicator(condition):
    return If(condition, 1, 0)


def two(j):
    return (
        positive(j + 1) - positive(j - a) - positive(j - b)
        + positive(j - a - b - 1)
        + indicator(And(1 <= j, j <= a + 1))
        + indicator(And(1 <= j, j <= b + 1))
        + indicator(j == 2)
    )


def delta(j):
    return two(j) + two(j - 1) - two(j - 2) - two(j - c - 1)


def exclude(label, *conditions):
    solver = SolverFor("QF_LIA")
    solver.add(a >= 3, a <= b, b <= c, *conditions)
    result = solver.check()
    print(label, result, flush=True)
    if result != unsat:
        raise RuntimeError(solver.model() if str(result) == "sat" else result)


def multiply(lengths):
    q = [1]
    for length in lengths:
        out = [0] * (len(q) + length)
        for i, value in enumerate(q):
            for j in range(length + 1):
                out[i + j] += value
            out[i + 1] += value
        q = out
    return q


def coefficient(q, j):
    return q[j] if 0 <= j < len(q) else 0


def audit_small():
    count = 0
    for lengths in combinations_with_replacement(range(3, 13), 4):
        first, second, third, fourth = lengths
        pair = multiply([first, second])
        triple = multiply([first, second, third])
        product = multiply(lengths)
        falling = False
        for j, value in enumerate(product):
            difference = value - coefficient(product, j - 1)
            def v(i):
                return (coefficient(pair, i) + coefficient(pair, i - 1)
                        - coefficient(pair, i - 2) - coefficient(pair, i - third - 1))
            assert difference == coefficient(triple, j) - coefficient(triple, j - fourth - 1) + v(j - 1)
            assert not (falling and difference > 0)
            falling |= difference < 0
        count += 1
    print("direct four-factor products", count)


if __name__ == "__main__":
    print("Z3", get_version_string())
    total = a + b + c
    s = k - d - 1
    # Three terms from the end of the moving sum, omitting its cancelled term.
    bound = 2 * two(k - 1) + two(k - 2) - two(k - c - 2)
    for i in range(3):
        bound += If(c - i != 3, two(k - c + i), 0)
    exclude("left boundary", k >= 0, k <= total - 3, bound < 0)
    exclude("mixed increments", d >= c, k >= 2, s >= 0, k + s < total,
            delta(k - 1) <= 0, delta(k) <= 0, delta(s + 1) >= 0,
            delta(k + 1) + delta(k) - delta(k - 1) > delta(s + 1))
    audit_small()
