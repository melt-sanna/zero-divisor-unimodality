"""Exact test of a proposed one-ReCom reduction of a path district adjacency graph."""

from itertools import combinations
from random import Random
import argparse
import networkx as nx


def check(graph):
    n=len(graph)
    k=n//3
    full=(1<<n)-1
    neighbors=[sum(1<<q for q in graph[p]) for p in range(n)]
    def nb(t):
        out=0
        while t:
            b=t&-t
            out|=neighbors[b.bit_length()-1]
            t-=b
        return out
    def conn(t):
        seen=t&-t
        while new:=(nb(seen)&t&~seen):
            seen|=new
        return seen==t
    tiles=[sum(1<<i for i in c) for c in combinations(range(n),k)]
    tiles=[a for a in tiles if conn(a)]
    possible=set(tiles)
    exposed=set()
    plans=[]
    for idx,a in enumerate(tiles):
        touch=nb(a)
        for b in tiles[idx+1:]:
            if a&b:
                continue
            c=full^a^b
            if c not in possible or c<max(a,b):
                continue
            triangular=bool(touch&b and touch&c and nb(b)&c)
            if triangular:
                exposed.update((a,b,c))
            else:
                plans.append((a,b,c))
    for plan in plans:
        if exposed.isdisjoint(plan):
            return len(plans),plan
    return len(plans),None


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--n",type=int,default=6)
    ap.add_argument("--samples",type=int,default=200)
    args=ap.parse_args()
    rng=Random(14039)
    if args.n==6:
        graphs=(g for g in nx.graph_atlas_g() if len(g)==6 and nx.is_biconnected(g))
    else:
        def gen():
            for _ in range(args.samples):
                n=args.n
                if rng.randrange(2):
                    g=nx.cycle_graph(n)
                    for a,b in combinations(range(n),2):
                        if rng.random()<0.15:
                            g.add_edge(a,b)
                else:
                    edges=[(0,1),(1,2),(2,0)]
                    g=nx.Graph(edges)
                    for j in range(3,n):
                        a,b=rng.sample(range(j),2)
                        g.add_edges_from([(a,j),(b,j)])
                yield g
        graphs=gen()
    total=0
    checked=0
    for g in graphs:
        paths,record=check(g)
        total+=paths
        checked+=1
        if record is not None:
            print("COUNTEREXAMPLE to auxiliary lemma",len(g),sorted(g.edges()),record,flush=True)
            return
    print("auxiliary one-move test passed",checked,"graphs",total,"path partitions",flush=True)


if __name__=="__main__":
    main()
