"""Check a candidate sufficient weight bound, or export the exact QF_NRA query."""

from argparse import ArgumentParser
from itertools import combinations
from math import factorial
from pathlib import Path

from z3 import And, If, Or, Real, RealVal, SolverFor, Sum, get_version_string, sat, unsat


def truncated_binomial(y, order):
    value = RealVal(1)
    for j in range(1, order + 1):
        value = value * (y + j)
    return If(y >= 0, value / factorial(order), 0)


def failed_certificate(n, bound):
    # The sufficient test is independent of the positions, so sort heights only here.
    # This does not assume rank polynomials are invariant under sorting a host.
    solver = SolverFor("QF_LRA" if n == 4 else "QF_NRA")
    w = [Real(f"w_{i}") for i in range(n)]
    total = Sum(w)
    solver.add(w[-1] >= 1, total >= bound, *(a >= b for a, b in zip(w, w[1:])))
    solver.add(2 * (w[0] + w[1]) < total + n - 3)
    # On a normalized subsequence the positive limiting coordinates form a prefix.
    # Finitely many independent existential witnesses negate the universal tests.
    for m in range(4, n + 1):
        rest = sum(w[m:])
        k, shift = Real(f"k_{m}"), Real(f"s_{m}")
        widths = [Real(f"d_{m}_{i}") for i in range(m)]
        conditions = [shift >= 0, shift <= 2 * rest + n,
                      2 * k >= total, 2 * k <= total + n + 2]
        for i, width in enumerate(widths):
            conditions.extend((width >= w[i] - rest, width <= w[i]))
        terms = []
        for size in range(m + 1):
            for subset in combinations(widths, size):
                terms.append((-1) ** size * truncated_binomial(k - shift - sum(subset), m - 3))
        margin = 4 ** (n + 1)
        for _ in range(m - 4):
            margin *= total + 2 * n
        conditions.append(Sum(terms) >= -margin)
        solver.add(Or(w[m - 1] <= rest + 1, And(*conditions)))
    return solver, w


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("length", type=int)
    parser.add_argument("bound", type=int)
    parser.add_argument("--smt2", type=Path, help="write the query for an independent solver")
    parser.add_argument("--timeout", type=int, help="optional timeout in milliseconds")
    args = parser.parse_args()
    if args.length < 4 or args.bound < 1:
        parser.error("length must be at least 4 and the weight bound must be positive")
    solver, w = failed_certificate(args.length, args.bound)
    if args.smt2:
        args.smt2.write_text(solver.to_smt2(), encoding="utf-8")
    if args.timeout:
        solver.set(timeout=args.timeout)
    result = solver.check()
    print("Z3", get_version_string(), "length", args.length, "bound", args.bound, result)
    if result == sat:
        print("real vector escaping sufficient conditions", [solver.model().evaluate(i) for i in w])
    elif result == unsat:
        print("sufficient bound certified")
    else:
        print("undecided", solver.reason_unknown())
