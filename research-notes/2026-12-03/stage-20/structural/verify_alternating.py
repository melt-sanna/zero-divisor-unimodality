"""Compare actual full-ring graphs with the symplectic recurrence."""
from math import factorial


def graph_counts(d, s):
    vertices = list(range(1, (1 << d) * s))
    def compatible(x, y):
        a, b = x // s, y // s
        return sum(((a >> i) & 1) * ((b >> (i ^ 1)) & 1)
                   for i in range(d)) % 2
    counts = [0] * (d + 2)
    def extend(prefix_size, remaining):
        counts[prefix_size] += 1
        for i, x in enumerate(remaining):
            extend(prefix_size + 1, [y for y in remaining[i + 1:] if compatible(x, y)])
    extend(0, vertices)
    return counts


def formula(d, s):
    counts = [1, s * (1 << d) - 1]
    linear = (1 << d) - 1
    for j in range(1, d + 1):
        choices = 1 << (d - j)
        counts.append(linear * choices * s ** (j + 1) // factorial(j + 1))
        linear *= choices - (j % 2 == 0)
    return counts


if __name__ == "__main__":
    for d, s in [(2, 2), (2, 4), (4, 2), (4, 4)]:
        expected = formula(d, s)
        assert graph_counts(d, s) == expected
        assert all(b*b > a*c for a, b, c in zip(expected, expected[1:], expected[2:]))
        print(d, s, expected)
