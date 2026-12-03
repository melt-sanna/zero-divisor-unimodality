from fractions import Fraction
from induction import matrices
from itertools import combinations

p=[1,12,1,5,5,85,5,8,9,5,2,9,1,8,4]
w,v=matrices()
for pair,mat in zip(combinations(range(6),2),w):
    c,b,a=sorted(map(int,mat@p))
    t=Fraction(c,a)
    lhs=Fraction(b,a+c)
    low=t
    for j in range(1,100):
        if low>lhs: break
        low+=t**(2*j+1)/(2*j+1)
    assert low>lhs
    print(pair,(a,b,c),'terms',j)
c,b,a=sorted(map(int,v@p))
t=Fraction(c,a)
excess=Fraction(b,a+c)-t-t**3/(3*(1-t*t))
assert excess>0
print('vertex',(a,b,c),'certified excess >=',excess)
