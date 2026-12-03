"""Finite-group, fixed-flat rank-flag character evaluation and class-algebra positivity."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,permutations
from pathlib import Path
import sys
import sympy as sy
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"inverse-z"))
from flag_inverse import compositions,z_terms

def mul(p,q):return tuple(p[i] for i in q)
def inv(p):return tuple(sorted(range(len(p)),key=p.__getitem__))
def image(p,s):return sum(1<<p[i] for i in range(len(p)) if s>>i&1)

def table(group):
    rem=set(group)
    rank={}
    reps=[]
    classes=[]
    while rem:
        g=min(rem)
        cl={mul(mul(f,g),inv(f)) for f in group}
        rem-=cl
        for z in cl:rank[z]=len(reps)
        reps.append(g)
        classes.append(cl)
    matrices=[]
    for g in reps:
        m=sy.zeros(len(reps))
        for i,c in enumerate(classes):
            for a in c:m[i,rank[mul(inv(a),g)]]+=1
        matrices.append(m)
    return reps,matrices

def flat_flags(flats,R,g):
    fixed=sorted((r,f) for f,r in flats.items() if image(g,f)==f)
    levels={}
    for r,F in fixed:
        ans=Counter({0:1})
        for s,G in fixed:
            if s>=r:break
            if s and G&F==G:
                for k,v in levels[G].items():ans[k|(1<<s)]+=v
        levels[F]=ans
    counts=levels[fixed[-1][1]]
    vals=[0]*(R+1)
    for w in compositions(R):
        accum=0
        mask=0
        for j in w[:-1]:
            accum+=j
            mask|=1<<accum
        for i,v in enumerate(z_terms(w,True)):
            vals[i]+=counts[mask]*v
    assert vals==vals[::-1]
    return vals

def check(name,flats,R,group):
    reps,matrices=table(group)
    chars=[flat_flags(flats,R,g) for g in reps]
    n=len(group)
    def effects(c):
        # Multiplication by the central function c on class functions, by convolution.
        mat=sy.Matrix([list((sy.Matrix(1,len(c),c)*m)) for m in matrices])
        eig=mat.eigenvals()
        assert all(z.is_Rational for z in eig),eig
        return min(eig)
    assert all(effects([row[i] for row in chars])>=0 for i in range(R//2+1))
    tested=set()
    for i in range(1,R):
        for j in range(i,R):
            gap=tuple(row[i]*row[j]-row[i-1]*row[j+1] for row in chars)
            if gap in tested:continue
            tested.add(gap)
            smallest=effects(gap)
            assert smallest>=0,(name,i,j,smallest,gap)
    print(name,"|G|",n,"classes",len(reps),"rank",R,"identity",chars[0],"distinct k=1 tests",len(tested),flush=True)

def lattice(n,R,rank):
    # produce the flat lattice by closing independent sets (rank function supplied).
    d={}
    for k in range(R):
        for t in combinations(range(n),k):
            s=sum(1<<v for v in t)
            if rank(s)!=k:continue
            f=sum(1<<i for i in range(n) if rank(s|1<<i)==k)
            d[f]=k
    d[(1<<n)-1]=R
    return d

def bdim(vectors):
    d={}
    for v in vectors:
        while v and (v.bit_length() in d):v^=d[v.bit_length()]
        if v:d[v.bit_length()]=v
    return len(d)

def geom(vs,R):
    n=len(vs)
    @cache
    def rank(s):return min(R,bdim(v for i,v in enumerate(vs) if s>>i&1))
    return lattice(n,R,rank)

def affine_group(bits,affine):
    q=2**bits
    pts=list(range(0 if affine else 1,q))
    for bs in permutations(range(1,q),bits):
        if bdim(bs)<bits:continue
        linear=[0]*q
        for v in range(1,q):
            linear[v]=linear[v&(v-1)]^bs[(v&-v).bit_length()-1]
        for shift in (range(q) if affine else [0]):
            yield tuple((linear[v]^shift)-(0 if affine else 1) for v in pts)

if __name__=="__main__":
    for typ,vs,R,grp in [
      ("Fano",list(range(1,8)),3,list(affine_group(3,False))),
      ("affine cube",[8+v for v in range(8)],4,list(affine_group(3,True)))]:
        check(typ,geom(vs,R),R,grp)
    pairs=[(0,1),(2,3),(4,5),(6,7)]
    for name,edges in [("Vamos",[(0,1),(0,2),(0,3),(1,2),(1,3)]),
                       ("4-leg spike",list(combinations(range(4),2)))]:
        hs={sum(1<<i for k in e for i in pairs[k]) for e in edges}
        grp=[g for g in permutations(range(8)) if {image(g,h) for h in hs}==hs]
        flats=lattice(8,4,lambda s:min(4,s.bit_count(),min(3+(s&~h).bit_count() for h in hs)))
        check(name,flats,4,grp)
