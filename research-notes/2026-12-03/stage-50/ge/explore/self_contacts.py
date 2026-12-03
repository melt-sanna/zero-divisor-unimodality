"""Explicit visits, bordered interlacement, and an irreducible non-permutation graph."""
from itertools import product,combinations
from collections import Counter
import networkx as nx


def physical(words):
    names=sorted(set(''.join(words)))
    idx={v:i for i,v in enumerate(names)}
    visited=Counter()
    edges={}
    for k,word in enumerate(words):
        prev=-1-2*k
        for v in word:
            a=4*idx[v]+2*visited[v]
            visited[v]+=1
            edges[prev],edges[a]=a,prev
            prev=a+1
        end=-2-2*k
        edges[prev],edges[end]=end,prev
    assert set(visited.values())=={2}
    hist=[Counter() for _ in range(3)]
    for setting in product(range(3),repeat=len(idx)):
        ends=set(range(-4,0))
        covered=0
        cls=None
        while ends:
            p=max(ends)
            ends.remove(p)
            q=edges[p]
            while q>=0:
                covered+=1
                q=edges[q^(setting[q//4]+1)]
            ends.remove(q)
            if p==-1:
                cls=-2-q
        if covered==2*len(idx):
            hist[cls][sum(v!=0 for v in setting)]+=1
    return hist


def rank(rows):
    basis={}
    for x in rows:
        while x:
            bit=x.bit_length()-1
            if bit not in basis:
                basis[bit]=x
                break
            x^=basis[bit]
    return len(basis)


def bordered(words):
    word=words[0]+'#'+words[1]+'#'
    names=sorted(set(word)-{'#'})
    def crosses(a,b):
        return word[word.index(a)+1:word.rindex(a)].count(b)==1
    h=[Counter() for _ in range(3)]
    for st in product(range(3),repeat=len(names)):
        active=[v for v,x in zip(names,st) if x]
        diag={v:x-1 for v,x in zip(names,st) if x}
        k=len(active)
        u=sum(int(crosses(v,'#'))<<i for i,v in enumerate(active))
        rows=[sum((diag[v] if v==w else int(crosses(v,w)))<<j for j,w in enumerate(active)) for v in active]
        ext=[r|(((u>>i)&1)<<k) for i,r in enumerate(rows)]
        yes=[rank(rows)==k]+[rank(ext+[u|(d<<k)])==k+1 for d in (0,1)]
        if sum(yes)==2:
            h[yes.index(False)][k]+=1
        else:
            assert sum(yes)==0
    return h


def petersen_obstruction():
    g=nx.MultiGraph(nx.petersen_graph())
    g.add_edges_from((i,i+5) for i in range(5))
    g.remove_node(0)
    g.add_edges_from((i,j) for i in (10,11,12) for j in (13,14,15,16))
    g.add_edges_from(zip((1,4,5,5),(13,14,15,16)))
    g.remove_node(10)
    term=(13,14,15,16)
    assert all(g.degree(v)==4-(v in term) for v in g)
    edges=list(g.edges())
    mincut=min(sum((a in s)!=(b in s) for a,b in edges) for k in range(1,len(g)//2+1) for s in combinations(g,k))
    assert mincut==3
    def paths(v,seen):
        if len(seen)==len(g):
            return int(v in term)
        return sum(paths(w,seen|{w}) for w in g[v] if w not in seen)
    assert sum(paths(v,{v}) for v in term)==0
    print('gadget vertices',len(g),'min internal edge cut',mincut,'Hamilton paths between terminals',0)


def main():
    for words in [('pq','pq'),('sspq','pq'),('spsq','pq'),('sqpst','qpt'),('prqs','qrsp')]:
        a,b=physical(words),bordered(words)
        assert sorted(tuple(sorted(p.items())) for p in a)==sorted(tuple(sorted(p.items())) for p in b)
        print(words, [dict(sorted(p.items())) for p in a], 'unweighted', [sum(p.values()) for p in a])
    petersen_obstruction()


if __name__=='__main__':
    main()
