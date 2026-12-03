"""Exact face-contact tests on small plane graphs. NetworkX 3.7."""
import itertools
import random
import networkx as nx

def enumerate_states(g):
    n=len(g); k=n//3; full=(1<<n)-1
    adj=[sum(1<<j for j in g[i]) for i in range(n)]
    def boundary(s):
        z=0
        while s:
            b=s&-s;s-=b;z|=adj[b.bit_length()-1]
        return z
    sets={}
    for comb in itertools.combinations(range(n),k):
        s=sum(1<<i for i in comb);v=s&-s
        while nxt:=boundary(v)&s&~v:v|=nxt
        if v==s:sets[s]=boundary(s)
    states=[]
    for a in sets:
        if not a&1:continue
        for b in sets:
            if a&b:continue
            c=full^a^b
            if b<c and c in sets:states.append((a,b,c))
    return states,sets

def assess(g,faces,label,issues):
    states,sets=enumerate_states(g)
    for face in faces:
        f=sum(1<<i for i in face)
        cnt=lambda p:sum(bool(s&f) for s in p)
        theta=lambda p:all(sets[a]&b for a,b in itertools.combinations(p,2))
        for key,goal,starts in [('one-to-two',lambda p:cnt(p)>=2,lambda p:cnt(p)==1),
               ('two-to-three',lambda p:cnt(p)==3,lambda p:cnt(p)==2),
               ('theta-to-outer-theta',lambda p:cnt(p)==3 and theta(p),theta)]:
            if key+'-unreachable' in issues:continue
            dist={p:0 for p in states if goal(p)}
            front=set(dist); used=set()
            while front:
                level=dist[next(iter(front))]+1
                districts=set().union(*front)-used;used|=districts
                front={p for p in states if p not in dist and any(s in districts for s in p)}
                dist.update((p,level) for p in front)
            for p in states:
                if not starts(p):continue
                d=dist.get(p)
                kind=key+('-unreachable' if d is None else '-multiple')
                if (d is None or d>1) and kind not in issues:
                    issues.add(kind)
                    print(kind,'distance',d,'graph',label,'face',face,'state',p,'edges',sorted(g.edges()),flush=True)

def run():
    issues=set();rng=random.Random(1987)
    for n in (6,9,12):
        for rep in range(20):
            g=nx.complete_graph(4);faces=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
            for v in range(4,n):
                a,b,c=faces.pop(rng.randrange(len(faces)))
                g.add_edges_from((v,w) for w in (a,b,c));faces.extend([(a,b,v),(a,c,v),(b,c,v)])
            assess(g,faces[:4],(n,rep),issues)
    print('cases: 60 plane triangulations, 240 faces',sorted(issues))
if __name__=='__main__':run()
