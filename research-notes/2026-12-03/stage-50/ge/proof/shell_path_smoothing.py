"""Exact smoothing of a five-site path, grouping far ends at the same vertex."""
from functools import lru_cache
from fractions import Fraction as F
from shell_forest_ten import row_edges,owners
from shell_ten_cap import canon,certificate
from shell_two_path import far_graphs,near_witness


@lru_cache(maxsize=32000)
def route(n,edges):
    if n==5:
        return row_edges(edges)
    v=n-1
    older=tuple(e for e in edges if e[1]!=v)
    nbr=[a for a,b in edges if b==v and a<v]
    if not nbr:return (0,0,0)
    if len(nbr)==2:
        return tuple(2*x for x in route(n-1,tuple(sorted(older+(tuple(sorted(nbr)),)))))
    assert len(nbr)==4
    out=[0,0,0]
    for i in (1,2,3):
        c,d=[nbr[j] for j in (1,2,3) if j!=i]
        rem=tuple(sorted(older+canon(((nbr[0],nbr[i]),(c,d)))))
        for j,x in enumerate(route(n-1,rem)):out[j]+=x
    return tuple(out)


def rows(d,ends):
    far_ports=tuple(i for i in range(10) if i not in ends)+tuple(range(10,10+2*d))
    def own(i):return owners[i] if i<10 else 5+(i-10)//2
    fixed=[(0,4),(1,4),(2,4),(own(ends[0]),5),(own(ends[1]),4+d)]
    fixed.extend((i,i+1) for i in range(5,4+d))
    for far in far_graphs(far_ports):
        core=canon(fixed+[(own(x),own(y)) for x,y in far])
        yield far,route(5+d,core)


def main(d,ends):
    unique={}
    count=0
    for far,row in rows(d,ends):
        if sum(row):
            unique.setdefault(row,far)
            count+=1
    gap=certificate(unique)
    if gap<=0 and near_witness(unique) is None:
        gap=certificate(unique,resolution=10000,terms=16)
    print("path size",d,"ends",ends,"positive far multigraphs",count,"distinct rows",len(unique),
          "gap lower times 1e6",(gap*10**6).__floor__(),flush=True)
    if gap<=0:
        print("outside hull example",near_witness(unique))


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--length',type=int,default=5)
    parser.add_argument('--ends',type=int,nargs=2,default=(6,9))
    args=parser.parse_args()
    main(args.length,tuple(args.ends))
