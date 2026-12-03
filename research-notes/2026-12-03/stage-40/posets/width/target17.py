"""Degree-17 width-two obstruction for the Ohsugi--Tsuchiya target."""
from math import comb


def unrestricted(m, k):
    return comb(m, 2*k)*comb(2*k, k) if 0 <= 2*k <= m else 0


def main():
    # A 17-step bridge with eight up and eight down steps has one flat.
    total = unrestricted(17, 8)
    singles, splits = [], []
    for j in range(1,17):
        # Return to zero at the cut. Both portions are unrestricted bridges.
        returns = sum(unrestricted(j,k)*unrestricted(17-j,8-k) for k in range(9))
        # Reflection pairs bridges strictly above/below zero at this time.
        singles.append((total + returns)//2)
        splits.append(returns)
    target = 3*4**8
    print('all unrestricted:', total, 'one sided cuts:', singles)
    print('max ordinal split:', max(splits), 'target:', target)
    assert max(splits) <= max(singles) < target < total


if __name__ == '__main__':
    main()
