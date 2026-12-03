"""Check the first two q coefficients by exact Newton interpolation."""
from math import comb, factorial
from cones import cone_calculator


def boolean_mu(t):
    r, = t
    return {(h,):(-1)**(r-h)*comb(r,h) for h in range(r+1)}


def verify(r,k):
    degree=k*r+k*(k-1)//2
    # Values at consecutive q=2,3,... determine the polynomial even
    # when some intermediate q values are not orders of finite fields.
    rows=[cone_calculator(q,boolean_mu)(k,(r,))[1] for q in range(2,degree+3)]
    m=r//2
    for i, samples in enumerate(zip(*rows)):
        diffs=list(samples)
        while len(diffs)>2:
            diffs=[b-a for a,b in zip(diffs,diffs[1:])]
        top=(diffs[1]-diffs[0])//factorial(degree)
        # Delta^(D-1) q^D at q=2 equals D!*(2+(D-1)/2).
        sub=(2*diffs[0]-factorial(degree)*top*(degree+3))//(2*factorial(degree-1))
        j=min(i,r+k-i,m)
        assert top==comb(r,j)
        H=(comb(2*m,m)-(comb(2*m,m-1) if m else 0))
        if r%2:
            H*=r
        assert sub==(H if m+1<=i<=r+k-m-1 else 0),(r,k,i,sub,H)


if __name__=='__main__':
    for r in range(1,7):
        for k in range(1,6):
            verify(r,k)
    print('Exact leading/subleading coefficients agree for 30 Boolean cone pencils.')
