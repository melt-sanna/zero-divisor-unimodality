"""Direct fixed-flat versus closed dual-character checks for small mixed and moving classes."""
from codual import *
from groups import lattice,flat_flags
from itertools import combinations
from random import Random
def check(classes):
    n=sum(classes)
    r=n-2
    cls=[]
    masks=[]
    for i,h in enumerate(classes):
        masks.append(((1<<h)-1)<<len(cls))
        cls += [i]*h
    allset=(1<<n)-1
    def rank(s):return s.bit_count()-2+min(2,sum(bool((allset^s)&m) for m in masks))
    flats=lattice(n,r,rank)
    rng=Random(125)
    for it in range(30):
        perm=list(range(len(classes)))
        if it:
            for h in set(classes):
                ids=[i for i,v in enumerate(classes) if v==h]
                vals=ids[:]
                rng.shuffle(vals)
                for i,j in zip(ids,vals):perm[i]=j
        g=[]
        for i in range(len(classes)):
            to=[x for x,k in enumerate(cls) if k==perm[i]]
            if it:rng.shuffle(to)
            g+=to
        seen=set()
        orbits=[]
        for i in range(len(classes)):
            if i in seen:continue
            orbit=[]
            cur=i
            while cur not in seen:
                seen.add(cur);orbit.append(cur);cur=perm[cur]
            f={x for x,v in enumerate(cls) if v==i}
            part=[]
            while f:
                x=next(iter(f));length=0
                while x in f:
                    f.remove(x);length+=1
                    for _ in orbit:x=g[x]
                part.append(length)
            orbits.append((len(orbit),tuple(sorted(part,reverse=True))))
        sgn=(-1)**(n-sum(len(p) for j,p in orbits))
        assert flat_flags(flats,r,g)==[sgn*v for v in character(orbits)]
    print(classes,"verified",it+1,"group elements by fixed-flat recurrence")
for c in [(2,2,2),(3,3,3),(2,2,3),(1,2,5),(1,1,2,2,2)]:
    check(c)
