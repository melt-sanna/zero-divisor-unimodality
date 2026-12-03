"""Exact hull of allowed normalized outputs from unequal connected cubic six-shells."""
from unequal_six import *
from math import gcd
from functools import reduce


def primitive(v):
    return tuple(int(x)//int(reduce(gcd,v)) for x in v)


def hull(points):
    pts=sorted(set(points),key=lambda p:(Fraction(p[0],sum(p)),Fraction(p[1],sum(p))))
    def half(pts):
        out=[]
        for p in pts:
            while len(out)>1:
                a,b=out[-2:]
                z=sum(w*v for w,v in zip(cross(a,b),p))
                if z>0:break
                out.pop()
            out.append(p)
        return out
    return half(pts)[:-1]+half(pts[::-1])[:-1]


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def envelope(W,typ,Z=None):
    if Z is None: Z=W
    mat=np.zeros((3,15,15),dtype=np.int64)
    fixed=canonical_connections(*typ)
    for i,j in product(range(15),repeat=2):
        h=trail(fixed,states[i],states[j])
        if h>=0:mat[h,i,j]=1
    V=np.stack([(W@m)@Z.T for m in mat],axis=-1).reshape(-1,3)
    H=hull([primitive(x) for x in V[::max(1,len(V)//200)]])
    while True:
        new=[]
        for p,q in zip(H,H[1:]+H[:1]):
            line=cross(p,q)
            assert sum(abs(a) for a in line)*int(V.max())<2**63
            side=V@np.array(line,dtype=np.int64)
            idx=side.argmin()
            if side[idx]<0:new.append(primitive(V[idx]))
        if not new:break
        H=hull(H+new)
    return H


def clip(P,i,j):
    # Intersect normalized polygon with p_i >= p_j.
    Q=[]
    for v,w in zip(P,P[1:]+P[:1]):
        x,y=v[i]-v[j],w[i]-w[j]
        if x>=0:Q.append(v)
        if x*y<0:
            t=x/(x-y)
            Q.append(tuple(u+t*(v2-u) for u,v2 in zip(v,w)))
    return Q


def strong_margin(H):
    original=[tuple(Fraction(v,sum(p)) for v in p) for p in H]
    best=Fraction(100)
    extreme=None
    for a,b,c in permutations(range(3)):
        P=clip(clip(original,a,b),b,c)
        for v,w in zip(P,P[1:]+P[:1]):
            db=w[b]-v[b]
            dc=w[c]-v[c]
            ts=[0,1]
            if db:
                stationary=-(dc+(2*v[b]-1)*db)/(2*db**2)
                if 0<stationary<1:ts.append(stationary)
            for t in ts:
                y=v[b]+t*db
                z=v[c]+t*dc
                slack=z-y+y*y
                if slack<best:
                    best=slack
                    extreme=(v,w,t)
    return best,extreme


def main():
    graphs=list(matrices((3,)*6))
    bridgeless=[g for g in graphs if min(sum((a in X)!=(b in X) for a,b in g)
        for k in [1,2,3] for X in combinations(range(6),k))>=2]
    allW=labelled_laws([weights(g) for g in graphs])
    brW=labelled_laws([weights(g) for g in bridgeless])
    print('labelled connected / bridgeless laws',len(allW),len(brW))
    for tag,W,Z in [('bridgeless x bridgeless',brW,brW),
                    ('connected x bridgeless',allW,brW),
                    ('connected x connected',allW,allW)]:
        words=[(0,0,4),(1,0,3),(1,1,2),(2,0,2)]
        if W is not Z:words.extend([(0,1,3),(0,2,2)])
        for t in words:
            H=envelope(W,t,Z)
            margin,where=strong_margin(H)
            print(tag,t,'hull vertices',len(H),'min strong margin',margin,flush=True)
            if tag=='bridgeless x bridgeless':
                assert margin>=Fraction(61,11664)

if __name__=='__main__':
    main()


