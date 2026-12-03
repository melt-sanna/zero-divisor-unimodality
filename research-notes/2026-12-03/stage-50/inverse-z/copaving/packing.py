"""Exact sign screen for all copaving count vectors using packing boxes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'split'))
from compute import uni, one, C
from fractions import Fraction


def directions(r,n):
    u=uni(r,n)
    for c in range(2,r+1):
        j=2*c-r-1
        b=C(n,j)//C(c,j) if j>=1 else 1
        b=min(b,C(n,r+1)//C(n-c,r+1-c))
        yield b,tuple(v-w for v,w in zip(u,one(r,c-1,c,n-c)))


def screen(r,n):
    u=uni(r,n)
    ds=list(directions(r,n))
    for i in range(1,(r+1)//2):
        # Choose a separating slope between consecutive ratios of the uniform row.
        # Optimize both affine inequalities on the entire outer packing box.
        def constraints(s):
            return [u[j]-s*u[j-1]-sum(b*max(0,d[j]-s*d[j-1]) for b,d in ds) for j in [i]]
        def opposing(s):
            return s*u[i]-u[i+1]-sum(b*max(0,s*d[i]-d[i+1]) for b,d in ds)
        # Breakpoints make each envelope affine. Intersection / feasible segment
        # is found by collecting their exact affine bounds on each piece.
        breaks=sorted(set([Fraction(0),Fraction(r+2)] + [Fraction(d[j],d[j-1]) for _,d in ds for j in (i,i+1) if d[j-1]]))
        works=False
        for lo,hi in zip(breaks,breaks[1:]):
            lower,upper=lo,hi
            for fl,fh in [(constraints(lo)[0],constraints(hi)[0]),(opposing(lo),opposing(hi))]:
                if fl<=0 and fh<=0:
                    break
                if fl<=0:
                    lower=max(lower,lo-fl*(hi-lo)/(fh-fl))
                elif fh<=0:
                    upper=min(upper,lo-fl*(hi-lo)/(fh-fl))
            else:
                if lower<upper:
                    works=True
                    break
        if not works:
            return i
    return None


if __name__=='__main__':
    for r in range(4,11):
        bad=[(n,i) for n in range(r+2,101) if (i:=screen(r,n))]
        print(r,'unresolved n <= 100',bad,flush=True)
