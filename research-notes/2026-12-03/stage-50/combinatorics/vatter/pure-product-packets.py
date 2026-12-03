"""Newton-basis certificates for mixed packets of four long binary-run factors."""
from itertools import combinations_with_replacement,product
from functools import cache
from fractions import Fraction


def append(p,length):
    out=[]
    total=0
    for k in range(len(p)+length):
        if k<len(p): total+=p[k]
        if k>length: total-=p[k-length-1]
        out.append(total+(p[k-1] if 0<k<=len(p) else 0))
    return out


def differences(l):
    result=[]
    while l:
        result.append(l[0])
        l=[b-a for a,b in zip(l,l[1:])]
    return result


def certify(slopes,offsets):
    # length h_i*(a+1)+e_i, parameter a>=3.
    limit=sum(abs(x+1) for x in offsets)+8
    @cache
    def row(a):
        p=[1]
        for h,e in zip(slopes,offsets): p=append(p,h*(a+1)+e)
        return p
    def value(i,r,s):
        a=r+s
        p=row(a)
        k=i*(a+1)+r
        def at(x):return p[x] if 0<=x<len(p) else 0
        return at(k)**2-at(k-1)*at(k+1)
    highest_slab=sum(slopes)+max(0,sum(offsets))//4
    count=0
    for i,r0,s0 in product(range(highest_slab+1),range(limit+1),range(limit+1)):
        if r0+s0<3:continue
        rr=range(r0,r0+7) if r0==limit else [r0]
        ss=range(s0,s0+7) if s0==limit else [s0]
        tab=[differences([value(i,r,s) for s in ss]) for r in rr]
        if min(v for col in zip(*tab) for v in differences(list(col)))<0:
            return False,(i,r0,s0)
        count+=1
    return True,count


if __name__=='__main__':
    counts=0; packets=0
    for b,c,d in combinations_with_replacement(range(6),3):
        ok,n=certify((1,)*4,(-1,b-1,c-1,d-1))
        assert ok,(b,c,d,n)
        counts+=n;packets+=1
    print('diameter <= 5: packets',packets,'cells',counts)
    ok,n=certify((1,2,3,4),(-1,-2,-3,-4))
    assert ok,n
    print('arithmetic rays (a,2a,3a,4a): cells',n)
