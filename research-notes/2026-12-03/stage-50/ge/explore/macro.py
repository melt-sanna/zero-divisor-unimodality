"""Exact path tensor + reproducible coordinate optimization with rational site weights."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import random
from itertools import permutations
from pathlib import Path
from math import expm1,ceil
import numpy as np
import networkx as nx


def topologies(n,seed,count):
    rng=random.Random(seed)
    while count:
        g=nx.random_regular_graph(4,n,seed=rng)
        if not nx.is_connected(g):
            continue
        for _ in range(20):
            e,f=rng.sample(list(g.edges()),2)
            if len(set(e+f))<4:
                continue
            h=g.copy()
            h.remove_edges_from((e,f))
            if nx.edge_connectivity(h)>=3:
                yield h, e+f
                count-=1
                break


def path_tensor(graph,term):
    n=len(graph)
    ports=[[] for _ in range(n)]
    for a,b in graph.edges():
        i,j=4*a+len(ports[a]),4*b+len(ports[b])
        ports[a].append(j)
        ports[b].append(i)
    start=[]
    for i,v in enumerate(term):
        start.append(4*v+len(ports[v]))
        ports[v].append(4*n+i)
    edge=np.array(sum(ports,[]))
    answer=np.zeros((3**n,3),dtype=np.uint8)
    # state 0,1,2 XOR masks 1,2,3 implement the three matchings on four ports.
    for offset in range(0,3**n,8192):
        ids=np.arange(offset,min(offset+8192,3**n))
        settings=(ids[:,None]//(3**np.arange(n-1,-1,-1)))%3+1
        row=np.arange(len(ids))
        def trace(p):
            steps=np.zeros(len(ids),dtype=int)
            for _ in range(2*n):
                live=p<4*n
                if not live.any():
                    break
                a=p[live]
                p[live]=edge[a^(settings[row[live],a//4])]
                steps+=live
            return p-4*n,steps
        end,steps=trace(np.full(len(ids),start[0]))
        next_end=np.where(end==1,2,1)
        _,more=trace(np.array(start)[next_end])
        valid=(steps+more==2*n)
        answer[ids[valid],end[valid]-1]=1
    return answer.reshape((3,)*(n+1))


def candidates():
    scale=100000
    unique={(1,1,1)}
    for b in [3000,5000,8000,12000,17000,22000,27000,32000,35000,37000,39000]:
        x=b/scale
        c=ceil(-0.5*(scale-b)*expm1(-2*x/(1-x)))
        if c<=b<=scale-b-c:
            unique.update(permutations((scale-b-c,b,c)))
    # A finite odd partial sum rigorously bounds atanh from below.
    from fractions import Fraction
    for row in unique:
        a,b,c=sorted(row,reverse=True)
        if a!=c:
            u=Fraction(c,a)
            assert Fraction(b,a+c)<=sum(u**j/j for j in range(1,102,2))
    return np.array(sorted(unique),dtype=int)


def objective(values):
    v=np.sort(values/values.sum(axis=-1,keepdims=True),axis=-1)
    c,b=v[...,0],v[...,1]
    f=-0.5*(1-b)*np.expm1(-2*b/(1-b))
    return (b-c)/(b-f)


def slice_matrix(tensor,weights,free):
    t=np.moveaxis(tensor,free,-2)
    for j,w in enumerate(weights):
        if j!=free:
            t=np.tensordot(w,t,axes=(0,0))
    return t


def main():
    rng=random.Random(913)
    raw=candidates()
    grid=raw/raw.sum(axis=1,keepdims=True)
    winner=None
    tests=0
    for n in [8,9,10,11]:
        best=-1
        for g,term in topologies(n,100+n,4):
            t=path_tensor(g,term)
            for retry in range(6):
                idx=[rng.randrange(len(raw)) for _ in range(n)]
                for sweep in range(8):
                    order=list(range(n))
                    rng.shuffle(order)
                    changed=False
                    for j in order:
                        mat=slice_matrix(t,grid[idx],j)
                        scores=objective(grid@mat)
                        k=int(scores.argmax())
                        tests+=len(grid)
                        if scores[k]>scores[idx[j]]+1e-12:
                            changed=True
                            idx[j]=k
                    if not changed:
                        break
                score=objective(grid[idx[j]]@slice_matrix(t,grid[idx],j))
                best=max(best,score)
                if winner is None or winner[0]<score:
                    winner=(float(score),list(g.edges()),term,raw[idx].tolist())
                    exact=t.astype(object)
                    for local in raw[idx].tolist():
                        exact=np.tensordot(np.array(local,dtype=object),exact,axes=(0,0))
                    winning_counts=sorted(exact.tolist(),reverse=True)
        print('n',n,'maximum normalized asymmetry',best,'cumulative site candidates',tests,flush=True)
    from fractions import Fraction
    a,b,c=winning_counts
    u=Fraction(c,a)
    assert Fraction(b,a+c) <= sum(u**j/j for j in range(1,22,2))
    print('strongest candidate',winner,flush=True)
    print('exact descending counts',winning_counts,'atanh lower certificate passed',flush=True)


if __name__=='__main__':
    main()


