"""Check the printed height profiles and both capacity equalities with integer arithmetic."""

from itertools import pairwise


def check(m):
    n=3*m
    assert m%2==1 and m%5==0
    s=(m-1)//2
    a=[s+1+5*s*(i%5==2) for i in range(n)]
    def upper(opp,i):
        return n-1-max(opp[max(0,i-1):min(n,i+2)])
    c=[upper(a,i) for i in range(n)]
    assert sum(a)==sum(c)==n*n//3
    assert all(a[i]==upper(c,i) for i in range(n))
    intervals=[(ai,n-ci-1) for ai,ci in zip(a,c)]
    assert all(0<=lo<=hi<n for lo,hi in intervals)
    assert all(max(lo,lo2)<=min(hi,hi2) for (lo,hi),(lo2,hi2) in pairwise(intervals))
    print("n",n,"area",sum(a),"one five-column period",a[:5],c[:5],
          "both height profiles forced")


if __name__=="__main__":
    for m in (5,15,25):
        check(m)
