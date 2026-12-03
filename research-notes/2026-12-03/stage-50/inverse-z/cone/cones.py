"""Lift an entire interval-type table along a projective q-cone and compute Q,Y."""
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"chart"))
from chart_flats import inverse_row, inverse_polys, gauss
from flag_inverse import gaps


def cone_calculator(q, mobius):
    """mobius(T) gives signed upper Mobius sums by lower type, including T."""
    @cache
    def calculate(k,typ):
        r=typ[0]
        n=r+k
        if n==0:
            return (1,),(1,)
        c=[0]*(n+1)
        for a in range(k+1):
            j=k-a
            common=gauss(k,a,q)*q**(j*r+j*(j-1)//2)
            for sub,signed in mobius(typ).items():
                cr=r-sub[0]
                if j+cr==0:
                    continue
                w=common*signed*(-1)**cr
                for d,x in enumerate(calculate(a,sub)[0]):
                    c[j+cr+d]+=w*x
        y=tuple(c[max(i,n-i)] for i in range(n+1))
        ikl=tuple(y[i]-c[i] for i in range((n+1)//2))
        assert min(ikl)>=0 and min(y)>0
        return ikl,y
    return calculate


if __name__=="__main__":
    from fractions import Fraction
    count=0
    lowest=None
    for q in (2,4,16,256):
        calc=cone_calculator(q,lambda typ:inverse_row(2,typ))
        for r,a,b in [(4,0,0),(6,3,3),(7,2,5),(10,3,7),(10,7,3),(12,8,4)]:
            typ=(r,a,b)
            assert calc(0,typ)==inverse_polys(2,typ)
            for k in (1,2,3,4,8,16):
                y=calc(k,typ)[1]
                for i,d in enumerate(gaps(y)[:(r+k)//2],1):
                    assert d>0,(q,k,typ,i)
                    ratio=Fraction(y[i]**2,y[i-1]*y[i+1])
                    if lowest is None or ratio<lowest[0]:
                        lowest=ratio,(q,k,typ,i)
                count+=1
        calc.cache_clear()
    print("Binary chart examples lifted to finite-field extensions: strict rows",count)
    print("Closest sampled location (field, kernel dimension, base type, index):",lowest[1])
