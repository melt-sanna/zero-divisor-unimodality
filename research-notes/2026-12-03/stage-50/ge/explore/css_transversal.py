"""Weighted transversal bases of IAS matrices and CSS subspaces, exact root channels."""
from itertools import product,permutations
from fractions import Fraction
from functools import reduce
from math import gcd
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import random
import numpy as np
import networkx as nx
from macro import candidates,objective,slice_matrix
from two_copy import gates


def graph_triples(G,root):
    nodes=[i for i in G if i!=root]+[root]
    return [(1<<k,sum(1<<nodes.index(j) for j in G[v])) for k,v in enumerate(nodes)]


def css_triples(rows,n,root):
    ortho=[j for j in range(1,1<<n) if all((j&r).bit_count()%2==0 for r in rows)]
    basis=[0]*n
    dual=[]
    def red(x):
        for i in range(n-1,-1,-1):
            if x>>i&1:x^=basis[i]
        return x
    for c in ortho:
        t=red(c)
        if t:
            basis[t.bit_length()-1]=t
            dual.append(c)
    assert len(dual)+len(rows)==n
    return [(sum(((r>>v)&1)<<i for i,r in enumerate(rows)),
             sum(((r>>v)&1)<<(len(rows)+i) for i,r in enumerate(dual)))
            for v in list(range(root))+list(range(root+1,n))+[root]]


def tensor(cols):
    n=len(cols)-1
    bas=[0]*(n+1)
    out=np.zeros((3,)*n+(3,),np.uint8)
    flat=out.reshape(-1,3)
    def rd(x):
        while x:
            pivot=bas[x.bit_length()-1]
            if not pivot: break
            x^=pivot
        return x
    def dfs(j,k):
        l,r=cols[j]
        if j==n:
            zs=[i for i,x in enumerate((l,r,l^r)) if rd(x)==0]
            assert len(zs)==1, zs
            flat[k,zs[0]]=1
            return
        for i,x in enumerate((l,r,l^r)):
            value=rd(x)
            if value:
                p=value.bit_length()-1
                bas[p]=value
                dfs(j+1,3*k+i)
                bas[p]=0
    dfs(0,0)
    return out


def exact_status(counts):
    a,b,c=sorted(map(int,counts),reverse=True)
    if b*a<=c*(a+c):return 'strong'
    r=Fraction(c,a)
    target=Fraction(b,a+c)
    tot=0
    for j in range(1,1000,2):
        tot+=r**j/j
        if tot>=target:return 'inside'
        if r<1 and tot+r**(j+2)/((j+2)*(1-r*r))<target:return 'OUTSIDE'
    raise ArithmeticError((a,b,c))


def optimize(tensor,grid,raw,rng,trials):
    n=tensor.ndim-1
    best=(-1,None,None)
    for trial in range(trials):
        idx=[rng.randrange(len(raw)) for _ in range(n)]
        for _ in range(8):
            changed=False
            order=list(range(n));rng.shuffle(order)
            for j in order:
                m=slice_matrix(tensor,grid[idx],j)
                values=grid@m
                with np.errstate(invalid='ignore',divide='ignore'):
                    scores=objective(values)
                scores=np.where(values.sum(axis=1)>0,scores,-np.inf)
                k=int(np.nanargmax(scores))
                if scores[k]>scores[idx[j]]+1e-10:
                    idx[j]=k;changed=True
            if not changed:break
        v=tensor.astype(object)
        for w in raw[idx]:v=np.tensordot(w.astype(object),v,axes=(0,0))
        score=float(objective(np.array(v/float(max(v)),float)[None,:])[0])
        if score>best[0]:
            best=(score,idx[:],v//reduce(gcd,v))
        if exact_status(v)=='OUTSIDE':
            break
    return best


def main():
    rng=random.Random(4562)
    actual=set(tuple(v) for _,v,_ in gates())
    raw=np.array(sorted(actual|set(map(tuple,candidates()))),dtype=np.int64)
    grid=raw/raw.sum(axis=1)[:,None]
    specs=[]
    for n in [5,7]:
        g=nx.wheel_graph(n+1)
        specs.extend([(f'wheel{n}-hub',graph_triples(g,0)),(f'wheel{n}-rim',graph_triples(g,1))])
    cols=[1,2,4,3,5,6,7]
    fano=[sum((v>>j&1)<<i for i,v in enumerate(cols)) for j in range(3)]
    ext=[1<<j|((15^(1<<j))<<4) for j in range(4)]
    specs.extend([('Fano-CSS',css_triples(fano,7,6)),
                  ('extended-Hamming-CSS',css_triples(ext,8,7)),
                  ('Petersen',graph_triples(nx.petersen_graph(),0))])
    for name,cols in specs:
        T=tensor(cols)
        best,idx,counts=optimize(T,grid,raw,rng,60)
        print(name,'uniform',T.reshape(-1,3).sum(axis=0).tolist(),
              'score',best,'exact',exact_status(counts),'reduced counts',counts.tolist(),
              'weights',raw[idx].tolist(),flush=True)
        if exact_status(counts)=='OUTSIDE':
            print('weighted tensor crossing; locally exact catalogue',all(tuple(x) in actual for x in raw[idx]),flush=True)


if __name__=='__main__':
    main()
