"""Search for integer multiplicative relations of connected cograph P polynomials.

Only the size of a connected component is bounded. Multiplicities are unbounded.
Requires python-flint. Factorization at one positive integer v gives a necessary
condition on any relation over Q[u,v]; a full-rank incidence matrix is a proof
that no such relation is possible in this component catalogue.
"""
from argparse import ArgumentParser
from collections import defaultdict
from flint import fmpz_poly


def combined(a,b,join,v):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y*(v**(i*j) if join else 1)
    return tuple(c)


def lists(level,n,lower=(1,0)):
    for s in range(lower[0],n//2+1):
        for i in range(lower[1] if s==lower[0] else 0,len(level[s])):
            for tail in lists(level,n-s,(s,i)):
                yield ((s,i),)+tail
    for i in range(lower[1] if n==lower[0] else 0,len(level[n])):
        yield ((n,i),)


def catalogue(limit,v):
    level=[[] for _ in range(limit+1)]
    level[1]=[((),(1,1),(1,1))]
    for n in range(2,limit+1):
        chunk=[]
        for parts in lists(level,n):
            d=c=(1,)
            for s,i in parts:
                _,pc,pd=level[s][i]
                d=combined(d,pc,False,v)
                c=combined(c,pd,True,v)
            chunk.append((parts,c,d))
        level[n]=chunk
    return level


def peeling(level):
    rows=defaultdict(set)
    columns={}
    for n in range(1,len(level)):
        for i,(_,c,_) in enumerate(level[n]):
            unit,fac=fmpz_poly(list(c)).factor()
            assert abs(unit)==1
            col={tuple(map(int,g.coeffs())):int(e) for g,e in fac}
            idx=(n,i)
            columns[idx]=col
            for f in col:
                rows[f].add(idx)
    queue=[f for f,s in rows.items() if len(s)==1]
    peeled=0
    while queue:
        f=queue.pop()
        if len(rows[f])!=1:
            continue
        col=next(iter(rows[f]))
        for g in columns.pop(col):
            rows[g].remove(col)
            if len(rows[g])==1:
                queue.append(g)
        peeled+=1
    return peeled,columns


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("max_order",type=int)
    p.add_argument("--value",type=int,default=2)
    args=p.parse_args()
    level=catalogue(args.max_order,args.value)
    print("connected counts",list(map(len,level[1:])),flush=True)
    peeled,left=peeling(level)
    print("independent by elimination",peeled,"unresolved",len(left),flush=True)
    for a,v in list(left.items())[:8]:
        print(a,level[a[0]][a[1]][0],v,flush=True)
