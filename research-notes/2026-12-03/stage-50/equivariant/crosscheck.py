"""Compare three structural formulas with direct fixed-flat flags on explicit matroids."""
from functools import cache
from itertools import combinations
from pathlib import Path
import sys
from braid import braid,partitions
from signed_books import bipartitions,characters
from spikes import graph_row,correction
sys.path.insert(0,str(Path(__file__).resolve().parent/'symmetry'))
from groups import flat_flags,bdim,lattice


def perm(cycles):
    off=0
    g=[]
    for l in cycles:
        g.extend(off+(j+1)%l for j in range(l))
        off+=l
    return g


def braid_checks():
    count=0
    for n in range(2,8):
        edges=list(combinations(range(n),2))
        vectors=[(1<<a)^(1<<b) for a,b in edges]
        @cache
        def rank(s):
            return bdim(v for i,v in enumerate(vectors) if s&(1<<i))
        flats=lattice(len(edges),n-1,rank)
        for g in partitions(n):
            p=perm(g)
            edge_action=[edges.index(tuple(sorted((p[a],p[b])))) for a,b in edges]
            assert tuple(flat_flags(flats,n-1,edge_action))==braid(g)[1]
            count+=1
    return count


def book_checks():
    book,spike=0,0
    for n in range(3,6):
        vs=[(1<<(i+1))^j for i in range(n) for j in (0,1)]
        @cache
        def rank(s):
            return bdim(v for i,v in enumerate(vs+[1]) if s&(1<<i))
        flats=lattice(2*n+1,n+1,rank)
        even={sum(1<<(2*j+((a>>j)&1)) for j in range(n)) for a in range(1<<n) if a.bit_count()%2==0}
        fsp=lattice(2*n,n,lambda s: min(rank(s),n)-(s in even))
        for plus,minus in bipartitions(n):
            cyc=plus+minus
            p=perm(cyc)
            flips=[0]*n
            off=sum(plus)
            for v in minus:
                flips[off]=1
                off+=v
            for swapped in range(2 if not minus and not any(v%2 for v in plus) else 1):
                if swapped:
                    flips[0]^=1
                    flips[p.index(0)]^=1
                action=[2*p[i]+(bit^flips[i]) for i in range(n) for bit in (0,1)]
                y=tuple(flat_flags(flats,n+1,action+[2*n]))
                sign=(-1)**(n-len(cyc))
                assert y==tuple(sign*v for v in characters(plus,minus))
                book+=1
                if len(minus)%2:
                    continue
                moved=lambda s:sum(1<<action[i] for i in range(2*n) if s&(1<<i))
                keep=sum(moved(s)==s for s in even)
                pred=tuple(v-keep*w for v,w in zip(graph_row(plus,minus,n),correction(cyc)))
                assert tuple(flat_flags(fsp,n,action))==pred
                spike+=1
    return book,spike


if __name__=='__main__':
    print('Braid classes compared directly with fixed-flat flags:',braid_checks(),flush=True)
    print('Signed book and tightened spike class comparisons:',book_checks(),flush=True)
