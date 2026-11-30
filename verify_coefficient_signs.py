"""Certify signs of whole intervals of first differences, using integer bounds."""
from argparse import ArgumentParser
from functools import cache
from math import comb

from verify_zero_divisors import coefficients, compressed, divisors, phi


def sign_ranges(n, bits=64):
    """Return closed k-ranges for the sign of i[k+1]-i[k], 0 <= k < alpha.

    A zero label means this single step is unresolved or exactly flat.
    """
    terms = tuple(compressed(n).items())
    alpha = max(degree for degree, _ in terms)
    unit = 1 << bits

    def fixed_power(value, exponent, round_up):
        """Bound unit * (value/unit)^exponent by directed dyadic rounding."""
        rounding = unit - 1 if round_up else 0
        result = unit
        while exponent:
            if exponent & 1:
                result = (result * value + rounding) // unit
            value = (value * value + rounding) // unit
            exponent //= 2
        return result

    @cache
    def ratio(degree, k):
        # Bounds for unit * C(degree,k)/C(alpha,k).
        if k > degree:
            return 0, 0
        gap = alpha - degree
        if not gap or not k:
            return unit, unit
        # Ratio <= (1-k/alpha)^gap <= 2^(-k*gap/alpha).
        if k * gap >= alpha * bits:
            return 0, 1
        count, excluded = sorted((k, gap))
        if count > 16:
            # Each factor 1-excluded/(alpha-i) lies between the endpoint values.
            low = unit * (alpha-count+1-excluded) // (alpha-count+1)
            high = (unit * (alpha-excluded) + alpha-1) // alpha
            return fixed_power(low, count, False), fixed_power(high, count, True)
        if k <= gap:
            num, den = comb(degree, k), comb(alpha, k)
        else:
            num, den = comb(alpha-k, gap), comb(alpha, gap)
        q, r = divmod(unit * num, den)
        return q, q + bool(r)

    def bounds(a, b):
        # (k+1) * (i[k+1]-i[k])/C(alpha,k)
        lower, upper = 0, 0
        for degree, coeff in terms:
            hi = ratio(degree, a)[1]
            if not hi:
                continue
            lo = ratio(degree, b)[0]
            x = degree - 2*b - 1
            y = degree - 2*a - 1
            left = x * (hi if x < 0 else lo)
            right = y * (lo if y < 0 else hi)
            if coeff < 0:
                left, right = right, left
            lower += coeff * left
            upper += coeff * right
        return lower, upper

    runs = []

    def add(a, b, sign):
        if runs and sign and runs[-1][2] == sign:
            runs[-1] = (runs[-1][0], b, sign)
        else:
            runs.append((a, b, sign))

    def visit(a, b):
        low, high = bounds(a, b)
        if low >= 0 and high > 0:
            add(a, b, 1)
        elif high <= 0 and low < 0:
            add(a, b, -1)
        elif a == b:
            add(a, b, 0)
        else:
            mid = (a+b)//2
            visit(a, mid)
            visit(mid+1, b)

    if alpha:
        orders = divisors(n)[1:-1]
        vertex_count = sum(phi(s) for s in orders)
        degree_sum = sum(phi(s)*(n//s-1-(n % (s*s) == 0)) for s in orders)
        # Double-counting available one-vertex extensions gives
        # (k+1)i[k+1] >= (N-k)i[k] - degree_sum*i[k-1].
        # Induction gives i[k+1]/i[k] >= N/(2(k+1)) on this prefix.
        last = min(alpha-1, vertex_count//2-1,
                   vertex_count**2 // (2*vertex_count+4*degree_sum))
        if last >= 0:
            add(0, last, 1)
        if last+1 < alpha:
            visit(last+1, alpha-1)
    return runs


def proves_unimodal(runs):
    # An unresolved singleton at the pivot can have either sign.
    # Test the worst case: could a drop be followed by a later rise?
    possible_drop = False
    for lo, hi, sign in runs:
        if sign >= 0 and possible_drop:
            return False
        if not sign and lo != hi:
            return False
        if sign <= 0:
            possible_drop = True
    return True


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('modulus', type=int, nargs='+')
    parser.add_argument('--bits', type=int, default=64)
    parser.add_argument('--crosscheck', action='store_true')
    args = parser.parse_args()
    if args.bits < 1 or min(args.modulus) < 2:
        parser.error('positive bit count and moduli >= 2 required')
    for modulus in args.modulus:
        runs = sign_ranges(modulus, args.bits)
        if args.crosscheck:
            values = coefficients(compressed(modulus))
            for a, b, sign in runs:
                assert all(sign*(values[k+1]-values[k]) >= 0 for k in range(a, b+1))
        print(f'n={modulus} certified={proves_unimodal(runs)} steps={runs}')
