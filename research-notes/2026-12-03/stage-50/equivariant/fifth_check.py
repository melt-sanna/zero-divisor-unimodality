"""Independently expand the rank-five hyperplane identity on explicit fixed lattices."""
from functools import cache
from itertools import combinations
from pathlib import Path
import sys
from braid import center_order,partitions,symmetric_character
from crosscheck import perm
sys.path.insert(0,str(Path(__file__).resolve().parent/'symmetry'))
from groups import flat_flags,image,geom


def audit(flats,g,terms=False):
    fixed=sorted((h,f) for f,h in flats.items() if image(g,f)==f)
    ranks={f:h for h,f in fixed}
    top=fixed[-1][1]
    @cache
    def mu(x,y):
        if x==y:
            return 1
        return -sum(mu(x,z) for z in ranks if z!=y and x&z==x and z&y==z)
    pts=[f for h,f in fixed if h==1]
    lines=[f for h,f in fixed if h==2]
    planes=[f for h,f in fixed if h==4]
    k=lambda f: sum(x&f==x for x in lines)-sum(x&f==x for x in pts)
    a,b,c=flat_flags(flats,5,g)[:3]
    beta,alpha=b-a,c-b
    assert a==-mu(0,top)
    bp={p:mu(p,top) for p in pts}
    assert b==sum(bp.values())
    bh={h:-sum(mu(p,h) for p in pts if p&h==p)-mu(0,h) for h in planes}
    assert alpha==sum(k(h) for h in planes)-k(top)
    for p in pts:
        assert a==sum(mu(0,h) for h in planes if p&h!=p)
        assert beta==bp[p]+sum(bh[h] for h in planes if p&h!=p)
    t1=sum(v*v for v in bp.values())
    t2=a*k(top)
    t3=sum(bp[p]*(bh[h]-k(h)) for h in planes for p in pts if p&h!=p)
    t4=sum((sum(bp[p] for p in pts if p&h!=p)-a)*k(h) for h in planes)
    assert b*b-a*c==t1+t2+t3+t4
    if terms:
        return t1,t2,t3,t4
    if all(i==v for i,v in enumerate(g)):
        assert t1>0 and min(t2,t3,t4)>=0
        return (a,b,c),(t1,t2,t3,t4)


if __name__=='__main__':
    count=0
    for name,edges in [('complete graph K6',list(combinations(range(6),2))),
                       ('four-cycle with two bridges',[(0,1),(1,2),(2,3),(0,3),(3,4),(4,5)]),
                       ('five parallel two-edge paths with one shortened',
                        [(0,2),(1,2),(0,3),(1,3),(0,4),(1,4),(0,5),(1,5),(0,1)])]:
        vectors=[(1<<a)^(1<<b) for a,b in edges]
        flats=geom(vectors,5)
        for cycles in partitions(6):
            p=perm(cycles)
            transformed=[tuple(sorted((p[a],p[b]))) for a,b in edges]
            if any(e not in edges for e in transformed):
                continue
            record=audit(flats,[edges.index(e) for e in transformed])
            if record:
                print(name,'(A,B,C) and four nonnegative dimension contributions:',*record)
            count+=1
    print('Fixed-lattice trace identities compared:',count)
    boolean={f:f.bit_count() for f in range(32)}
    types=partitions(4)
    data=[audit(boolean,perm(cycles)+[4],terms=True) for cycles in types]
    for lam in types:
        sums=tuple(sum(24//center_order(c)*symmetric_character(lam,c)*row[j]
                       for c,row in zip(types,data)) for j in range(4))
        assert all(value%24==0 for value in sums)
        mult=tuple(value//24 for value in sums)
        print('Boolean rank five, S4 fixing the fifth point, shape',lam,':',mult,'total',sum(mult))
