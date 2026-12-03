from random import Random
from itertools import combinations_with_replacement
from collections import Counter


def append(row, length):
    n=len(row)
    result=[]
    partial=0
    for k in range(n+length):
        if k<n: partial+=row[k]
        if k>length: partial-=row[k-length-1]
        result.append(partial+(row[k-1] if 0<k<=n else 0))
    return result


def dip(row):
    down=None
    for i in range(1,len(row)):
        if row[i]<row[i-1] and down is None: down=i
        if row[i]>row[i-1] and down is not None: return down,i


def first_dip_for_any_last(row,minimum):
    # Once last exceeds old support, the low-side derivative is fixed
    # and the shifted copy has disjoint support, save a terminal negative term.
    def at(i):return row[i] if 0<=i<len(row) else 0
    q=[at(i)+at(i-1)-at(i-2) for i in range(len(row)+2)]
    n=len(row)
    for a in range(minimum,max(n+2,minimum)+1):
        bad=False
        for i,x in enumerate(q):
            d=x-at(i-a-1)
            if d<0:bad=True
            elif d>0 and bad:return a,i


if __name__=='__main__':
    rng=Random(67441); count=0
    for t in range(1,7):
        for seq in combinations_with_replacement(range(3,10),t):
            p=[1]
            for a in seq:p=append(p,a)
            assert not dip(p)
            fail=first_dip_for_any_last(p,max(seq))
            if fail: raise RuntimeError((seq,fail))
            count+=1
    for _ in range(8000):
        seq=sorted(rng.choices([3,4,5,6,7,8,9,12,15,18,22,27,39,70,120],k=rng.randrange(2,13)))
        p=[1]
        for a in seq:p=append(p,a)
        assert not dip(p),seq
        assert not dip(append(p,2*len(p))),seq
    print('unbounded last length, stem multisets',count,'random finite products and dominant appendages',8000)
from functools import cache
from math import comb
from itertools import product


@cache
def coefficient4(a,k):
    if k<0 or k>4*a:return 0
    total=int(k==4)
    for j in range(1,5):
        for ell in range(j+1):
            u=k-(4-j)-ell*(a+1)
            if u>=0:
                total+=comb(4,j)*(-1)**ell*comb(j,ell)*comb(u+j-1,j-1)
    return total


def lc4(a,k):
    return coefficient4(a,k)**2-coefficient4(a,k-1)*coefficient4(a,k+1)


def differences(values):
    out=[]
    while values:
        out.append(values[0])
        values=[b-a for a,b in zip(values,values[1:])]
    return out


def certify_fourth_power():
    # r,s are the distances to both ends of one slab k=i(a+1)+r,
    # a=r+s. Split small r,s individually and let either tail run freely.
    cells=0; least=0
    for i,r0,s0 in product(range(4),range(7),range(7)):
        rr=range(r0,r0+7) if r0==6 else [r0]
        ss=range(s0,s0+7) if s0==6 else [s0]
        if len(rr)==len(ss)==1 and r0+s0<3:continue
        table=[differences([lc4(r+s,i*(r+s+1)+r) for s in ss]) for r in rr]
        values=[c for col in zip(*table) for c in differences(list(col))]
        if min(values)<0:
            print('bad cell',i,r0,s0,min(values))
            return False
        cells+=1
    print('B_a^4 log-concavity cells',cells)
    return True


if __name__=='__main__':
    assert certify_fourth_power()
@cache
def coefficient(n,a,k):
    if k<0 or k>n*a:return 0
    total=int(k==n)
    for j in range(1,n+1):
        for ell in range(j+1):
            u=k-(n-j)-ell*(a+1)
            if u>=0:
                total+=comb(n,j)*(-1)**ell*comb(j,ell)*comb(u+j-1,j-1)
    return total


def certify_power(n,cut):
    cells=0; degree=2*(n-1)
    for i,r0,s0 in product(range(n),range(cut+1),range(cut+1)):
        rr=range(r0,r0+degree+1) if r0==cut else [r0]
        ss=range(s0,s0+degree+1) if s0==cut else [s0]
        if len(rr)==len(ss)==1 and r0+s0<3:continue
        def val(r,s):
            a=r+s;k=i*(a+1)+r
            return coefficient(n,a,k)**2-coefficient(n,a,k-1)*coefficient(n,a,k+1)
        table=[differences([val(r,s) for s in ss]) for r in rr]
        values=[c for col in zip(*table) for c in differences(list(col))]
        if min(values)<0:
            print('bad',n,i,r0,s0,min(values))
            return False
        cells+=1
    print('power',n,'cut',cut,'nonnegative cells',cells)
    return True

if __name__=='__main__':
    for n in (5,6,7):
        assert certify_power(n,n+2)
