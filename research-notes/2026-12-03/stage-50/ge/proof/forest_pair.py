"""Exact all-edge partitions and independent monomial polarization for the rooted inequality."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import factorial, prod
from random import Random

stats=Counter()


def component_labels(n, edges, mask):
    parent=list(range(n))
    def find(v):
        while parent[v]!=v:
            v=parent[v]
        return v
    for j,(u,v) in enumerate(edges):
        if mask>>j&1:
            parent[find(u)]=find(v)
    return [find(i) for i in range(n)]


def families(n, edges):
    """Direct subset classification; roots are 0 and 1."""
    trees,forests,unicycles=set(),set(),set()
    size=len(edges)
    for s in range(1<<size):
        k=s.bit_count()
        if k not in (n-2,n-1):
            continue
        cc=component_labels(n,edges,s)
        if k==n-1 and len(set(cc))==1:
            trees.add(s)
        if n>=2 and k==n-2 and len(set(cc))==2 and cc[0]!=cc[1]:
            forests.add(s)
    for s in range(1<<size):
        if s.bit_count()!=n:
            continue
        # Removable edges of a connected spanning unicycle are exactly its cycle.
        roots=set()
        for j,(u,v) in enumerate(edges):
            if s>>j&1 and s^(1<<j) in trees:
                roots.update((u,v))
        if {0,1}<=roots:
            unicycles.add(s)
    return trees,forests,unicycles


def partition_counts(n,edges):
    trees,forests,unicycles=families(n,edges)
    full=(1<<len(edges))-1
    return (sum((full^s) in trees for s in trees),
            sum((full^s) in unicycles for s in forests))


def drop(v,edges):
    return tuple((a-(a>v),b-(b>v)) for a,b in edges if v not in (a,b))


def root_in_path(n,edges,mask,x,y,v):
    # Endpoints included, and the path from x to itself consists of x alone.
    if v in (x,y):
        return True
    if x==y:
        return False
    restricted=tuple(e for j,e in enumerate(edges) if mask>>j&1 and v not in e)
    cc=component_labels(n,restricted,(1<<len(restricted))-1)
    return cc[x]!=cc[y]


@lru_cache(None)
def reduced(n,edges):
    assert len(edges)==2*n-2
    if any(a==b for a,b in edges):
        stats['loop']+=1
        return (0,0)
    if len(set(component_labels(n,edges,(1<<len(edges))-1)))>1:
        stats['disconnected']+=1
        return (0,0)
    inc=[[j for j,e in enumerate(edges) if v in e] for v in range(n)]
    for v in range(2,n):
        if len(inc[v])<2:
            stats['internal degree below two']+=1
            return (0,0)
        if len(inc[v]) not in (2,3):
            continue
        after=drop(v,edges)
        if len(inc[v])==2:
            stats['degree two']+=1
            t,f=reduced(n-1,tuple(sorted(after)))
            return 2*t,2*f
        stats['degree three']+=1
        t=f=0
        for leaf in inc[v]:
            ends=[sum(edges[j])-v for j in inc[v] if j!=leaf]
            e=tuple(sorted(u-(u>v) for u in ends))
            t0,f0=reduced(n-1,tuple(sorted(after+(e,))))
            t+=t0
            f+=f0
        return t,f
    if min(len(inc[0]),len(inc[1]))<2:
        stats['root degree below two']+=1
        return (0,0)
    assert len(inc[0])==len(inc[1])==2
    stats['terminal path']+=1
    x,y=[sum(edges[j])-1 for j in inc[0]]
    after=drop(0,edges)
    full=(1<<len(after))-1
    trees=families(n-1,after)[0]
    tt=sum((full^s) in trees for s in trees)
    fu=sum((full^s) in trees and root_in_path(n-1,after,s,x,y,0) for s in trees)
    return (2*tt,fu)


def verify_squarefree():
    rng=Random(983)
    for n in range(2,8):
        edge_types=[(u,v) for u in range(n) for v in range(u,n)]
        if n<=4:
            graphs=combinations_with_replacement(edge_types,2*n-2)
        else:
            graphs=[]
            for _ in range(125):
                # Mix truly loop-bearing multigraphs, loopless multigraphs and
                # unions of two independent random spanning trees.
                loopless=[e for e in edge_types if e[0]!=e[1]]
                graphs.append(tuple(sorted(rng.choices(edge_types,k=2*n-2))))
                graphs.append(tuple(sorted(rng.choices(loopless,k=2*n-2))))
                tree_union=[]
                for _ in range(2):
                    order=list(range(n))
                    rng.shuffle(order)
                    tree_union.extend(tuple(sorted((order[i],rng.choice(order[:i])))) for i in range(1,n))
                graphs.append(tuple(sorted(tree_union)))
        total=positive=0
        for g in graphs:
            brute=partition_counts(n,g)
            assert brute==reduced(n,g),(n,g,brute,reduced(n,g))
            assert brute[0]>=2*brute[1]
            positive+=brute[0]>2*brute[1]
            total+=1
        print('squarefree n',n,'graphs',total,'strict',positive,flush=True)


def index(mask,size):
    # Base four per labelled edge; no exponent of interest exceeds two.
    return sum(1<<(2*i) for i in range(size) if mask>>i&1)


def polynomial(left,right):
    return Counter(i+j for i in left for j in right)


def verify_clones(n,edges):
    size=len(edges)
    t,f,u=[[index(s,size) for s in family] for family in families(n,edges)]
    tt,fu,ff=polynomial(t,t),polynomial(f,u),polynomial(f,f)
    correction=Counter()
    for j,e in enumerate(edges):
        if e==(0,1):
            for m,k in ff.items():
                correction[m+2*(1<<(2*j))]+=k
    checked=corrected=strict=0
    keys=set()
    for mult in product(range(3),repeat=size):
        if sum(mult)!=2*n-2:
            continue
        m=sum(a<<(2*i) for i,a in enumerate(mult))
        keys.add(m)
        clones=tuple(e for k,e in zip(mult,edges) for _ in range(k))
        t0,f0=partition_counts(n,clones)
        scale=prod(factorial(a) for a in mult)
        assert t0==scale*tt[m]
        assert 2*f0==scale*(2*fu[m]+correction[m])
        slack=tt[m]-2*fu[m]-correction[m]
        assert t0-2*f0==scale*slack and slack>=0
        corrected+=correction[m]>0
        strict+=slack>0
        checked+=1
    assert set().union(tt,fu,correction)<=keys
    print('polarization n',n,'labelled edges',edges,'coefficients',checked,
          'nonzero direct correction',corrected,'strict',strict,flush=True)


if __name__=='__main__':
    verify_squarefree()
    print('reduction branches',dict(sorted(stats.items())),flush=True)
    verify_clones(2,((0,1),(0,1),(0,0),(1,1)))
    verify_clones(3,((0,1),(0,1),(0,2),(1,2),(1,2),(2,2)))
    verify_clones(4,((0,1),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(3,3)))
    verify_clones(5,((0,1),(0,2),(1,2),(1,3),(2,3),(2,4),(3,4),(3,4)))
