"""Doubled-rung prisms: direct enumeration, exact formula, and small-order checks."""
from math import comb


def binomial_term(n, k, base):
    return comb(n, k) * base ** (n - k) if 0 <= k <= n else 0


def coefficients(n):
    result = []
    for k in range(n + 3):
        twice = 2 * (3**k - 1) * binomial_term(n, k, 6)
        twice += binomial_term(n, k - 1, 6) - binomial_term(n, k - 1, 2)
        twice += binomial_term(n, k - 2, 6) + binomial_term(n, k - 2, 2)
        assert twice % 2 == 0
        result.append(twice // 2)
    assert sum(result) == 9**n
    return result


def direct(n):
    # Every edge is a distinct DSU element. A transition at a vertex joins
    # two pairs of edges. The remaining components are exactly the circuits.
    incident = [[] for _ in range(2 * n)]
    edges = []
    for i in range(n):
        j = (i + 1) % n
        edges.extend([(i, j), (n + i, n + j), (i, n + i), (i, n + i)])
    for index, (left, right) in enumerate(edges):
        incident[left].append(index)
        incident[right].append(index)
    parent = list(range(len(edges)))
    counts = [0] * (len(edges) + 1)

    def root(vertex):
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    def visit(index, components):
        if index == len(incident):
            counts[components] += 1
            return
        a, b, c, d = incident[index]
        for p, q, r in ((b, c, d), (c, b, d), (d, b, c)):
            changed = []
            for left, right in ((a, p), (q, r)):
                x, y = root(left), root(right)
                if x != y:
                    parent[x] = y
                    changed.append(x)
            visit(index + 1, components - len(changed))
            for x in reversed(changed):
                parent[x] = x

    visit(0, len(edges))
    while counts[-1] == 0:
        counts.pop()
    return counts


def touch_counts(n):
    """Recover aggregate different-circuit contacts at every level from reversible switches."""
    counts = coefficients(n)
    previous = 0
    result = [0]
    for k in range(len(counts) - 1):
        total, remainder = divmod(2 * n * counts[k] - previous, 2)
        assert remainder == 0
        result.append(total)
        previous = total
    assert result[-1] == 2 * n * counts[-1]
    return result


def unimodal(values):
    mode = values.index(max(values))
    return (all(a <= b for a, b in zip(values[:mode], values[1:mode + 1]))
            and all(a >= b for a, b in zip(values[mode:], values[mode + 1:])))


if __name__ == "__main__":
    for n in range(3, 7):
        actual = direct(n)
        assert actual == coefficients(n)
        print(f"n={n}, states={sum(actual)}, coefficients={actual}")
    for n in range(3, 100):
        assert unimodal(coefficients(n))
    print("unimodality checked by exact integer arithmetic for 3 <= n <= 99")
    from fractions import Fraction
    histogram = coefficients(5)
    contacts = touch_counts(5)
    print("mean different-circuit vertices at levels 5,6,7:",
          ", ".join(str(Fraction(contacts[k], histogram[k])) for k in (5, 6, 7)))
