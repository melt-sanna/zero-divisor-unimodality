"""Check every polarized adjacent-coefficient inequality, using integer arithmetic."""
from math import comb, factorial


def conditional_rows(size):
    """Row t is the histogram for a permutation with exactly t marked positions."""
    rows = [[factorial(size)]]
    for marked in range(size - 1, -1, -1):
        previous = rows[-1] + [0]
        row = []
        for degree, count in enumerate(previous):
            numerator = marked * count + (previous[degree - 1] if degree else 0)
            quotient, remainder = divmod(numerator, marked + 1)
            assert remainder == 0
            row.append(quotient)
        assert sum(row) == factorial(size)
        rows.append(row)
    return [row + [0] * (size + 2 - len(row)) for row in reversed(rows)]


def check_size(size):
    rows = conditional_rows(size)
    inequalities = 0
    for doubled in range(size + 1):
        for single in range(size - doubled + 1):
            for k in range(1, size):
                coefficient = 0
                for left_count in range(single + 1):
                    left = rows[doubled + left_count]
                    right = rows[doubled + single - left_count]
                    difference = left[k] * right[k] - left[k - 1] * right[k + 1]
                    coefficient += comb(single, left_count) * difference
                assert coefficient >= 0, (size, doubled, single, k, coefficient)
                inequalities += 1
    return inequalities


if __name__ == "__main__":
    count = sum(check_size(size) for size in range(2, 35))
    print("permutation sizes checked: 2 through 34")
    print("polarized inequalities verified:", count)
