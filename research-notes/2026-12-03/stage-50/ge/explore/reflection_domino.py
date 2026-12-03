"""Independent symbolic domino subfamily and eight-port impossibility witness."""
from fractions import Fraction
from itertools import product
from collections import Counter


def direct(r,s,t):
    edges=[]
    # Terminal vertices are encoded by -1,-2,-3,-4; local sites use four ports.
    edges.extend([(-1,0),(-2,4*(r-1)+1)])
    edges.extend((4*i+1,4*(i+1)) for i in range(r-1))
    for side,mark,terminal in ((2,s,-3),(3,t,-4)):
        k=2*mark
        edges.append((terminal,4*k+side))
        for i in [*range(0,k,2),*range(k+1,r,2)]:
            edges.append((4*i+side,4*(i+1)+side))
    ext={x:y for pair in edges for x,y in (pair,pair[::-1])}
    out=Counter()
    for states in product((1,2,3),repeat=r):
        seen=set()
        for start in range(-1,-5,-1):
            if start in seen:continue
            seen.add(start)
            v=ext[start]
            while v>=0:
                seen.add(v);w=v^states[v//4];seen.add(w);v=ext[w]
            seen.add(v)
            if start==-1:ch=-v-2
        if len(seen)==4*r+4:out[ch]+=1
    return tuple(out[j] for j in range(3))


def half_closure(m,seams):
    adj=[[]for _ in range(8)]
    for i,j in m+seams:
        adj[i].append(j);adj[j].append(i)
    ends=[i for i in range(8) if len(adj[i])==1]
    seen=set()
    for start in ends:
        if start in seen:continue
        prev=None;u=start
        while True:
            seen.add(u)
            nex=[v for v in adj[u] if v!=prev]
            if not nex:break
            prev,u=u,nex[0]
        if start==ends[0]:h=ends.index(u)-1
    return h if len(seen)==8 else None


def main():
    for m in range(4):
        l=c=0
        for s,t in product(range(m+1),repeat=2):
            v=direct(2*m+1,s,t)
            d=abs(s-t)
            f=6**(m-d)*4**d
            assert v[0]==f and sorted(v[1:])==[f,(2*d+1)*f]
            c+=v[0];l+=sum(v[1:])
        print('r',2*m+1,'uniform domino C/A',Fraction(2*c,l))
    matchings=[[(i,i+1) for i in [*range(0,2*s,2),*range(2*s+1,7,2)]]+[(2*s,7)] for s in range(4)]
    outcome=[half_closure(m,[(0,2),(4,6)]) for m in matchings]
    assert outcome==[2,2,0,0]
    x=Fraction(10,19)
    assert x+x**3/(3*(1-x*x))<1/(1+x)
    x=Fraction(7,12)
    assert x+x**3/3>1/(1+x)
    print('fully accepted single-half projection on four dominoes:',outcome)
    print('r=7 outside and r<=5 lower bound inside: rational atanh comparisons passed')


if __name__=='__main__':main()
