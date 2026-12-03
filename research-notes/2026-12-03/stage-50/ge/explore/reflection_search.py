"""Search actual eight-port switching networks against the seven-site reflection test."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from reflection import matchings
from two_copy import gates
from itertools import permutations,combinations
from functools import reduce
from math import gcd
from fractions import Fraction
from pathlib import Path
import numpy as np
import random,sys


def transitions():
    ms=[]
    for match in matchings(list(range(8))):
        a=[0]*8
        for i,j in match:a[i]=j;a[j]=i
        ms.append(tuple(a))
    choices=list(combinations(range(8),2))
    maps=[]
    for i,j in choices:
        dx=[];de=[]
        for m in ms:
            swap=list(range(8));swap[i],swap[j]=j,i
            dx.append(ms.index(tuple(swap[m[swap[k]]] for k in range(8))))
            if m[i]==j:
                de.append(-1)
            else:
                q=list(m)
                q[i],q[j]=j,i
                q[m[i]],q[m[j]]=m[j],m[i]
                de.append(ms.index(tuple(q)))
        maps.append((np.array(dx),np.array(de)))
    return choices,maps


def main():
    zz=np.load(sys.argv[1])
    C,A=zz['C'],zz['A']
    choices,maps=transitions()
    actual=sorted(set(tuple(z) for _,z,_ in gates()))
    raw=np.array(actual,dtype=np.int64);grid=raw/raw.sum(axis=1)[:,None]
    def rows(v,ch):
        dx,de=maps[ch]
        if v.dtype==object:
            h=np.zeros(len(v),dtype=object)
            for i,k in enumerate(de):
                if k>=0:h[k]+=v[i]
        else:h=np.bincount(de[de>=0],weights=v[de>=0],minlength=len(v))
        return np.stack((v,v[dx],h))
    def forward(v,word):
        for ch,k in word:v=grid[k]@rows(v,ch)
        return v
    rng=random.Random(7010)
    best=(2,None)
    for trial in range(140):
        n=rng.choice([3,4,5,7,9,12])
        start=rng.choice([0,2,12,90]) if trial%2==0 else rng.randrange(105)
        v0=np.eye(105)[start]
        w=[(rng.randrange(28),rng.randrange(len(grid))) for _ in range(n)]
        for sweep in range(4):
            order=list(range(n));rng.shuffle(order)
            changed=False
            for j in order:
                prefix=forward(v0,w[:j])
                opts={w[j][0],rng.randrange(28),rng.randrange(28),rng.randrange(28)}
                switch_score=2
                for ch in opts:
                    end=np.stack([forward(v,w[j+1:]) for v in rows(prefix,ch)])
                    mc=end@C@end.T;ma=end@A@end.T
                    denom=((grid@ma)*grid).sum(1)
                    scores=2*((grid@mc)*grid).sum(1)/np.maximum(denom,1e-200)
                    scores[denom==0]=2
                    k=int(scores.argmin())
                    if scores[k]<switch_score:
                        switch_score=scores[k];choice=(ch,k)
                if choice!=w[j]:
                    changed=True;w[j]=choice
            if not changed:break
        v=forward(v0,w)
        score=2*(v@C@v)/(v@A@v)
        if score<best[0]:best=(score,(start,w[:]))
    _,(start,w)=best
    v=np.eye(105,dtype=object)[start]
    for ch,k in w:v=raw[k].astype(object)@rows(v,ch)
    v=v//reduce(gcd,v)
    ratio=Fraction(2*(v@C.astype(object)@v),v@A.astype(object)@v)
    print('best genuine finite network C/A',float(ratio),ratio)
    print('initial matching',start,'eight-port gate sequence',[(choices[ch],actual[k]) for ch,k in w])
    print('mass on four domino matchings',Fraction(sum(v[j] for j in [0,2,12,90]),sum(v)))
    assert float(ratio)>=.564 or print('inspect immediately')


if __name__=='__main__':main()
