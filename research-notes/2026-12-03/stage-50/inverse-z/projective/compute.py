"""Exact high-half flat sum for the dual of a rank-two parallel-class matroid."""
from itertools import product
from math import comb, prod


def circuit_q(size):
    rank = size - 1
    # All proper flats of a circuit are independent. Subtract their contribution
    # from the low half obtained by reflection; the remainder is Q of the circuit.
    term = [0] * (rank + 1)
    for f in range(rank):
        term[rank - f] = comb(size, f) * (size - f - 1)
    return [term[rank-i] - term[i] for i in range((rank-1)//2+1)]


def compute(parts):
    rank = sum(parts) - 2
    terms = [0] * (rank + 1)
    for sizes in product(*(range(n+1) for n in parts)):
        occupied = [i for i, s in enumerate(sizes) if s]
        if not occupied:
            continue
        m = sum(sizes)
        mult = prod(comb(n, s) for n, s in zip(parts, sizes))
        if len(occupied) == 1:
            upper_rank = m-1
            mu = m-1
            poly = circuit_q(sum(parts) - parts[occupied[0]])
        else:
            upper_rank = m-2
            mu = 1-m + sum(sizes[i]*sizes[j] for i in occupied for j in occupied if i<j)
            poly = [1]
        # Nonflats give a loop in the upper minor, automatically yielding mu=0.
        for i, a in enumerate(poly):
            terms[upper_rank+i] += mult*mu*a
    y = [terms[max(i, rank-i)] for i in range(rank+1)]
    inverse_kl = [y[i]-terms[i] for i in range((rank-1)//2+1)]
    return y, inverse_kl


if __name__ == "__main__":
    y, q = compute([4,4,4,3,3,3])
    assert q == [163,1790,10323,39217,106659,215169,323646,350404,232662,71162]
    print(y)
    gaps = [b*b-a*c for a,b,c in zip(y,y[1:],y[2:])]
    print(min(gaps), gaps.index(min(gaps))+1)
