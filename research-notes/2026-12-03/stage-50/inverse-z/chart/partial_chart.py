"""Bernstein certificates over the full partial-chart size interval."""
from math import comb
from ambient_transform import gaussian, reconstruct


def y(r,k,n):
    e = [gaussian(k,b,2) for b in range(max(k+1,2))]
    e[1] += n
    return reconstruct(r,2,e,midpoint={1:(2**k-1)*n+n*(n-1)//2})[0]


def certificate(r,k):
    limit = 2**(r-k-1)
    if k == 0 or (r,k) == (2,1):
        limit -= 1
    a,b,c = (y(r,k,n) for n in range(3))
    # Twice the coefficients of (1+s)^2 Y_i(limit*s/(1+s)).
    coeff = [(2*x,4*x+limit*(4*z-3*x-w),2*x+limit*(4*z-3*x-w)+limit**2*(x-2*z+w))
             for x,z,w in zip(a,b,c)]
    assert all(min(v)>0 for v in coeff)
    for i in range(1,r//2+1):
        pol = [0]*5
        for j in range(3):
            for h in range(3):
                pol[j+h] += coeff[i][j]*coeff[i][h] - coeff[i-1][j]*coeff[i+1][h]
        assert min(pol)>0,(r,k,i,pol)


if __name__ == '__main__':
    import sys
    bound = int(sys.argv[1])
    for r in range(2,bound+1):
        for k in range(r):
            certificate(r,k)
    print('Strict Bernstein certificates:', sum(range(2,bound+1)),'(rank,hole dimension) pairs, all chart subsets; ranks 2 through',bound)

