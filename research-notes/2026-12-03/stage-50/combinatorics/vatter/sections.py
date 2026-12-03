"""Exact values of binary-host differences at a single rank, for enormous gaps."""
from functools import cache
from itertools import combinations, combinations_with_replacement
from math import comb
from sys import argv
from binary import attach


@cache
def dpower(p):
    if p == 0:
        return (1,)
    a = dpower(p-1)
    return tuple((a[i] if i<len(a) else 0)+(a[i-1] if 0<=i-1<len(a) else 0)
                 -(a[i-2] if 0<=i-2<len(a) else 0) for i in range(len(a)+2))


def kernel(exponent, n):
    if n < 0:
        return 0
    if exponent == 0:
        return int(n == 0)
    return comb(n + exponent - 1, exponent - 1)


def difference(gaps, k):
    """[x^k](1-x)R, with first coefficient R_0-0 and terminal jump to zero."""
    g = len(gaps)
    if g < 1:
        raise ValueError('one or more lengths are required')
    shifts = [a+1 for a in gaps]
    answer = 0
    for t in range(g):
        coeff = dpower(g-t-1)
        for subset in combinations(shifts,t):
            n = k - sum(subset)
            if n >= 0:
                answer += (-1)**t * sum(c*kernel(g-1,n-i) for i,c in enumerate(coeff))
    # The last subset and the boundary monomial combine before division by D.
    for j in range(g):
        n = k-sum(shifts)-j
        if j == g-1:
            v = int(n==0)
        else:
            v = kernel(g-1-j,n)
        answer += (-1)**(g+j) * v
    return answer


def four_gap_extrema(gaps):
    """Ordered tests containing every integer extremum, for four arbitrary gaps."""
    if len(gaps)!=4 or min(gaps)<0:
        raise ValueError('four nonnegative lengths are required')
    s=[a+1 for a in gaps]
    end=sum(gaps)+7  # terminal drop at W+1
    cuts={0,end+1}
    for t in range(4):
        for selected in combinations(s,t):
            cuts.update(sum(selected)+i for i in range(2*(3-t)+1))
    cuts.update(sum(s)+i for i in range(5))  # include the impulse and its successor
    cuts=sorted(k for k in cuts if 0<=k<=end+1)
    points=set()
    for lo,stop in zip(cuts,cuts[1:]):
        hi=stop-1
        points.update((lo,hi))
        if hi-lo<2:
            continue
        a,b,c=(difference(gaps,lo+i) for i in range(3))
        curvature=a-2*b+c
        if curvature:
            # Vertex offset 1/2-(b-a)/curvature.
            foot=(curvature-2*(b-a))//(2*curvature)
            points.update(k for k in (lo+foot,lo+foot+1) if lo<k<hi)
    return [(k,difference(gaps,k)) for k in sorted(points)]


def check_four(gaps):
    tests=four_gap_extrema(gaps)
    descent=None
    for k,v in tests:
        if v<0 and descent is None:
            descent=(k,v)
        if v>0 and descent is not None:
            raise ValueError(('strict decrease then increase in reversed sequence',gaps,descent,k,v))
    return len(tests)


def test():
    checks = 0
    for g in range(1,6):
        for gaps in combinations_with_replacement(range(5),g):
            r=[1]*(1+gaps[0])
            for a in gaps[1:]:
                r=attach(r,a)
            for i,v in enumerate(r+[0]):
                assert difference(gaps,i)==v-(r[i-1] if i else 0),(gaps,i)
                checks+=1
    print('section formula vs all-rank recurrence',checks,flush=True)
    giant=10**11
    families=((3,3,3,3),(3,7,43,44),(giant,giant+1,giant+2,giant+3),
              (19,giant-1,giant,2*giant+7),(giant,2*giant,3*giant,4*giant))
    for gaps in families:
        print('four gaps',gaps,'all',sum(gaps)+7,'ranks; extrema tested',check_four(gaps))


if __name__=='__main__':
    if len(argv)==1:
        test()
    else:
        k,*gaps=map(int,argv[1:])
        print('gaps',gaps,'reverse rank',k,'exact difference',difference(gaps,k))
