"""A four-wire ordinary slab: all rank-zero/rank-two diagrams and fiber constants."""
from itertools import combinations,permutations,product
from fractions import Fraction
from collections import Counter
from complement_six import matchings,perm,wire


K=4
M=matchings(tuple(range(2*K)))
P=list(combinations(range(K),2))
ID=tuple((i,i+K) for i in range(K))
rank=[sum(x<K<=y for x,y in m) for m in M]


def action(ab):
    a,b=(x+K for x in ab)
    p=list(range(2*K))
    p[a],p[b]=b,a
    U=[]
    for i,m in enumerate(M):
        z=wire(m,a,b)
        cap=M.index(tuple(sorted(z+((a,b),)))) if z is not None else None
        U.append((i,M.index(perm(m,p)),cap))
    return U


GATES=[action(pair) for pair in P]


def push(v,g):
    z=[0]*len(M)
    for w,targets in zip(v,GATES[g]):
        if w:
            for i in targets:
                if i is not None:z[i]+=w
    return z


def trace(m,top,bottom):
    # Outside links are two through-terminal ends plus one pair on either side.
    add=list(m)+[top,tuple(i+K for i in bottom)]
    t=[i for i in range(K) if i not in top]
    b=[i+K for i in range(K) if i not in bottom]
    terminals=t+b
    nbr={i:[] for i in range(2*K)}
    for a,c in add:
        nbr[a].append(c)
        nbr[c].append(a)
    seen=set()
    def walk(start):
        p=None
        cur=start
        while True:
            seen.add(cur)
            nxt=[w for w in nbr[cur] if w!=p]
            if not nxt:return terminals.index(cur)
            p,cur=cur,nxt[0]
    end=walk(t[0])
    walk(terminals[2 if end==1 else 1])
    return end-1 if len(seen)==2*K else -1


def partner(m):
    through=[(a,b) for a,b in m if a<K<=b]
    (a,b),(c,d)=through
    return M.index(tuple(sorted((set(m)-set(through))|{(a,d),(c,b)})))


def main():
    word=[]
    v=[int(m==ID) for m in M]
    pattern=[P.index(e) for e in [(0,1),(1,2),(2,3)]]
    for n in range(1,25):
        word.append(pattern[(n-1)%len(pattern)])
        v=push(v,word[-1])
        if all(x>0 or r==4 for x,r in zip(v,rank)):break
    else:raise AssertionError
    print("slab pair word",[P[i] for i in word],"number of ordinary settings",3**len(word))
    print("reachable matchings by through count",Counter(r for r,x in zip(rank,v) if x))
    good=[min(x,v[partner(m)]) if r==2 else 0 for x,r,m in zip(v,rank,M)]
    eps0=Fraction(1)
    delta=Fraction(1)
    vals=[]
    for top in P:
        for bot in P:
            out=[trace(m,top,bot) for m in M]
            tc=sum(x for x,j in zip(v,out) if j in (1,2))
            g=sum(x for x,j in zip(good,out) if j in (1,2))
            z=sum(x for x,j,r in zip(v,out,rank) if j==0 and r==0)
            assert sum(j in (1,2) and r==2 for j,r in zip(out,rank))==32
            assert sum(j==0 and r==0 for j,r in zip(out,rank))==4
            assert tc>=g>0 and z>0
            eps0=min(eps0,Fraction(g,tc))
            delta=min(delta,Fraction(z,tc))
            vals.append((top,bot,tc,g,z))
    print("36 fixed exteriors: min balanced-through fraction",eps0,"min rank-zero/through ratio",delta)
    print("worst balanced row",min(vals,key=lambda q:Fraction(q[3],q[2])))
    print("worst absorbing row",min(vals,key=lambda q:Fraction(q[4],q[2])))
    # Exact repeated-strip tests, with any fixed outside link states.
    v=[int(m==ID) for m in M]
    for t in (1,2,3,4,5,6,7,8,9,10):
        for site in word:v=push(v,site)
        ratios=[]
        for top in P:
            for bot in P:
                js=[trace(m,top,bot) for m in M]
                row=tuple(sum(w for w,j in zip(v,js) if j==a) for a in (0,1,2))
                a,b,c=row
                assert Fraction(abs(b-c),b+c)<=(1-eps0)**t
                assert Fraction(a,b+c)>=t*delta
                ratios.append((Fraction(abs(b-c),b+c),Fraction(a,b+c)))
        if t in (1,2,5,10):
            print("slabs",t,"max bias",max(q[0] for q in ratios),"min A/through",min(q[1] for q in ratios))


def independent_reset(top,bottom):
    # Four vertices of K2,2. Each has two outward stubs and two internal edges.
    fixed=[]
    for u in range(2):
        for v in range(2):
            fixed.append((4*u+2+v,4*(2+v)+2+u))
    top_stubs=(0,1,4,5)
    bot_stubs=(8,12,9,13)
    fixed.append(tuple(top_stubs[i] for i in top))
    fixed.append(tuple(bot_stubs[i] for i in bottom))
    terminals=[top_stubs[i] for i in range(4) if i not in top]
    terminals += [bot_stubs[i] for i in range(4) if i not in bottom]
    row=[0,0,0]
    for switches in product((1,2,3),repeat=4):
        parent=list(range(16))
        def root(x):
            while x!=parent[x]:x=parent[x]
            return x
        for a,b in fixed:
            parent[root(a)]=root(b)
        for v,s in enumerate(switches):
            for j in range(4):
                if j<(j^s):parent[root(4*v+j)]=root(4*v+(j^s))
        if len({root(x) for x in range(16)})==2:
            j=next(j for j in (1,2,3) if root(terminals[0])==root(terminals[j]))
            row[j-1]+=1
    return tuple(row)


def four_gate_reset():
    word=[(0,1),(2,3),(0,2),(1,3)]
    v=[int(x==ID) for x in M]
    for ab in word:
        v=push(v,P.index(ab))
    records={}
    for top in P:
        for bottom in P:
            js=[trace(m,top,bottom) for m in M]
            row=tuple(sum(x for x,j in zip(v,js) if j==a) for a in (0,1,2))
            key=(top in word[:2],bottom in word[2:])
            expected={(True,True):(16,8,8),(False,True):(20,12,12),
                      (True,False):(20,12,12),(False,False):(22,22,22)}[key]
            assert row==expected==independent_reset(top,bottom)
            records[key]=row
    print("four-gate reset",word,"all 36 caps passed",records)


if __name__=='__main__':
    main()
    four_gate_reset()
