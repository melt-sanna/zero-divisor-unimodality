from ferrers import *
from functools import lru_cache
from math import exp
from random import Random
from sweep import boundary
rng=Random(204843)
@lru_cache(maxsize=100000)
def score(s):
    return len(options(s))+int(s in F)*100

def swaps(a,b):
    inter=boundary(a)&b
    outer=boundary(b)&a
    while inter:
        x=inter&-inter; inter-=x
        m=outer
        while m:
            y=m&-m; m-=y
            aa=a^x^y;bb=b^x^y
            if connected(aa) and connected(bb):yield aa,bb

if __name__=='__main__':
    best=10000
    initial=gen()
    for outer in range(220):
        p=list(next(initial)); sc=sum(map(score,p))
        for step in range(160):
            i,j=rng.sample(range(3),2)
            moves=list(swaps(p[i],p[j]))
            if not moves:continue
            aa,bb=rng.choice(moves)
            ns=sc+score(aa)+score(bb)-score(p[i])-score(p[j])
            if ns<best:
                pp=p.copy();pp[i]=aa;pp[j]=bb
                print(ns,render(pp),sep='\n',flush=True);best=ns
                if not ns:quit()
            if ns<=sc or rng.random()<exp((sc-ns)/(1.2+4*(1-step/160))):
                p[i],p[j]=aa,bb;sc=ns
