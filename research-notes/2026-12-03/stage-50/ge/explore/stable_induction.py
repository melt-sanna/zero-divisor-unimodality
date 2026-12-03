from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
from induction import match,matrices

ms=list(match(range(6)))
p=[int(i==1) for i in range(15)]
def step(p,i,j,n,d):
    def s(k):
        return j if k==i else i if k==j else k
    out=[]
    for m in ms:
        sm=tuple(sorted(tuple(sorted((s(a),s(b)))) for a,b in m))
        out.append((d-n)*p[ms.index(m)]+n*p[ms.index(sm)])
    factor=reduce(gcd,out)
    return [x//factor for x in out]
for args in [(1,2,7,9),(0,1,1,2),(2,5,2,7),(2,3,8,27),(3,4,4,17)]:
    p=step(p,*args)
w,v=matrices()
def margins(tr):
    a,b,c=sorted(map(int,tr),reverse=True)
    x=F(c,a)
    s=sum(x**i/i for i in range(1,12,2))
    err=x**13/(13*(1-x*x)) if x<1 else float('inf')
    return s-F(b,a+c),F(b,a+c)-s-err
print('matching weights',p)
for e,m in zip(combinations(range(6),2),w):
    tr=m@p
    print(e,*tr)
    assert margins(tr)[0]>F(1,2500)
print('star',v@p)
assert margins(v@p)[1]>F(1,600)
q=step(p,0,3,1,10000)
assert min(q)>0 and min(margins(m@q)[0] for m in w)>F(1,3000)
assert margins(v@q)[1]>F(1,700)
print('full-support star',v@q)
