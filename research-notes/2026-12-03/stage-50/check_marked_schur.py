"""Schur-coefficient certificates for heterogeneous independent marks on a permutation."""
from math import comb
from sys import argv


def base(s, t):
    """p_i(x)=(t+1)^rising_i times product of x+t+j for i <= j < s."""
    tail = [1]
    rows = [None] * (s + 1)
    weights = [1]
    for i in range(1, s + 1):
        weights.append(weights[-1] * (t + i))
    for i in range(s, -1, -1):
        rows[i] = [weights[i] * v for v in tail]
        if i:
            shift = t + i - 1
            tail = [shift * tail[0]] + [
                tail[j - 1] + shift * tail[j] for j in range(1, len(tail))
            ] + [tail[-1]]
    out = [[0] * (s + 2) for _ in range(s + 2)]
    for i, row in enumerate(rows):
        scale = comb(s, i)
        for a, value in enumerate(row):
            if value:
                av = scale * value
                for b, other in enumerate(rows[s-i]):
                    out[a][b] += av * other
    return [out[a][b] - (out[a-1][b+1] if a else 0)
            for a in range(s // 2 + 1) for b in range(a, s-a+1)]


def certify(limit):
    for s in range(limit + 1):
        values = [base(s,t) for t in range(2*s + 1)]
        for order in range(2*s + 1):
            assert min(values[0]) >= 0, (s, order, min(values[0]))
            values = [[v-u for u,v in zip(left,right)]
                      for left,right in zip(values,values[1:])]
    print(f"All Schur coefficients have nonnegative forward differences for 0 <= s <= {limit}.")


if __name__ == "__main__":
    certify(int(argv[1]) if len(argv) > 1 else 20)
