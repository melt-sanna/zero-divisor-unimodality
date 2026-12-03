"""Exact induced-forest transfers on a disk with one active square face."""
from itertools import combinations
from collections import defaultdict
import argparse

def cycle(face):
    return {tuple(sorted((v, face[i-1]))) for i,v in enumerate(face)}

def signature(chosen, edges, boundary, joins=()):
    parent = {v:v for v in chosen}
    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v
    for v,w in [*joins,*edges]:
        if v not in chosen or w not in chosen:
            continue
        a,b = root(v),root(w)
        if a == b:
            return None
        parent[b] = a
    labels = {}
    return tuple(labels.setdefault(root(v), len(labels)) if v in chosen else -1 for v in boundary)

outer = tuple(range(4))
def subsets(vs):
    for k in range(len(vs)+1):
        for s in combinations(vs,k):
            yield set(s)

initial = {}
for s in subsets(outer):
    sig = signature(s,cycle(outer),outer)
    if sig is not None:
        initial[sig] = len(s)
# Opposite selected vertices can also connect through previous material.
states = sorted(set(initial) | {(0,-1,0,-1),(-1,0,-1,0)})
def compilation(inner,edges,n):
    table = set()
    for i,st in enumerate(states):
        old = {v for v in outer if st[v]>=0}
        joins = [(st.index(st[v]),v) for v in old if v!=st.index(st[v])]
        for fresh in subsets(range(4,n)):
            t = signature(old|fresh,edges-cycle(outer),inner,joins)
            if t is not None:
                table.add((i,states.index(t),len(fresh)))
    return table

def operations():
    for i in range(4):
        a,b,c,d = outer[i:]+outer[:i]
        yield f'S{i}',1,compilation((a,b,c,4),{tuple(sorted((a,4))),tuple(sorted((c,4)))},5)
    inner = (4,5,6,7)
    edges = cycle(inner)|{(i,i+4) for i in outer}
    for k,face in enumerate([inner]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in outer]):
        yield f'C{k}',4,compilation(face,edges,8)

def run(depth):
    ops = list(operations())
    neg = -10**8
    start = tuple(initial.get(s,neg) for s in states)
    def normalized(x):
        empty = states.index((-1,)*4)
        return tuple(v-max(x) if i==empty or v>x[empty] else neg for i,v in enumerate(x))
    start = normalized(start)
    index = {start:0}
    profiles = [start]
    edges = []
    for p in profiles:
        for name,added,table in ops:
            x = [neg]*len(p)
            for i,j,c in table:
                if p[i]>neg:
                    x[j] = max(x[j],p[i]+c)
            q = normalized(x)
            if q not in index:
                index[q] = len(profiles)
                profiles.append(q)
            edges.append((index[p],index[q],8*max(x)-5*added))
    dist = [10**15]*len(profiles)
    dist[0] = 4
    for step in range(len(profiles)):
        changed = False
        for u,v,w in edges:
            if dist[v] > dist[u]+w:
                dist[v] = dist[u]+w
                changed = True
        if not changed:
            break
    assert not changed and min(dist)>=0
    assert all(dist[v]<=dist[u]+w for u,v,w in edges)
    print('closure profiles',len(profiles),'arcs',len(edges),'potential range',min(dist),max(dist),'passes',step+1)
    # Minimize 8a-5n for each profile. Equal profiles have identical future increments.
    layer = {start:(4,'')}
    minimum = 4
    seen = set()
    for d in range(1,depth+1):
        nxt = {}
        for p,(margin,path) in layer.items():
            for name,added,table in ops:
                x = [neg]*len(p)
                for i,j,c in table:
                    if p[i]>neg:
                        x[j] = max(x[j],p[i]+c)
                q = normalized(x)
                z = margin+8*max(x)-5*added
                if q not in nxt or z<nxt[q][0]:
                    nxt[q]=(z,path+' '+name)
        layer = nxt
        seen.update(layer)
        winner = min(layer.values())
        minimum = min(minimum,winner[0])
        if d<=5 or d%5==0:
            print(d,len(layer),len(seen),winner,flush=True)
    print('minimum including seed',minimum)
if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--depth',type=int,default=20)
    run(parser.parse_args().depth)


