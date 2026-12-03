from groups import *
import networkx as nx
def graphic(g):
    n=len(g)
    edges=[tuple(sorted(e)) for e in g.edges]
    m=len(edges)
    idx={e:i for i,e in enumerate(edges)}
    group=[tuple(idx[tuple(sorted([p[u],p[v]]))] for u,v in edges) for p in nx.isomorphism.GraphMatcher(g,g).isomorphisms_iter()]
    group=list(set(group))
    R=n-1
    @cache
    def rank(s):
        return bdim((1<<u)^(1<<v) for i,(u,v) in enumerate(edges) if s>>i&1)
    return lattice(m,R,rank),R,group
if __name__=="__main__":
    import contextlib,io
    cnt=Counter()
    for num,g in enumerate(nx.graph_atlas_g()):
        n=len(g)
        if not 4<=n<=6 or not nx.is_connected(g):continue
        data=graphic(g)
        if len(data[-1])==1:continue
        check(f"atlas-{num}",*data)
        cnt[n]+=1
    print("Totals by vertex count:",cnt)
