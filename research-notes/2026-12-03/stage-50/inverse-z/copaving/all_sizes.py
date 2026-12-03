"""All-n Newton certificates above a finite cutoff; handle smaller n by joint.py."""
from joint import check
from packing import C,uni,one
from fractions import Fraction as Fr


def differences(v):
    out=[]
    while v:
        out.append(v[0])
        v=[b-a for a,b in zip(v,v[1:])]
    return out


def tail(r,start):
    # Rows indexed by source (uniform, circuit size), then index and Newton degree.
    tables=[[] for _ in range(r)]
    for n in range(start,start+r):
        u=uni(r,n)
        tables[0].append(u)
        for c in range(2,r+1):
            d=one(r,c-1,c,n-c)
            j=2*c-r-1
            bound=Fr(C(n,j),C(c,j)) if j>=1 else 1
            tables[c-1].append([bound*(x-z) for x,z in zip(u,d)])
    tables=[[differences(col) for col in zip(*rows)] for rows in tables]
    def positive(i,s,sign,allow_zero=False):
        for a in range(r):
            diff=lambda row:sign*(row[i][a]-s*row[i-1][a])
            lower=diff(tables[0])-sum(max(0,diff(row)) for row in tables[1:])
            if lower<0 or (lower==0 and (a==0 or not allow_zero)):
                return False
        return True
    # Caveat: clipping mixed Newton coefficients of the product bound times
    # the defect gives a positive polynomial majorant at each integer n.
    for i in range(1,(r+1)//2):
        lo,hi=Fr(0),Fr(r+2)
        for _ in range(50):
            s=(lo+hi)/2
            a,b=positive(i,s,1),positive(i+1,s,-1)
            if a and b:
                break
            if not(a or b):
                return False
            if a:
                lo=s
            else:
                hi=s
        else:
            return False
    if r%2==0 and not positive(r//2,Fr(1),1,True):
        return False
    return True


if __name__=='__main__':
    import sys
    for r in range(3,int(sys.argv[1])+1):
        start=3*r+6
        while not tail(r,start):
            start+=r
            assert start<100*r
        for n in range(r+2,start):
            assert check(r,n) is None,(r,n,check(r,n))
        print('All ground sizes certified at rank',r,'; polynomial tail starts',start,flush=True)

