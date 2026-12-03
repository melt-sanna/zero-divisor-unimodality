"""Inverse Z from projective empty-space counts and ordinary inverse KL."""
from functools import cache


@cache
def gaussian(n,k,q):
    if k < 0 or k > n:
        return 0
    if not k or k == n:
        return 1
    return gaussian(n-1,k-1,q) + q**k * gaussian(n-1,k,q)


def reconstruct(r, q, empty, inverse_kl=None, midpoint=None):
    u = lambda n: q**(n*(n-1)//2)
    aggregates = [[0]*(e+1) for e in range(r+1)]
    for b, number in enumerate(empty):
        for e in range(b,min(2*b,r)+1):
            weight = number * gaussian(r-b,e-b,q)
            aggregates[e][b] += weight
            if e != 2*b:
                aggregates[e][e-b] += weight
    predicted = [0]*(r+1)
    for e,row in enumerate(aggregates):
        for i,a in enumerate(row):
            predicted[i] += (-1)**e * u(r-e) * a
    corrections = []
    for j in range(r//2+1):
        excess = predicted[j] - (inverse_kl[j] if inverse_kl is not None and j < len(inverse_kl) else 0)
        value, remainder = divmod(excess, u(r-2*j))
        if midpoint is not None:
            value, remainder = midpoint.get(j,0), 0
        assert remainder == 0 and value >= 0
        aggregates[2*j][j] -= value
        corrections.append(value)
    output = [0]*(r+1)
    for e,row in enumerate(aggregates):
        for d in range(e,r+1):
            factor = (-1)**e * gaussian(r-e,d-e,q) * u(r-d) * u(d-e)
            for i,a in enumerate(row):
                output[r-d+i] += factor*a
    assert output == output[::-1]
    return output,corrections


if __name__ == '__main__':
    y,s = reconstruct(10,2,[1,71,7,1],[30307166191616,4194859712512,609014784,89280])
    print('midpoint correction sums:',s)
    print('Y:',y)
    print('gaps:',[y[i]**2-y[i-1]*y[i+1] for i in range(1,6)])

