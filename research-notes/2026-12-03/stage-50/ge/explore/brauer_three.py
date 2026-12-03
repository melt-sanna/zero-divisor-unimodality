"""Zero-loop Brauer algebra on 3 strands, using explicit boundary paths."""
from itertools import permutations
import sympy as sp


def matching(pairs):
    v=[None]*6
    for a,b in pairs:
        v[a],v[b]=b,a
    return tuple(v)


def vertical(p):
    return matching([(i,3+j) for i,j in enumerate(p)])


def cap(i,j):
    k=3-i-j
    return matching([(i,j),(i+3,j+3),(k,k+3)])


def follow(edges,ends):
    adj={}
    for a,b in edges:
        adj.setdefault(a,[]).append(b)
        adj.setdefault(b,[]).append(a)
    paths=[]
    covered=set()
    for a in ends:
        if a in covered:
            continue
        cur=a
        prev=None
        while True:
            covered.add(cur)
            nxt=[v for v in adj[cur] if v!=prev]
            if not nxt:
                break
            prev,cur=cur,nxt[0]
        paths.append((ends.index(a),ends.index(cur)))
    return paths if len(covered)==len(adj) else None


def edges(m):
    return [(i,j) for i,j in enumerate(m) if i<j]


def mult(a,b):
    paths=follow(edges(a)+[(i+3,j+3) for i,j in edges(b)],[0,1,2,6,7,8])
    return matching(paths) if paths else None


def main():
    perm=[vertical(p) for p in permutations(range(3))]
    one=perm[0]
    trans=[m for m in perm if sum(m[i]==i+3 for i in range(3))==1]
    cyc=[m for m in perm if m not in [one,*trans]]
    diag=[cap(i,j) for i,j in [(0,1),(1,2),(0,2)]]
    off={mult(x,y) for x in trans for y in diag}-set(diag)
    cls=[[one],trans,cyc,diag,list(off)]
    assert list(map(len,cls))==[1,3,2,3,6]
    mat=sp.zeros(5)
    close=sp.zeros(3,5)
    for j,group in enumerate(cls):
        for m in group:
            for w in trans+diag:
                z=mult(m,w)
                if z:
                    i=next(i for i,g in enumerate(cls) if z in g)
                    mat[i,j]+=sp.Rational(1,len(cls[i]))
            p=follow(edges(m)+[(2,5)],[0,1,3,4])
            if p:
                close[p[0][1]-1,j]+=1
    print('generator',mat,'closure (cap,straight,swap)',close)
    t=sp.symbols('t',positive=True)
    print('output', [sp.simplify(v) for v in close*(mat*t).exp()[:,0]])
    print('spectrum',mat.eigenvals())
    u=sp.symbols('u')
    cap_w,straight,swap=[sp.expand(3*u**3*v.subs(t,sp.log(u))) for v in close*(mat*t).exp()[:,0]]
    assert sp.simplify(straight-swap-2*(u-1)*(4*u**2+u+1))==0
    assert sp.simplify(cap_w-swap-(u-1)**3*(u+1)**3*(u**2+1))==0
    h=u**8+4*u**7+10*u**6+14*u**5+14*u**4+12*u**3+8*u**2+2*u+1
    assert sp.simplify(swap**2-straight*(cap_w-swap)-2*u**2*(u-1)**4*h)==0
    print('All polynomial order and strong-bound identities verified.')


if __name__=='__main__':
    main()

