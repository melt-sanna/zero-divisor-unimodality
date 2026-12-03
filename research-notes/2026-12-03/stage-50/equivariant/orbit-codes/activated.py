from blocks import uniform
from single import parts,char
from codual import z
from itertools import product
from math import factorial,prod
typ=(2,3,9)
lam=((2,),(1,1,1),(3,3,3))
order=prod(map(factorial,typ))
for hyper in [(),(2,),(0,2)]:
 left=right=0
 for ps in product(*(parts(k) for k in typ)):
    mult=order//prod(z(p) for p in ps)*prod(char(a,b) for a,b in zip(lam,ps))
    base=uniform(tuple(sorted(sum(ps,()))),5)
    sub=uniform(tuple(sorted(sum((ps[j] for j in hyper),()))),5) if hyper else (0,)*6
    a,b,c=[base[i]-sub[i] for i in range(3)]
    left+=mult*b*b;right+=mult*a*c
 assert left%order==right%order==0
 print("hyperplane blocks",hyper,"interior",left//order,"exterior",right//order,"gap",(left-right)//order)
