"""Structured 12x12 seams, testing every candidate surviving eight sweep cuts."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from level18 import g as small_grid
from winding import Grid

g=Grid(12);n=g.n;k=48
def edges(s):
    return ((s>>n)&s).bit_count()+((s>>1)&s&~g.right).bit_count()
def ideal(s):
    def valid(dr,dc):
        inside=(s>>n if dr>0 else s<<n)&g.all
        horizontal=((s&~g.left)>>1 if dc>0 else (s&~g.right)<<1)
        return (inside|horizontal)&~s==0
    return any(valid(dr,dc) for dr in (-1,1) for dc in (-1,1))
def profiles():
    def visit(h,left,tv):
        remaining=n-len(h)
        if remaining==0:
            if left==0:yield h
            return
        lo=max(1,left-(remaining-1)*(n-1))
        hi=min(n-1,left-remaining+1)
        if h:lo=max(lo,h[-1]-tv);hi=min(hi,h[-1]+tv)
        for v in range(lo,hi+1):
            cost=abs(h[-1]-v) if h else 0
            if abs(left-remaining*v)>(remaining-1)*(tv-cost):continue
            yield from visit((*h,v),left-v,tv-cost)
    yield from visit((),k,5)
@lru_cache(maxsize=12000)
def sweep(u):
    best=10**6
    for seq in scans:
        s=0;i=0
        for bit in seq:
            if u&bit:
                s|=bit;i+=1
                if i==k:break
        if g.connected(s) and g.connected(u^s):
            best=min(best,edges(u)-edges(s)-edges(u^s))
    return best
scans=[]
for swap in (0,1):
    for rows in (range(n),range(n-1,-1,-1)):
        for cols in (range(n),range(n-1,-1,-1)):
            scans.append([1<<(n*(c if swap else r)+(r if swap else c)) for r in rows for c in cols])

@lru_cache(maxsize=12000)
def shorter(u,lim):
    # A unit-demand primal tree flow gives the number of vertices enclosed
    # by an oriented dual cycle, up to sign (root-free side).
    verts=[i for i in range(g.N) if (u>>i)&1]
    rot={i:[j for j in (i+1,i+n,i-1,i-n) if j in g.neighbors[i] and (u>>j)&1] for i in verts}
    parent={verts[0]:-1};order=[verts[0]]
    for i in order:
        for j in rot[i]:
            if j not in parent:parent[j]=i;order.append(j)
    mass={i:1 for i in verts}
    for v in reversed(order[1:]):mass[parent[v]]+=mass[v]
    face={};nf=0
    for i in verts:
        for j in rot[i]:
            if (i,j) in face:continue
            v,w=i,j
            while (v,w) not in face:
                face[v,w]=nf
                v,w=w,rot[w][(rot[w].index(v)-1)%len(rot[w])]
            nf+=1
    adj=[[] for _ in range(nf)]
    for (i,j),f in face.items():
        if i>=j:continue
        f2=face[j,i]
        flow=mass[i] if parent[i]==j else -mass[j] if parent[j]==i else 0
        e=i*g.N+j
        adj[f].append((f2,e,flow))
        if f!=f2:adj[f2].append((f,e,-flow))
    for root in range(nf):
        def visit(v,seen,previous,depth,flow):
            for w,e,amount in adj[v]:
                if e==previous:continue
                total=flow+amount
                if w==root:
                    if abs(total)==k:return True
                elif depth+1<lim and w>root and w not in seen:
                    if visit(w,seen|{w},e,depth+1,total):return True
            return False
        if visit(root,{root},-1,0,0):return True
    return False
def run():
    topcols=[[sum(1<<(n*r+c) for r in range(h)) for h in range(n)] for c in range(n)]
    shapes={}
    for x in range(3,10):
        for y in range(3,10):
            if abs(x-y)>3:continue
            for pivot in range(1,n):
                s=sum(((1<<(x if r<pivot else y))-1)<<(n*r) for r in range(n))
                shapes[s]=True
    exact=0;tested=0
    for hs in profiles():
        if hs>hs[::-1] or all(x<=y for x,y in zip(hs,hs[1:])) or all(x>=y for x,y in zip(hs,hs[1:])):continue
        a=sum(topcols[c][h] for c,h in enumerate(hs))
        seen=set()
        for sh in shapes:
            b=sh&~a
            if b.bit_count()!=k or b in seen:continue
            seen.add(b)
            c=g.all^(a|b)
            if ideal(b) or ideal(c) or not (g.connected(b) and g.connected(c)):continue
            tested+=1
            pairs=sorted((edges(p|q)-edges(p)-edges(q),p|q) for p,q in combinations((a,b,c),2))
            if any(sweep(u)<l for l,u in pairs):continue
            exact+=1
            if not any(l>1 and shorter(u,l-1) for l,u in pairs):
                print("WITNESS",a,b,c,pairs,flush=True);return
    print("12x12 distinct seam cuts per top shape / exact checks after sweeps",tested,exact)
if __name__=="__main__":run()
