from itertools import combinations,product
from functools import lru_cache
from math import isqrt,gcd
from collections import Counter


def theta(lengths,states):
    # Internal vertices 0,1 are the theta ends.
    adj=[[] for _ in states];v=2
    for length in lengths:
        path=[0,*range(v,v+length-1),1];v+=length-1
        for a,b in zip(path,path[1:]):
            u,t=(a,len(adj[a])),(b,len(adj[b]));adj[a].append(t);adj[b].append(u)
    ext=[]
    for i,row in enumerate(adj):
        while len(row)<4:
            ext.append((i,len(row)));row.append(len(ext)-1)
    p=Counter()
    for chosen in product(*[[t for t in (1,2,3) if t!=b] for b in states]):
        seen=set();m=[]
        for i,u in enumerate(ext):
            if u in seen:continue
            while isinstance(u,tuple):
                v,k=u;seen.add(u);s=k^chosen[v];seen.add((v,s));u=adj[v][s]
            m.append((i,u))
        if len(seen)==4*len(states):
            for t in product(*m):p[tuple(sorted(t))]+=1
    return p

def ray(p,i,j):
    h=[Counter() for _ in range(4)]
    for m,v in p.items():
        h[(i in m)+2*(j in m)][tuple(x for x in m if x not in (i,j))]+=v
    pol=Counter()
    for k,l,sg in [(1,2,1),(0,3,-1)]:
        for a,x in h[k].items():
            for b,y in h[l].items():pol[tuple(sorted(a+b))]+=sg*x*y
    return pol

def psd(g):
    # Positive diagonal pivot and fraction-free Schur complement.
    while len(g):
        k=g[0][0]
        if k<0 or (k==0 and any(g[0])):return False
        if k==0:g=[x[1:] for x in g[1:]];continue
        h=[[k*g[i][j]-g[i][0]*g[0][j] for j in range(1,len(g))] for i in range(1,len(g))]
        d=gcd(*(abs(x) for row in h for x in row)) or 1
        g=[[x//d for x in row] for row in h]
    return True
@lru_cache(None)
def certificate(fixed,total):
    g=[list(fixed[k:k+6]) for k in range(0,36,6)]
    pairs=[(0,5),(1,4),(2,3)]
    bounds=[isqrt(max(0,g[i][i]*g[j][j])) for i,j in pairs]
    # Visit balanced entries first.
    def options(b):return sorted(range(-b,b+1),key=lambda x:abs(3*x-total))
    for x in options(bounds[0]):
        for y in options(bounds[1]):
            z=total-x-y
            if abs(z)>bounds[2]:continue
            for (i,j),a in zip(pairs,(x,y,z)):g[i][j]=g[j][i]=a
            if psd(g):return True
    return False

def verifies(p,i,j):
    pol=ray(p,i,j)
    rest=sorted(set(range(6))-{i,j});ms=list(combinations(rest,2));g=[]
    for a in ms:
        for b in ms:
            term=tuple(sorted(a+b))
            g.append(0 if len(set(term))==4 else (2 if a==b else 1)*pol[term])
    return certificate(tuple(g),pol[tuple(rest)])
if __name__=='__main__':
    for lengths in [(1,2,2),(1,1,3)]:
        failed=[]
        for states in product((1,2,3),repeat=4):
            p=theta(lengths,states)
            for i,j in combinations(range(6),2):
                if not verifies(p,i,j):failed.append((states,i,j))
        print(lengths,'of 1215 Gram tests uncertified:',len(failed),failed[:3],flush=True)

