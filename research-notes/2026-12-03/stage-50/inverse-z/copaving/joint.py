"""Condition on smallest circuit. Fractional-knapsack packing upper bounds."""
from packing import C,uni,directions
from fractions import Fraction as Fr
from functools import cache


def check(r,n):
    u=uni(r,n)
    dlist=list(directions(r,n))
    for cmin in range(2,r+1):
        b0,delta=dlist[cmin-2]
        base=[v-d for v,d in zip(u,delta)]
        budget=C(n,r+1)-C(n-cmin,r+1-cmin)
        items=[]
        for c in range(max(cmin,r+2-cmin),r+1):
            b,d=dlist[c-2]
            if c==cmin:
                b-=1
            if b:
                items.append((b,C(n-c,r+1-c),d))
        def lower(index,slope,sign):
            numerator,denom=slope.as_integer_ratio()
            obj=sign*(denom*base[index]-numerator*base[index-1])
            costs=[]
            for bound,w,d in items:
                v=sign*(denom*d[index]-numerator*d[index-1])
                if v>0:
                    costs.append((Fr(v,w),bound,w))
            left=budget
            for rate,bound,w in sorted(costs,reverse=True):
                amount=min(left,bound*w)
                obj-=rate*amount
                left-=amount
                if left==0:
                    break
            return obj
        if r%2==0 and lower(r//2,Fr(1),1)<=0:
            return cmin,r//2
        for i in range(1,(r+1)//2):
            lo,hi=Fr(0),Fr(r+2)
            for _ in range(45):
                s=(lo+hi)/2
                l=lower(i,s,1)
                h=lower(i+1,s,-1)
                if min(l,h)>0:
                    break
                if l<=0 and h<=0:
                    return cmin,i
                if l<=0:
                    hi=s
                else:
                    lo=s
            else:
                return cmin,i


if __name__=='__main__':
    for r in range(4,13):
        bad=[(n,hit) for n in range(r+2,3*r+6) if (hit:=check(r,n))]
        print('rank',r,'unresolved (n,min circuit,index)',bad,flush=True)

