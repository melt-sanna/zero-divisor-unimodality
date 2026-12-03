"""Actual forest closures of the two six-cycles. Stdlib Python 3."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from random import Random
import argparse


def canonical(a,b):
    return (a,b) if a<b else (b,a)


def boundary():
    # Each D1 edge supplies two new port labels; its old endpoints are recorded.
    owners=[]
    for i in range(6):
        for j in (i,(i+3)%6):
            if (i,j)!=(0,0):
                owners.extend([i,6+j])
    d1={i:i^1 for i in range(22)}
    singles=[]
    d0={}
    for v in range(12):
        ports=[i for i,w in enumerate(owners) if v==w]
        if len(ports)==1:
            singles.extend(ports)
        else:
            a,b=ports
            d0[a],d0[b]=b,a
    a,b=singles
    d0[a],d0[b]=b,a
    cycles=[]
    unseen=set(d0)
    while unseen:
        v=min(unseen)
        path=[]
        while v in unseen:
            path.extend([v,d0[v]])
            unseen.difference_update(path[-2:])
            v=d1[path[-1]]
        assert v==path[0]
        cycles.append(tuple(path))
    return owners,cycles


def trees(cycle):
    """All consecutive-triple expansions, as sets of incident port/internal labels."""
    from itertools import permutations

    def expand(row, fresh):
        if len(row)==4:
            yield (row,)
            return
        for i in range(len(row)):
            turned=row[i:]+row[:i]
            for rest in expand((fresh,)+turned[3:],fresh-1):
                yield (turned[:3]+(fresh,),)+rest

    results=set()
    for vertices in expand(cycle,-1):
        neg=sorted({x for vs in vertices for x in vs if x<0})
        keys=[]
        for perm in permutations(neg):
            rename=dict(zip(neg,perm))
            keys.append(tuple(sorted(tuple(sorted(rename.get(x,x) for x in vs)) for vs in vertices)))
        results.add(min(keys))
    return results


def graph(owners, forest):
    edges=[(6*s+i,6*s+(i+1)%6) for s in (0,1) for i in range(6)]+[(0,6)]
    next_vertex=12
    for component in forest:
        internal={}
        for ports in component:
            for port in ports:
                if port>=0:
                    edges.append((owners[port],next_vertex))
                elif port in internal:
                    edges.append((internal.pop(port),next_vertex))
                else:
                    internal[port]=next_vertex
            next_vertex+=1
        assert not internal
    return next_vertex,edges


def vertex_order(size,edges):
    nbr=[[] for _ in range(size)]
    for a,b in edges:
        nbr[a].append(b)
        nbr[b].append(a)
    rng=Random(4843)
    best=None
    for attempt in range(18):
        done=set()
        order=[]
        width=0
        cost=0
        for _ in range(size):
            candidates=[]
            for v in range(size):
                if v not in done:
                    new=width+len(nbr[v])-2*sum(w in done for w in nbr[v])
                    candidates.append((new,rng.random(),v))
            width,_,v=min(candidates)
            # Cost approximates number of active matching states.
            cost+=max(1,3**(width//2))
            done.add(v)
            order.append(v)
        if best is None or cost<best[0]:
            best=cost,order
    return best[1]


@lru_cache(maxsize=None)
def matchings(items):
    if not items:
        return ((),)
    x=items[0]
    return tuple(((x,items[i]),)+rest for i in range(1,len(items))
                 for rest in matchings(items[1:i]+items[i+1:]))


@lru_cache(maxsize=200000)
def transfers(state,used,new_count):
    old=len(state)
    fresh=tuple(range(old,old+new_count))
    kept=tuple(i for i in range(old) if i not in used)+fresh
    relabel={v:i for i,v in enumerate(kept)}
    counts=defaultdict(int)
    for route in matchings(used+fresh):
        mate=dict(enumerate(state))
        circles=0
        for a,b in route:
            u=mate.pop(a,None)
            if u==b:
                del mate[b]
                circles+=1
                continue
            v=mate.pop(b,None)
            u=a if u is None else u
            v=b if v is None else v
            mate[u],mate[v]=v,u
        target=tuple(relabel[mate[x]] for x in kept)
        counts[target,circles]+=1
    return tuple((s,c,m) for (s,c),m in counts.items())


def circuit_poly(size,edges):
    order=vertex_order(size,edges)
    active=[]
    states={():1}
    choices=1
    for v in range(size):
        degree=sum(v in e for e in edges)
        for i in range(1,degree,2):
            choices*=i
    bits=choices.bit_length()+1
    for v in order:
        touched=[i for i,e in enumerate(edges) if v in e]
        used=tuple(i for i,e in enumerate(active) if e in touched)
        new=[e for e in touched if e not in active]
        later=defaultdict(int)
        for state,packed in states.items():
            for dest,c,m in transfers(state,used,len(new)):
                later[dest]+=(m*packed)<<(bits*c)
        active=[e for e in active if e not in touched]+new
        states=later
    assert not active and list(states)==[()]
    packed=states[()]
    coeff=[]
    while packed:
        coeff.append(packed% (1<<bits))
        packed >>= bits
    assert sum(coeff)==choices
    return coeff


def canonical_tree(tree):
    from itertools import permutations
    labels=sorted({x for ports in tree for x in ports if x<0})
    return min(tuple(sorted(tuple(sorted(dict(zip(labels,p)).get(x,x) for x in ports))
                            for ports in tree))
               for p in permutations(range(-len(labels),0)))


def coarsen(tree):
    # All contractions of subsets of the internal edges.
    negatives=sorted({x for vs in tree for x in vs if x<0})
    for mask in range(1<<len(negatives)):
        blocks=[set(vs) for vs in tree]
        for i,x in enumerate(negatives):
            if mask>>i&1:
                left,right=[vs for vs in blocks if x in vs]
                blocks.remove(left)
                blocks.remove(right)
                blocks.append(left.symmetric_difference(right))
        yield canonical_tree(blocks)


def verify_routes(tree,cycle):
    from collections import Counter
    counts=Counter(x for ports in tree for x in ports)
    assert {x for x in counts if x>=0}==set(cycle)
    assert all(v==(1 if x>=0 else 2) for x,v in counts.items())
    nodes={x:[i for i,ports in enumerate(tree) if x in ports] for x in counts}
    for edge in [x for x in counts if x<0]:
        seen={nodes[edge][0]}
        stack=list(seen)
        while stack:
            i=stack.pop()
            for x in tree[i]:
                if x>=0 or x==edge:
                    continue
                for neighbor in nodes[x]:
                    if neighbor not in seen:
                        seen.add(neighbor)
                        stack.append(neighbor)
        side={x for i in seen for x in tree[i] if x>=0}
        for parity in (0,1):
            assert sum((cycle[i] in side)!=(cycle[(i+1)%len(cycle)] in side)
                       for i in range(parity,len(cycle),2))==1


def junctions(owners,forest):
    # Start from a minimal representative. Join two or all three trees via
    # independent identifications of branching vertices, or points on internal edges.
    size,edges=graph(owners,forest)
    groups=[]
    offset=12
    for tree in forest:
        members=range(offset,offset+len(tree))
        sites=[('v',v) for v in members]
        sites += [('e',i) for i,(a,b) in enumerate(edges) if a in members and b in members]
        groups.append(sites)
        offset+=len(tree)
    families=[]
    for i,j in ((0,1),(0,2),(1,2)):
        for a,b in product(groups[i],groups[j]):
            families.append((a,b))
    # Joining three edge interiors creates a degree-six junction. The general
    # three-vertex merge can reach degree twelve; it is excluded from this sample.
    for sites in product(*groups):
        if sum(s[0]=='v' for s in sites)<=1:
            families.append(sites)
    rows=[]
    for sites in families:
        modified=list(edges)
        vertices=[]
        for kind,v in sites:
            if kind=='v':
                vertices.append(v)
            else:
                w=size+sum(s>=size for s in vertices)
                a,b=modified[v]
                modified[v]=(a,w)
                modified.append((w,b))
                vertices.append(w)
        joined=[(vertices[0] if a in vertices else a,
                 vertices[0] if b in vertices else b) for a,b in modified]
        labels={x:i for i,x in enumerate(sorted({v for e in joined for v in e}))}
        joined=[(labels[a],labels[b]) for a,b in joined]
        row=circuit_poly(len(labels),joined)
        peak=row.index(max(row))
        assert row[:peak+1]==sorted(row[:peak+1]) and row[peak:]==sorted(row[peak:],reverse=True)
        rows.append(row)
    from collections import Counter
    print("junctions",len(families),"distinct",len(set(map(tuple,rows))),
          "modes",dict(Counter(row.index(max(row)) for row in rows)),
          "example sites",families[0],"coefficients",rows[0],flush=True)


def audit_options(owners,cycles,options):
    from math import prod
    n=prod(map(len,options))
    hist=[]
    triples=[]
    valleys=[]
    for choice in product(*options):
        size,edges=graph(owners,choice)
        row=circuit_poly(size,edges)
        triples.append(row[2:5])
        hist.append(row)
        seen_drop=False
        for a,b in zip(row,row[1:]):
            if b<a:
                seen_drop=True
            if seen_drop and b>a:
                valleys.append((choice,row))
                break
    print("families",list(map(len,options)),"total",n,"distinct polynomials",len(set(map(tuple,hist))),"valleys",len(valleys),flush=True)
    print("example forest",options[0][0],options[1][0],options[2][0],"coefficients",hist[0],flush=True)
    nearest=min(range(n),key=lambda i:max(triples[i][1]-triples[i][0],triples[i][1]-triples[i][2]))
    print("largest bilateral valley margin",min(triples[nearest][0],triples[nearest][2])-triples[nearest][1],"at triple",triples[nearest],flush=True)
    from collections import Counter
    print("mode sets",dict(Counter(tuple(k for k,x in enumerate(row) if x==max(row)) for row in hist)),flush=True)
    assert not valleys
    return hist


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--all-minimal',action='store_true')
    parser.add_argument('--coarse',action='store_true')
    parser.add_argument('--junctions',action='store_true')
    args=parser.parse_args()
    owners,cycles=boundary()
    options=[sorted(trees(c)) for c in cycles]
    print("owners",owners,"alternating cycles",cycles,"minimal options",list(map(len,options)),flush=True)
    if args.coarse:
        options=[sorted({coarse for t in family for coarse in coarsen(t)}) for family in options]
    elif not args.all_minimal:
        options=[[o[0]] for o in options]
    for cycle,family in zip(cycles,options):
        for tree in family:
            verify_routes(tree,cycle)
    assert circuit_poly(2,[(0,1)]*4)==[0,6,3]
    if args.junctions:
        junctions(owners,[o[0] for o in options])
    else:
        rows=audit_options(owners,cycles,options)
