"""Unequal macro-substitutions in two six-port cubic cores; direct four-terminal objective."""
from collections import Counter
from fractions import Fraction
from itertools import product,permutations
from functools import reduce
from math import gcd
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import random
from connected_six import states,matching,matrices
from unequal_six import canonical_connections,trail
from two_copy import gates


def tensor(edges):
    ports=[[-i-1] for i in range(6)]
    for j,(u,v) in enumerate(edges):
        ports[u].append(2*j)
        ports[v].append(2*j+1)
    T=np.zeros((3,)*6+(15,),dtype=np.uint8)
    for s in product(range(3),repeat=6):
        mate={}
        for v,opt in enumerate(s):
            for i,p in enumerate(ports[v]):mate[p]=ports[v][i^(opt+1)]
        used=set();out=[]
        for p in range(-1,-7,-1):
            if p in used:continue
            a=p
            while True:
                used.add(a)
                b=mate[a];used.add(b)
                if b<0:break
                a=b^1
            out.append((-1-p,-1-b))
        if len(used)==24:T[s+(states.index(matching(out)),)]=1
    return T


def reduced(T,ww,j=None):
    if j is not None:T=np.moveaxis(T,j,-2)
    for i,w in enumerate(ww):
        if i!=j:T=np.tensordot(w,T,axes=(0,0))
    return T


def objective(Q):
    c,b,a=np.sort(Q,axis=-1).T
    n=a+b+c;b=b/n;c=c/n
    f=-.5*(1-b)*np.expm1(-2*b/(1-b))
    return (b-c)/(b-f)


def main():
    rng=random.Random(88117)
    graphs=[g for g in matrices((3,)*6) if len(set(g))==9 and all(a!=b for a,b in g)]
    raw=np.array(sorted(set(tuple(z) for _,z,_ in gates())),dtype=np.int64)
    grid=raw/raw.sum(axis=1)[:,None]
    combos=[(0,0,4),(0,1,3),(1,1,2),(0,2,2)]
    best=0
    certificates=Counter()
    for trial in range(320):
        ts=[]
        for _ in range(2):
            p=list(range(6));rng.shuffle(p)
            g=rng.choice(graphs)
            ts.append(tensor([(p[i],p[j]) for i,j in g]))
        typ=rng.choice(combos)
        wiring=canonical_connections(*typ)
        mat=np.zeros((15,15,3),dtype=np.int64)
        for i,j in product(range(15),repeat=2):
            h=trail(wiring,states[i],states[j])
            if h>=0:mat[i,j,h]=1
        codes=[[rng.randrange(len(grid)) for _ in range(6)] for side in range(2)]
        for sweep in range(4):
            improved=False
            for half in range(2):
                other=reduced(ts[1-half],grid[codes[1-half]])
                linker=np.tensordot(other,mat,axes=(0,1-half))
                order=list(range(6));rng.shuffle(order)
                for j in order:
                    slab=reduced(ts[half],grid[codes[half]],j)@linker
                    scores=objective(grid@slab)
                    ix=int(scores.argmax())
                    old=codes[half][j]
                    if scores[ix]>scores[old]+1e-10:
                        codes[half][j]=ix;improved=True
            if not improved:break
        l,r=[reduced(t.astype(object),raw[idx].astype(object)) for t,idx in zip(ts,codes)]
        c,b,a=sorted((l@mat[:,:,j].astype(object)@r) for j in range(3))
        if a*(b-c)<=c*c:
            certificates['strong']+=1
        else:
            s=Fraction(c,a)
            assert Fraction(b,a+c)<=sum(s**j/j for j in range(1,200,2)),(a,b,c)
            certificates['atanh']+=1
        score=float(objective(np.array([[c,b,a]],dtype=float))[0])
        if score>best:
            best=score
            div=reduce(gcd,[a,b,c])
            record=(trial,typ,a//div,b//div,c//div)
    print('independent two-core starts 320, all terminal objectives certified',dict(certificates))
    print('largest directly optimized relative asymmetry',best,'trial/wiring/reduced counts',record)


if __name__=='__main__':
    main()
