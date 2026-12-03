"""Exact descent DP on ideals and last labels; integer blocks store coefficients."""
from collections import defaultdict
from pathlib import Path
from math import factorial
import json
import networkx as nx
import sympy as sp

BASE=[(16,17),(4,13),(6,15),(4,6),(2,4),(14,16),(12,14),(1,4),(1,3),(13,17),(3,5),(5,7),(7,9),(9,11),(13,15),(11,13),(10,12),(6,8),(8,10),(2,11)]
def rank_floor(g):
    rank={}
    for v in nx.topological_sort(g):
        rank[v]=max((rank[u]+1 for u in g.predecessors(v)),default=0)
    return rank

def complete(g,r,H,sharing="private"):
    out=nx.DiGraph()
    edges=list(g.edges)
    edges += [(-1,v) for v in g if not g.in_degree(v)]
    edges += [(v,-2) for v in g if not g.out_degree(v)]
    rr=dict(r); rr.update({-1:-1,-2:H+1})
    for u,v in edges:
        gap=rr[v]-rr[u]
        assert gap>=1
        def interior(i):
            level=rr[u]+i
            if sharing=="source":
                return (u,level)
            if sharing=="target":
                return (v,level)
            return (u,v,i)
        chain=[u]+[interior(i) for i in range(1,gap)]+[v]
        nx.add_path(out,chain)
    out.remove_nodes_from([-1,-2])
    floor=rank_floor(out)
    assert all(floor[v]==floor[u]+1 for u,v in out.edges)
    assert all(floor[v]==H for v in out if not out.out_degree(v))
    return out

def numerator(g):
    order=list(nx.topological_sort(g))
    n=len(order)
    ids={v:i for i,v in enumerate(order)}
    pred=[sum(1<<ids[u] for u in g.predecessors(v)) for v in order]
    step=factorial(n).bit_length()
    block=(1<<step)-1
    layer={0:{-1:1}}
    for _ in order:
        nex={}
        for mask,ends in layer.items():
            for i,need in enumerate(pred):
                bit=1<<i
                if mask&bit or need&~mask: continue
                val=sum(x << (step if j>i else 0) for j,x in ends.items())
                nex.setdefault(mask|bit,{})[i]=val
        layer=nex
    value=sum(next(iter(layer.values())).values())
    coeff=[]
    while value:
        coeff.append(value&block); value >>= step
    return coeff

def root_count(w):
    x=sp.Symbol('x')
    f=sp.Poly.from_list(w[::-1],x)
    return sum(mult*len(q.intervals()) for q,mult in f.sqf_list()[1])

def trials(sharing="private"):
    for seed in json.loads(Path(__file__).with_name('seed-rows.json').read_text()):
        g=nx.transitive_reduction(nx.DiGraph(BASE+seed['edges']))
        assert numerator(g)==seed['w']
        low=rank_floor(g); down=rank_floor(g.reverse()); H=max(low.values())
        high={v:H-down[v] for v in g}
        for k in range(max(high[v]-low[v] for v in g)+1):
            ranks={v:min(high[v],low[v]+k) for v in g}
            out=complete(g,ranks,H,sharing)
            w=numerator(out)
            assert w==w[::-1]
            width=max(map(len,nx.antichains(out)))
            yield dict(seed=seed['id'],sharing=sharing,k=k,n=len(out),height=H,width=width,w=w,real=root_count(w),deg=len(w)-1)

if __name__=='__main__':
    import sys
    for row in trials(sys.argv[1] if len(sys.argv)>1 else "private"):
        print(json.dumps(row),flush=True)

